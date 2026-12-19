"""Retrospective v0.4 diagnostic. Run from this folder, with the original replay scripts.
An existing scale in the generator defines the display bands. No thresholds are fit.
"""
import csv
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
REPLAY = ROOT / 'Simulationa/evidence-2026-12-19/replay'
sys.path.insert(0, str(REPLAY))
import run as replay

info = json.loads((REPLAY / 'summary.json').read_text())
names = ['S_structurist', 'order_param', 'S_geo', 'linear']
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow(['seed', 'band', 'method', 'n', 'tp', 'fn', 'tn', 'fp', 'balanced_accuracy'])
with (REPLAY / 'replicates.csv').open() as f:
    checks = {(int(r['seed']), r['predictor']):
                dict(ba=float(r['balanced_accuracy']), ordinary_ba=float(r['nontrap_balanced_accuracy']))
                for r in csv.DictReader(f)}
for seed in range(8404, 8455):
    d = replay.gen.df if seed == 8404 else replay.generate(seed)
    d = replay.augmented(d, np.array(info['weight_intercept_then_axes']))
    test = d[d.split == 'blind_test']
    ordinary = test[test.is_trap == 0]
    near = (ordinary.control_param - ordinary.family_threshold).abs() <= 0.075
    for name in names:
        cut = info['cutoffs'][name]
        for band, panel in [('all', test), ('ordinary', ordinary),
                            ('near', ordinary[near]), ('far', ordinary[~near])]:
            y = panel.label.to_numpy() == 1
            p = panel[name].to_numpy() >= cut
            tp, fn, tn, fp = [int(mask.sum()) for mask in (y&p, y&~p, ~y&~p, ~y&p)]
            ba = (tp/(tp+fn) + tn/(tn+fp))/2
            if band in ('all', 'ordinary'):
                source = info['original'][name] if seed == 8404 else checks[seed, name]
                key = 'ba' if band == 'all' else 'ordinary_ba'
                if abs(ba - source[key]) > 1e-12:
                    raise ValueError((seed, name, band))
            writer.writerow([seed, band, name, len(panel), tp, fn, tn, fp, ba])
