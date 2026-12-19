"""Fixed ENT-Bench v0.4 seed-level comparison. See confirmation-plan.md.
Run with Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3:
    python -B confirm.py unused_directory
"""
import csv
import hashlib
import json
from math import comb, fsum, sqrt
from pathlib import Path
from statistics import stdev
import sys

HERE = Path(__file__).resolve().parent
REPLAY = HERE.parents[1] / 'Simulationa/evidence-2026-12-19/replay'
LOCKS = {'run.py': '5bc1cef559ecd36f6d9bb6d88f158ce834de402db0e78aee42537482e537c7c8', 'generator.py': '148e53276dc1182f6cee0b22d94697cb45c4a011005c551b01b8bc5866c278f5', 'summary.json': '74722d47c14bd8d53fec92823675e3101e11b17a2720e354084f95c861eaff63'}
METHODS = ('S_structurist', 'order_param', 'S_geo', 'linear')
SEEDS = range(8455, 8555)


def run_seed(seed, replay, info):
    d = replay.augmented(replay.generate(seed), info['weight_intercept_then_axes'])
    test = d[d.split == 'blind_test']
    ordinary = test[test.is_trap == 0]
    if (len(test), len(ordinary), test.suite.nunique()) != (2044, 1820, 8):
        raise ValueError('test design changed')
    near = (ordinary.control_param - ordinary.family_threshold).abs() <= 0.075
    for band, panel in [('all', test), ('ordinary', ordinary),
                        ('near', ordinary[near]), ('far', ordinary[~near])]:
        y = panel.label.to_numpy() == 1
        trap = panel.is_trap.to_numpy() == 1
        for name in METHODS:
            p = panel[name].to_numpy() >= info['cutoffs'][name]
            tp, fn, tn, fp = [int(mask.sum()) for mask in (y&p, y&~p, ~y&~p, ~y&p)]
            pos, neg = tp + fn, tn + fp
            if not pos * neg:
                raise ValueError((seed, band, 'missing class'))
            numerator = tp * neg + tn * pos
            yield dict(seed=seed, band=band, method=name, n=len(panel), tp=tp, fn=fn, tn=tn,
                       fp=fp, trap_fp=int((trap & p).sum()), numerator=numerator,
                       ba=numerator / (2*pos*neg))


def summarize(rows):
    out = {}
    for band in ('all', 'ordinary', 'near', 'far'):
        block = {(r['seed'], r['method']): r for r in rows if r['band'] == band}
        ref = [block[s, METHODS[0]] for s in SEEDS]
        out[band] = {}
        for name in METHODS:
            alt = [block[s, name] for s in SEEDS]
            diff = [r['ba'] - a['ba'] for r, a in zip(ref, alt)]
            win = [r['numerator'] - a['numerator'] for r, a in zip(ref, alt)]
            out[band][name] = dict(mean_ba=fsum(a['ba'] for a in alt)/len(alt),
                composite_minus_method=fsum(diff)/len(diff), mcse=stdev(diff)/sqrt(len(diff)),
                composite_wins=sum(v > 0 for v in win), ties=sum(v == 0 for v in win),
                n=sum(a['n'] for a in alt), errors=sum(a['fp']+a['fn'] for a in alt),
                trap_fp=sum(a['trap_fp'] for a in alt))
    primary = out['near']['order_param']
    wins = primary['composite_wins']
    p = sum(comb(100, k) for k in range(wins, 101)) / 2**100
    return dict(scope='ENT-Bench v0.4 simulation. Seed is the unit. No external validation.',
                seeds=[8455, 8554], seed_count=100, primary='near, composite > order',
                strict_wins=wins, binomial_upper_tail=p, directional_criterion_met=p <= .05,
                mean_positive=primary['composite_minus_method'] > 0, descriptive=out)


def main(dest):
    for filename, digest in LOCKS.items():
        if hashlib.sha256((REPLAY / filename).read_bytes()).hexdigest() != digest:
            raise ValueError('Source changed: ' + filename)
    sys.path.insert(0, str(REPLAY))
    import run as replay
    info = json.loads((REPLAY / 'summary.json').read_text())
    dest.mkdir(exist_ok=False)
    rows = [r for seed in SEEDS for r in run_seed(seed, replay, info)]
    if len(rows) != 1600:
        raise ValueError('incomplete')
    with (dest / 'confirmation.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    (dest / 'confirmation.json').write_text(json.dumps(summarize(rows), indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
