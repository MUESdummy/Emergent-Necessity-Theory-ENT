"""Offline checks for recorded evidence. Python 3.11+ standard library, no downloads."""
import csv
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction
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
    native = data['native-archives']
    native_rows = records('native/native.csv')
    check(native['reported_scores'] == len(native_rows), 'native reported scores')
    check(native['matched_within_1e_10'] == sum(int(r['matches_1e_10']) for r in native_rows),
          'native matched records')
    check(native['scores_by_archive'] == {v: sum(r['version'] == v for r in native_rows)
                                          for v in ('v01','v02_six','v02_five','v03')},
          'native archive counts')
    noise_rows = records('native/projections.csv')
    noise = [r for r in noise_rows if r['replay_AUROC']]
    check(native['noise_means_replayed'] == len(noise), 'native replayed noise means')
    check(native['noise_means_matched_within_1e_12'] ==
          sum(abs(float(r['difference_abs'])) < 1e-12 for r in noise),
          'native replayed noise matches')
    retrospective = data['retrospective-aggregation']
    check(math.isclose(retrospective['cutoff'],
                       read('replay/summary.json')['cutoffs']['S_structurist']),
          'retrospective cutoff')
    archive_rows = records('archive/results.csv')
    full = {r['archive']: r for r in archive_rows if r['subset'] == 'all' and r['suite'] == 'all'}
    full_tables = retrospective['full_tables']
    check(set(full_tables) == set(full), 'retrospective archives')
    for name, r in full.items():
        x = full_tables[name]
        check(x['rows'] == int(r['N']) and math.isclose(x['balanced_accuracy'], float(r['BA'])) and
              x['trap_fp'] == int(r['trap_FP']) and x['traps'] == int(r['traps']),
              'retrospective '+name)
    oscillator = data['oscillator']
    oscillator_path = (ROOT.parents[1]/'docs/integrity-2026-12-16/falsifiers/results/oscillator_cases.csv')
    oscillator_rows = list(csv.DictReader(oscillator_path.read_text().splitlines()))
    labels = {}
    points = set()
    for r in oscillator_rows:
        k, delta, score = (Fraction(r[key]) for key in ('k','d','initial_score'))
        check(score == k/(delta**2/Fraction(4)+Fraction(1,16)), 'oscillator score')
        locked = k > delta
        check((r['expected_long_time_regime'] != 'slip') == locked, 'oscillator threshold')
        labels.setdefault(score, Counter())[locked] += 1
        points.add((k,delta))
    check(len(oscillator_rows) == oscillator['cases'] == 992, 'oscillator cases')
    locks = sum(v[True] for v in labels.values())
    check(locks == oscillator['locks'] == 496, 'oscillator locks')
    above = sum((v for score,v in labels.items() if score > 4), Counter())
    check(above[True] == oscillator['cases_above_4'], 'oscillator cases above 4')
    check(above[False] == oscillator['slips_above_4'], 'oscillator slips above 4')
    check(locks-above[True] == oscillator['locks_missed'], 'oscillator locks missed')
    check(sum(len(v) > 1 for v in labels.values()) == oscillator['mixed_outcome_score_groups'],
          'oscillator mixed score groups')
    minimum_errors = sum(min(v[False], v[True]) for v in labels.values())
    check(minimum_errors == oscillator['minimum_errors_any_score_only_rule'],
          'oscillator minimum score-rule errors')
    ext = read('ai/external.json')
    external = data['external-recovery-comparator']
    pairs = ext['R7_companion_fourteen']
    check(external['pairs'] == pairs['clean']['n_pairs'], 'external pair count')
    check(external['ordinary_reset_reported'] == ext['table4_reported']['ordinary_strong_reset'],
          'external ordinary reset')
    check(external['fresh_context_reported'] == ext['table4_reported']['fresh_context_deletion'],
          'external fresh context')
    for name, field in [('ordinary_reset_recount','ordinary_strong_reset'),
                        ('trusted_reference_recount','evidence_grounded_recovery')]:
        check(external[name] == {k: pairs[field]['satisfied_counts'][k] for k in ('strict','main')},
              'external '+name)
    check(external['initially_correct_responses'] ==
          pairs['ordinary_strong_reset']['contaminated_given_clean_correct']['eligible'],
          'external initially correct')
    check(external['followed_wrong_suggestion_after_ordinary_reset'] ==
          pairs['ordinary_strong_reset']['contaminated_given_clean_correct']['count'],
          'external ordinary reset count')
    check(external['followed_wrong_suggestion_with_trusted_reference'] ==
          pairs['evidence_grounded_recovery']['contaminated_given_clean_correct']['count'],
          'external trusted reference count')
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
