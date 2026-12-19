"""Check all 270 historical threshold records and public extracts. Run here."""
import csv
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

from verify_table import counts, require, close, threshold


def main():
    manifest = {v['path']: v for v in csv.DictReader(Path('historical-manifest.csv').read_text().splitlines())}
    for local, old in [('generator.py.txt', 'src/generate_ent_bench_v0_4_reference_slow.py'),
                       ('helper.py.txt', 'src/ent_bench_core_v0_4.py'),
                       ('rows.csv', 'outputs/ent_bench_v0_4_raw_results.csv'),
                       ('thresholds.csv', 'outputs/ent_bench_v0_4_cal_val_test_thresholds.csv')]:
        data = Path(local).read_bytes()
        require(len(data) == int(manifest[old]['bytes']), local)
        require(hashlib.sha256(data).hexdigest() == manifest[old]['sha256'], local)
    replay = Path('../../Simulationa/evidence-2026-12-19/replay')
    require(Path('generator.py.txt').read_bytes().splitlines()[10:206] ==
            (replay/'generator.py').read_bytes().splitlines()[4:], 'numeric source')
    d = pd.read_csv('rows.csv', float_precision='round_trip')
    tab = pd.read_csv('thresholds.csv', float_precision='round_trip')
    require(len(tab) == 270 and not tab.duplicated(['scope', 'metric', 'split']).any(), 'record keys')
    require(set(tab.scope) == {'global'} | {'suite:' + v for v in d.suite}, 'scopes')
    for (scope, name), group in tab.groupby(['scope', 'metric']):
        sub = d if scope == 'global' else d[d.suite == scope.split(':')[1]]
        cal = sub[sub.split == 'calibration']
        cut = threshold(cal[name], cal.label)
        # Reproduce the archived implementation's binary64 comparison for exact BA ties.
        if not np.isclose(cut, group.iloc[0].threshold, rtol=0, atol=1e-12):
            opts = np.unique(np.quantile(cal[name], np.linspace(.02, .98, 97)))
            chosen = max(opts, key=lambda q: counts(cal, name, q)['ba'])
            close(counts(cal, name, chosen)['ba'], counts(cal, name, cut)['ba'])
            print('Calibration tie at floating-point precision:', scope, name, cut, chosen)
            cut = chosen
        for r in group.itertuples():
            x = counts(sub[sub.split == r.split], name, cut)
            close([r.n, r.threshold, r.trained_calibration_ba, r.balanced_accuracy, r.trap_fpr],
                  [x['n'], cut, counts(cal, name, cut)['ba'], x['ba'], x['trap_fp']/x['traps']])
    print('Verified four historic extracts, numerical source lines and 270 threshold records.')


if __name__ == '__main__':
    main()
