"""Exploratory ENT-Bench check of threshold dependence, reusing existing seeds.

From the checkout root, run python -B Simulationa/evidence-2026-12-19/comparison/ranking.py
The published comparison, source rows and cutoffs are read-only.
"""
import ast
import csv
import hashlib
import json
import math
import statistics as stat
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAPER = ROOT / 'papers/ent-bench-v04'
REPLAY = HERE.parent / 'replay'


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def locked(path, sha):
    b = path.read_bytes()
    check(hashlib.sha256(b).hexdigest() == sha, path.name)
    return b


def auc(x, y):
    # P(higher score on positive) + half credit for a tie.
    controls = np.sort(x[~y])
    pos = x[y]
    ranks = np.searchsorted(controls, pos, side='left') + np.searchsorted(controls, pos, side='right')
    return int(ranks.sum()) / (2 * len(controls) * len(pos))


def main():
    locked(PAPER/'audit_confirmation.py','7303789a68f4a13356d1bc8ecbc0f7ead6ca8af0e3180d5663ad3e6494da6d94')
    sys.path.insert(0, str(PAPER))
    from audit_confirmation import panel, METHODS
    tree = ast.parse(locked(REPLAY/'generator.py','148e53276dc1182f6cee0b22d94697cb45c4a011005c551b01b8bc5866c278f5'))
    specs = next(ast.literal_eval(s.value) for s in tree.body if isinstance(s, ast.Assign)
                 and getattr(s.targets[0], 'id', '') == 'suite_specs')
    model = json.loads(locked(REPLAY/'summary.json','74722d47c14bd8d53fec92823675e3101e11b17a2720e354084f95c861eaff63'))
    ref = locked(PAPER/'confirmation.csv','593a72c1ccd370bffae469d295d71f517d96f701935b3e02ec7f2a1221499411')
    frozen = {(int(r['seed']), r['method']): r for r in csv.DictReader(ref.decode().splitlines()) if r['band']=='near'}
    check(len(frozen)==400, 'incomplete comparison')
    suites = np.concatenate([np.repeat(s, len(d['families'])*d['n_per_family'] + 28*len(d['traps'])) for s,d in specs.items()])
    all_stats = []
    for seed in range(8455,8555):
        truth, _, bands, preds, scores = panel(seed, specs, model)
        close = bands[2]
        for group in ['combined', *specs]:
            sel = close if group=='combined' else close & (suites==group)
            y = truth[sel]
            if y.all() or (~y).all():
                raise ValueError((seed, group, 'missing class'))
            row = dict(seed=seed, group=group, n=len(y), positives=int(y.sum()))
            for j,m in enumerate(METHODS):
                s, hit = scores[sel,j], preds[sel,j]
                tp,tn = int(sum(y & hit)), int(sum(~y & ~hit))
                if group=='combined':
                    refrow = frozen[seed,m]
                    counts = (tp, int(y.sum())-tp, tn,int((~y).sum())-tn)
                    check(counts==tuple(int(refrow[k]) for k in ('tp','fn','tn','fp')), (seed,m))
                row[m+'_BA'] = (tp/y.sum()+tn/(~y).sum())/2
                row[m+'_AUROC'] = auc(s,y)
            # Additional theory-derived benchmark only, never pooled with the primary test.
            alt = scores[sel,1]>=0.52
            row['order_midpoint_BA'] = (alt[y].mean()+(~alt[~y]).mean())/2
            a,b = preds[sel,0],preds[sel,1]
            row['corrected_by_composite'] = int(((a==y)&(b!=y)).sum())
            row['introduced_by_composite'] = int(((a!=y)&(b==y)).sum())
            all_stats.append(row)
    results = {}
    for name in ['combined', *specs]:
        items = [r for r in all_stats if r['group']==name]
        means = {key:stat.mean(float(r[key]) for r in items) for key in items[0] if key.endswith(('_BA','_AUROC'))}
        sums = {key:sum(r[key] for r in items) for key in ['n','positives','corrected_by_composite','introduced_by_composite']}
        wins = {}
        for key in ['order_param_BA','order_midpoint_BA','order_param_AUROC','S_geo_AUROC','linear_AUROC']:
            base = 'S_structurist_'+key.split('_')[-1]
            diff = [float(r[base]-r[key]) for r in items]
            wins[key] = dict(strict_wins=sum(v>1e-14 for v in diff),ties=sum(abs(v)<=1e-14 for v in diff),
                             delta=stat.mean(diff),mcse=stat.stdev(diff)/10)
        results[name] = dict(sums=sums,means=means,composite_vs=wins)
    a = results['combined']['sums']
    check(a['n']==30110 and a['corrected_by_composite']-a['introduced_by_composite']==1778,'reclassification')
    for key,total in a.items():
        check(sum(results[g]['sums'][key] for g in specs)==total,key)
    data = dict(scope='Exploratory, same 100 seeds. Synthetic near band only. Each mean weights seeds equally. One specified primary BA test vs historical order cutoff. AUROCs use tie halves.',results=results)
    import io
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=all_stats[0], lineterminator='\n')
    w.writeheader()
    w.writerows(all_stats)
    for name,output in [('ranking.json',json.dumps(data,indent=2,allow_nan=False)+'\n'), ('ranking.csv',buf.getvalue())]:
        if sys.argv[1:]==['--write']:
            (HERE/name).write_text(output)
        elif name.endswith('.csv'):
            with (HERE/name).open() as f:
                rows=list(csv.DictReader(f))
            check(len(rows)==len(all_stats), 'count')
            for new,old in zip(all_stats,rows):
                check(new['group']==old['group'] and set(new)==set(old),name)
                check(all(math.isclose(float(old[k]),v,abs_tol=1e-14,rel_tol=0) for k,v in new.items() if k!='group'),name)
        else:
            check(output==(HERE/name).read_text(),name)
    print('Verified 400 frozen near-boundary confusion tables. Produced 900 seed and subset summaries.')


if __name__=='__main__':
    main()
