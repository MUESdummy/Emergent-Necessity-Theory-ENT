"""Offline checks for recorded evidence. Python 3.11+ standard library, no downloads."""
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def check(value, message):
    if not value:
        raise ValueError(message)


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def records(name):
    return list(csv.DictReader((ROOT / name).read_text(encoding='utf-8').splitlines()))


def run(directory, *args):
    return subprocess.check_output([sys.executable, '-B', *args], cwd=ROOT / directory, text=True)


def main():
    for path in ['replay/plan.sha256', 'bench/preflight.sha256', 'ai/lock.sha256',
                 'neuro/plan.sha256', 'neuro/sensitivity.sha256']:
        for line in (ROOT / path).read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            check(hashlib.sha256(((ROOT/path).parent/name).read_bytes()).hexdigest() == digest, path)
    files = ['v01.zip', 'v02_six.zip', 'v02_five.zip', 'v03.zip']
    replay = run('native', 'original.py', *files)
    check(replay == (ROOT/'native/native.csv').read_text(), 'historical counts')
    rows = records('native/native.csv')
    check(len(rows) == 126 and all(int(v['matches_1e_10']) for v in rows), 'historical accuracy')
    data = {entry['id']:entry for entry in read('evidence.json')['studies']}
    b = data['bench-04']
    check(math.isclose(b['balanced_accuracy'], (716/740 + 1269/1304)/2), 'original test')
    seeds = [v for v in records('replay/replicates.csv') if v['predictor'] == 'S_structurist']
    check([int(v['seed']) for v in seeds] == list(range(8405, 8455)), 'draws')
    for col, value in [('balanced_accuracy', b['repeated_ba']['S_structurist']),
                       ('shuffled_balanced_accuracy', b['shuffled_ba'])]:
        check(math.isclose(math.fsum(float(r[col]) for r in seeds)/50, value), col)
    for name in ('rc', 'majority'):
        p = data[name]
        for key in ('score','prior_delivery_and_bit_accuracy'):
            x = p[key]
            tp, tn, fp, fn = (x[j] for j in ('tp','tn','fp','fn'))
            check(tp+tn+fp+fn == p['trials'] == 4608, name)
            check(math.isclose((tp/(tp+fn) + tn/(tn+fp))/2, x['BA']), key)
        check(p['cutoff'] == b['cutoff'] and (1 + p['score']['AUROC'])/2 < b['balanced_accuracy'], name)
    run('priorq', 'verify.py')
    run('ai', 'verify.py')
    for name, entry in read('ai/results.json').items():
        check(entry['totals'] == data['S-R1-'+name]['counts'] and not entry['competence'], name)
    for group in read('controls.json')['panels'].values():
        for key, value in group['totals'].items():
            check(sum(x[key] for x in group['items'].values()) == value, key)
    n = 0
    for name, p in read('neuro/results.json').items():
        v = p['primary']
        check(v['rank_AUC'] == data[name]['rank_AUC'], name)
        check(v['TP'] == v['FP'] == 0 and v['balanced_accuracy'] == 0.5, name)
        n += v['positive'] + v['negative']
    check(n == 5456, 'total blocks')
    print('Verified source locks, earlier tables, repeats, transfers, AI summaries and EEG counts.')
    print('This check does not repeat model inference, data acquisition or external validation.')


if __name__ == '__main__':
    main()
