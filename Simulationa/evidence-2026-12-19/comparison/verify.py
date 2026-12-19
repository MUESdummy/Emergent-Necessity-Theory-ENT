"""Offline supplement verification. Python 3.11+, standard library, from an ENT checkout."""
from pathlib import Path
from statistics import mean
import csv
import json
import math
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
ROOT = HERE.parents[2]
PAPER = ROOT / 'papers/ent-bench-v04'


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def same(x, y):
    return math.isclose(x, y, abs_tol=2e-14, rel_tol=0)


def same_result(a, b):
    # statistics.correlation differs by a few ulps between Python 3.12 and 3.13.
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same_result(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(same_result(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        return same(a, b)
    return a == b


def data(path):
    return json.loads(path.read_text(encoding='utf8'))


def interval(k, n):
    # Exact equal-tail binomial confidence limits, by monotone bisection.
    def root(a):
        low, high = 0., 1.
        for _ in range(70):
            p=(low+high)/2
            prob=sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(a,n+1))
            if prob > 0.025:
                high=p
            else:
                low=p
        return (low+high)/2
    return [root(k),1-root(n-k)]


def main():
    old = data(HERE/'historical_results.json')
    replay = json.loads(subprocess.check_output([sys.executable, '-B', str(HERE/'historical_audit.py'), str(ROOT)]))
    require(same_result(old, replay),'historical input or result difference')
    subprocess.run([sys.executable,'-B',str(D/'paired/recount.py')], check=True)
    stored = data(HERE/'ranking.json')['results']
    with (HERE/'ranking.csv').open() as stream:
        raw = list(csv.DictReader(stream))
    require(len(stored)==9 and len(raw)==900,'ranking grid')
    for group, vals in stored.items():
        rows = [x for x in raw if x['group']==group]
        require([int(v['seed']) for v in rows]==list(range(8455,8555)),group)
        for k,v in vals['means'].items():
            require(same(mean(float(r[k]) for r in rows),v), k)
        for k,v in vals['sums'].items():
            require(sum(int(r[k]) for r in rows)==v,k)
        for key,record in vals['composite_vs'].items():
            metric='S_structurist_'+key.split('_')[-1]
            deltas=[float(r[metric])-float(r[key]) for r in rows]
            require(sum(x>1e-14 for x in deltas)==record['strict_wins'],key)
            require(sum(abs(x)<=1e-14 for x in deltas)==record['ties'],key)
            require(same(mean(deltas),record['delta']),key)
    combined=stored['combined']
    near=old['confirmation']['near']
    for method, record in near.items():
        require(same(record['mean_ba'],combined['means'][method+'_BA']),method)
        require(record['totals']['n']==combined['sums']['n']==30110,method)
    rows = combined['sums']
    pooled = old['confirmation']['near_pooled_descriptive']
    require(rows['corrected_by_composite']-rows['introduced_by_composite']==pooled['errors_saved_vs_order']==1778,'net')
    require(all(v['means']['S_structurist_AUROC']>v['means']['order_param_AUROC'] for v in stored.values()),'suite directions')
    vs=combined['composite_vs']
    wins=vs['order_param_BA']['strict_wins']
    require(wins==98 and vs['order_param_AUROC']['strict_wins']==98,'wins')
    require(vs['S_geo_AUROC']['strict_wins']==vs['S_geo_AUROC']['ties']==0,'geometric')
    require(vs['order_midpoint_BA']['strict_wins']==97,'midpoint')
    plan=data(PAPER/'confirmation.json')
    require(plan['strict_wins']==wins and plan['binomial_upper_tail']==sum(math.comb(100,j) for j in range(wins,101))/2**100,'primary tail')
    ci=interval(wins,100)
    require([round(x*100,2) for x in ci]==[92.96,99.76],'win limits')
    register = data(D/'evidence.json')
    studies = register['studies']
    seri = ('https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/'
            '48b0b6400d43fdeedc14b171a696f42689089499/archives/2026-12-19-')
    links = register['related_seri_studies']
    require([x['id'] for x in links] == ['S1', 'paired'], 'SERI link groups')
    targets = [links[0][k] for k in ('source','table','data')] + [links[1]['source']]
    require(targets == [seri + path for path in
            ('s1/README.md','s1/losses.csv','s1/findings.json','paired/README.md')], 'SERI source links')
    require(all(link.startswith('https://') for link in register['further_tables'] +
                [x['source'] for x in studies]), 'non-HTTPS study link')
    by_id={v['id']:v for v in studies}
    require(len(studies)==len(by_id),'duplicate study')
    reg=by_id['near-boundary']
    require(reg['means']==combined['means'] and reg['pooled']==rows and reg['primary_wins']==wins and reg['pooled_error_comparison']==pooled,'register')
    paired=data(D/'paired/results.json')
    require(by_id['paired-qwen']['pressure']==paired['neutral_correct_pressure'][0],'pressure')
    require(by_id['wording']['estimates']==paired['focus'],'wording')
    require('four_cell_forecasts' not in by_id['paired-qwen'], 'same-turn scope')
    future = by_id['M4-M5']['four_cell_forecasts']
    require(future == paired['forecast_aggregate_check'] and len(future) == 4, 'forecast rows')
    require(all(x['four_cell_auroc'] is None for x in future), 'missing classes')
    require(by_id['M4-M5']['source'] == seri+'sampling/forecast.csv', 'forecast source')
    control = by_id['cost-redraw']
    require(control['source'] == seri+'sampling/cost_redraw.csv', 'redraw source')
    with (D/'paired/input/cost_redraw.csv').open(encoding='utf-8') as stream:
        controls = [r for r in csv.DictReader(stream) if float(r['c']) == 0]
    require(len(controls) == len({r['name'] for r in controls}) == 4, 'redraw panels')
    require(all(int(r['histories']) == 96 and int(r['redraws_per_history']) ==
                control['redraws_per_history'] == 256 for r in controls), 'panel sizes')
    require(sum(int(r['histories']) for r in controls) == control['fixed_histories'] == 384, 'histories')
    require(control['fixed_histories'] * control['redraws_per_history'] ==
            control['total_cost_redraws'] == 98304, 'cost redraw count')
    require(all(float(r['original_disagreement']) == 0 and int(r['histories_straddling']) == 0
                for r in controls) and control['sign_changes'] == 0, 'sign at zero')
    print('Checked SERI links, 384 histories, 98,304 cost redraws and distinct forecast panels.')
    require(by_id['canal']['slots']==data(D/'canal/panama.json')['sensitivity']['slots']['all'],'canal')
    print('Checked historical rows, ranking summaries, draw intervals, paired records and registered estimates.')
    print('Exact 95% binomial win interval',ci)
    print('Use ranking.py and rank_validation.py for generation. See canal/README.md for field data.')


if __name__=='__main__':
    main()
