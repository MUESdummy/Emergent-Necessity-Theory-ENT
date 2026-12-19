"""Independent recount of ENT-Bench records and retrospective sensitivity checks.

Run with Python 3.10+, no third-party dependencies:
  python historical_audit.py /path/to/ENT > historical_results.json

Inputs: ENT repository at 170fc4de287a0037124dd7eb99d7ed85f9b5ff70 or
a checkout with the same archives. All original cutoffs stay fixed.
This reads released data, and runs no code from the archived packages.
"""
from collections import Counter
import csv
from fractions import Fraction
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import sys
from zipfile import ZipFile

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
OLD = ROOT / 'Simulationa/evidence-2026-12-19/native'
PAPER = ROOT / 'papers/ent-bench-v04'
HASHES = {}


def rows(path):
    body = path.read_bytes()
    HASHES[path.relative_to(ROOT).as_posix()] = hashlib.sha256(body).hexdigest()
    return list(csv.DictReader(io.StringIO(body.decode())))


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def table(d, method, cutoff):
    calls = [float(r[method]) >= cutoff for r in d]
    y = [int(r['label']) for r in d]
    tp = sum(p and v for p, v in zip(calls, y))
    fp = sum(calls) - tp
    fn = sum(y) - tp
    tn = len(d) - sum(y) - fp
    traps = [int(r['trap']) for r in d]
    trap_fp = sum(p and t for p,t in zip(calls, traps))
    ba = (tp / sum(y) + tn / (len(y) - sum(y))) / 2 if 0 < sum(y) < len(y) else None
    return dict(n=len(d), tp=tp, fn=fn, tn=tn, fp=fp, traps=sum(traps), trap_fp=trap_fp, ba=ba)


def vector(r, axes):
    key = tuple(float(r[k]) for k in axes)
    require(len(key) == 7 and all(math.isfinite(x) for x in key), 'invalid feature vector')
    return key


def overlap(cal, test, axes):
    # No label, baseline, source, suite or threshold enters this membership check.
    seen = {vector(r, axes) for r in cal}
    others = [r for r in test if vector(r, axes) not in seen]
    n_t = sum(int(r['trap']) for r in test)
    unique_t = sum(int(r['trap']) for r in others)
    record = dict(calibration=len(cal), test=len(test), traps=n_t,
                  test_rows_matching_calibration=len(test)-len(others),
                  test_traps_matching_calibration=n_t-unique_t,
                  distinct_test_vectors=len({vector(r, axes) for r in test}))
    return record, others


def old():
    four = [
        ('v01', 'holdout_thresholds.csv', 'balanced_accuracy_holdout'),
        ('v02_six', 'holdout_thresholds.csv', 'test_bal_acc'),
        ('v02_five', 'even_odd_holdout.csv', 'ba_test'),
        ('v03', 'cal_val_test_thresholds.csv', 'test_bal_acc')]
    base = rows(OLD / 'native.csv')
    index = {(r['version'], r['suite'], r['score']):r for r in base}
    digests = {k: (a,b) for k,a,b in (line.split() for line in (OLD / 'sources.txt').read_text().splitlines())}
    out = {}
    earlier = None
    for v, tf, metric in four:
        path = OLD / (v+'.zip')
        HASHES[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        with ZipFile(path) as z:
            def content(suffix):
                name, = [n for n in z.namelist() if n.endswith(suffix)]
                return z.read(name)
            raw, th = content('_raw_results.csv'), content(tf)
            require(tuple(hashlib.sha256(x).hexdigest() for x in [raw,th]) == digests[v], v)
            if v == 'v02_five':
                earlier = raw
            if v == 'v03':
                require(earlier == content('_raw_results_fixed_input.csv'), 'v0.3 fixed input')
        d, thresholds = (list(csv.DictReader(io.StringIO(body.decode()))) for body in [raw,th])
        if v == 'v01':
            for r in d:
                r['trap'], r['label'] = int(r['variant']=='trap'), r['label_emergent']
        if v == 'v03':
            cal = [r for r in d if r['split']=='calibration']
            test = [r for r in d if r['split']=='blind_test']
        else:
            cal = [r for r in d if int(r['seed'])%2==0]
            test = [r for r in d if int(r['seed'])%2==1]
        axes = {
            'v01': 'recursion coherence persistence contradiction_inv modal_tightness resilience cost_efficiency',
            'v02_five': 'nu_s eta_c T_p C_supp M_tight R_pert E_eff'
        }.get(v, 'recursion coherence_eff persistence contradiction_resolved modal_tightness resilience syntactic_efficiency').split()
        record, others = overlap(cal, test, axes)
        record['axes'] = axes
        record['source_rows'] = len(d)
        record['results'] = {}
        if v == 'v03':
            added = [r for r in d if r['source']=='v0.3_added']
            record['order_equals_label_added'] = sum(float(r['order_param'])==int(r['label']) for r in added)
            record['added_rows'] = len(added)
            record['reused_input_byte_identical'] = True
        for t in thresholds:
            s, method = t['suite'], t['metric']
            h = float(t['threshold_trained_even_seeds' if v=='v01' else 'threshold'])
            group = lambda rows: [r for r in rows if s=='ALL' or r['suite']==s]
            summary = table(group(test), method, h)
            ref = index.pop((v,s,method))
            require(abs(summary['ba']-float(t[metric])) < 1e-10 and float(ref['threshold'])==h, (v,s,method))
            for k in ['tp','tn','traps','trap_fp']:
                require(int(ref[k]) == summary[k], (v,s,method,k))
            comparisons = dict(cutoff=h, test=summary, no_exact_calibration_match=table(group(others),method,h))
            if v=='v03' and s=='ALL':
                for origin in ['v0.2_fixed_input','v0.3_added']:
                    comparisons[origin] = table([r for r in test if r['source']==origin],method,h)
            record['results'].setdefault(s,{})[method] = comparisons
        record['matched_native_statistics'] = len(thresholds)
        out[v] = record
    require(len(base)==126 and not index, 'native record coverage')
    return out


def corr(xs, ys):
    return statistics.correlation(xs,ys)


def modern():
    data = rows(PAPER / 'rows.csv')
    require(HASHES['papers/ent-bench-v04/rows.csv']=='e8c78c3e2e03e0a40cd8cb34081723661c09f95e571176eb8cc2c151d74c4f10','v0.4 file')
    axes = 'nu_s_recursion eta_c_coherence T_p_persistence C_lambda_resolved M_tight_modal R_pert_resilience E_syn_efficiency'.split()
    for r in data:
        r['trap'] = r['is_trap']
        x = vector(r,axes)
        geo = math.prod(max(v,1e-6) for v in x)**(1/7)
        require(abs(math.sqrt(min(x)*geo)-float(r['S_structurist']))<1e-12,'v0.4 equation')
    cal = [r for r in data if r['split']=='calibration']
    test = [r for r in data if r['split']=='blind_test']
    record, _ = overlap(cal,test,axes)
    record['axes'] = axes
    record['source_rows'] = len(data)
    record['composite'] = table(test,'S_structurist',0.29867192887087274)
    x = [float(r['S_structurist']) for r in test]
    y = [int(r['label']) for r in test]
    order = [float(r['order_param']) for r in test]
    ordinary = [r for r in test if int(r['trap'])==0]
    bands = {'all':test, 'ordinary':ordinary,
             'near':[r for r in ordinary if abs(float(r['control_param'])-float(r['family_threshold']))<=.075],
             'far':[r for r in ordinary if abs(float(r['control_param'])-float(r['family_threshold']))>.075]}
    record['correlations'] = {}
    for b, subset in bands.items():
        def column(k):
            return [float(r[k]) for r in subset]
        metrics = ['S_structurist','order_param','S_geo']
        record['correlations'][b] = dict(n=len(subset),
            pearson_with_target={k:corr(column(k),column('label')) for k in metrics},
            pearson_with_composite={k:corr(column(k),column('S_structurist')) for k in metrics[1:]})
    record['pearson_target'] = corr(x,y)
    record['pearson_order'] = corr(x,order)
    pos, neg = ([s for s,v in zip(x,y) if v==i] for i in [1,0])
    record['auc'] = sum((a>b)+(a==b)/2 for a in pos for b in neg)/(len(pos)*len(neg))
    return record


def confirm():
    data = rows(PAPER / 'confirmation.csv')
    methods = ['S_structurist','order_param','S_geo','linear']
    bands = ['all','ordinary','near','far']
    seeds = range(8455,8555)
    keys = {(int(d['seed']),d['band'],d['method']):d for d in data}
    require(len(keys)==len(data)==1600, 'confirmation size')
    fields = ['n','tp','tn','fp','fn','trap_fp']
    out = {}
    for seed in seeds:
        for m in methods:
            rows4 = [keys[seed,b,m] for b in bands]
            for field in fields:
                all_n, ordinary, near, far = [int(r[field]) for r in rows4]
                require(near+far==ordinary, 'ordinary partition')
                delta = {'n':224,'tp':0,'fn':0,'fp':int(rows4[0]['trap_fp']),
                         'tn':224-int(rows4[0]['trap_fp']),'trap_fp':int(rows4[0]['trap_fp'])}
                require(all_n-ordinary==delta[field], 'trap partition')
    for b in bands:
        values = {}
        out[b] = {}
        for m in methods:
            totals = Counter()
            values[m] = []
            for seed in seeds:
                r = keys[seed,b,m]
                counts = {k:int(r[k]) for k in fields}
                n,tp,tn,fp,fn,tfp = [counts[k] for k in fields]
                require(tp+tn+fp+fn==n and 0<=tfp<=fp,'counts')
                ref = keys[seed,b,methods[0]]
                require(n==int(ref['n']) and tp+fn==int(ref['tp'])+int(ref['fn']),'pairing')
                ba = (Fraction(tp,tp+fn)+Fraction(tn,tn+fp))/2
                require(abs(float(ba)-float(r['ba']))<1e-13,'BA')
                values[m].append(ba)
                totals.update(counts)
            gap = [s-v for s,v in zip(values[methods[0]],values[m])]
            out[b][m] = dict(totals=dict(totals), mean_ba=float(statistics.mean(values[m])),
                             mean_composite_minus_method=float(statistics.mean(gap)),
                             paired_mcse=statistics.stdev([float(x) for x in gap])/math.sqrt(len(gap)),
                             composite_wins=sum(x>0 for x in gap), ties=sum(x==0 for x in gap))
    c,o,g,l = (out['near'][m]['totals'] for m in methods)
    saved = (o['fp']+o['fn'])-(c['fp']+c['fn'])
    lower = Fraction(c['fp']-g['fp'],g['fn']-c['fn'])
    upper = Fraction(l['fp']-c['fp'],c['fn']-l['fn'])
    require(g['fp']<c['fp']<l['fp'] and g['fn']>c['fn']>l['fn'],'tradeoff ordering')
    out['near_pooled_descriptive'] = dict(
        errors_saved_vs_order=saved, fraction_of_order_errors_saved=saved/(o['fp']+o['fn']),
        false_alarms_saved=o['fp']-c['fp'], misses_saved=o['fn']-c['fn'],
        fraction_of_net_saving_from_false_alarms=(o['fp']-c['fp'])/saved,
        miss_to_false_alarm_cost_ratio_must_exceed_to_beat_geometric=str(lower),
        miss_to_false_alarm_cost_ratio_must_fall_below_to_beat_linear=str(upper),
        positive_ratio_beating_both_exists=lower<upper)
    return out


def oscillator():
    path = ROOT / 'docs/integrity-2026-12-16/falsifiers/results/oscillator_cases.csv'
    d = rows(path)
    labels = {}
    points = set()
    for r in d:
        k, delta, score = [Fraction(r[key]) for key in ['k','d','initial_score']]
        require(score == k/(delta**2/4+Fraction(1,16)), 'oscillator score')
        locked = k>delta
        require((r['expected_long_time_regime']!='slip')==locked, 'analytical threshold')
        require(all((float(r[key]) < math.tau)==locked for key in ['psi_H_DOP853','psi_H_RK45']),'solver classification')
        labels.setdefault(score,Counter())[locked] += 1
        points.add((k,delta))
    require(points=={(Fraction(k,8),Fraction(d,8)) for k in range(1,33) for d in range(1,33) if k!=d} and len(d)==992,'grid')
    high = sum((v for s,v in labels.items() if s>4), Counter())
    return dict(n=len(d), locks=sum(v[True] for v in labels.values()),
                above_four=sum(high.values()), locks_above_four=high[True],
                mixed_scores=sum(len(v)>1 for v in labels.values()),
                minimum_scalar_errors=sum(min(v[False],v[True]) for v in labels.values()))


if __name__=='__main__':
    result = dict(scope='Internal numerical check on previously released synthetic data. No new trial or inference.',
                  v01_to_v03=old(),v04=modern(),confirmation=confirm(),oscillator=oscillator(),
                  sha256=HASHES)
    print(json.dumps(result,indent=2,allow_nan=False))
