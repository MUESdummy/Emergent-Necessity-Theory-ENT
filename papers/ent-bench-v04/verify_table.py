"""Independent ENT-Bench v0.4 table audit. No generator imports or network access.

First run replay/run.py RUN_DIRECTORY --repeat. Then use
python verify_table.py RUN_DIRECTORY REPLAY_DIRECTORY [ORIGINAL_ZIP]
Results go to stdout as JSON. The optional archive is read as data only.
Use Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3 for exact CSV replication.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

DIGEST = 'e8c78c3e2e03e0a40cd8cb34081723661c09f95e571176eb8cc2c151d74c4f10'
TARGET = 'S_structurist'
AXES = ['nu_s_recursion', 'eta_c_coherence', 'T_p_persistence',
        'C_lambda_resolved', 'M_tight_modal', 'R_pert_resilience', 'E_syn_efficiency']
SPLITS = ['calibration', 'validation', 'blind_test']


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=1e-12, equal_nan=False)


def threshold(scores, truth):
    # A common denominator permits exact integer comparison of balanced accuracies.
    q = np.unique(np.quantile(scores, np.linspace(.02, .98, 97)))
    calls = np.asarray(scores)[:, None] >= q
    y = np.asarray(truth, dtype=bool)
    weight = calls[y].sum(0) * (~y).sum() + (~calls[~y]).sum(0) * y.sum()
    return float(q[np.argmax(weight)])


def counts(d, name, cutoff):
    call = d[name].to_numpy() >= cutoff
    y = d.label.to_numpy() == 1
    trap = d.is_trap.to_numpy() == 1
    tp, fn = int(call[y].sum()), int((~call[y]).sum())
    tn, fp = int((~call[~y]).sum()), int(call[~y].sum())
    return dict(n=len(d), tp=tp, fn=fn, tn=tn, fp=fp, traps=int(trap.sum()),
                trap_fp=int(call[trap].sum()), accuracy=(tp + tn) / len(d),
                ba=(tp / (tp + fn) + tn / (tn + fp)) / 2,
                ordinary_ba=float((call[y].mean() + (~call[~y & ~trap]).mean()) / 2))


def archive_check(path, payload, replay, d, cuts):
    with ZipFile(path) as z:
        def read(name):
            return z.read('ent_bench_v0_4/' + name)

        require(payload == read('outputs/ent_bench_v0_4_raw_results.csv'), 'archive CSV')
        src = read('src/generate_ent_bench_v0_4_reference_slow.py')
        require(hashlib.sha256(src).hexdigest() ==
                'dad8ffb40a77dd90c2554ce471474c6f86ec086a8714b22bebdd522ff37a1c82',
                'archived source')
        require(src.splitlines()[10:206] == (replay / 'generator.py').read_bytes().splitlines()[4:],
                'numerical section')
        manifest = 'outputs/SHA256_MANIFEST.csv'
        entries = list(csv.DictReader(io.StringIO(read(manifest).decode())))
        failed = []
        for row in entries:
            data = read(row['path'])
            if len(data) != int(row['bytes']) or hashlib.sha256(data).hexdigest() != row['sha256']:
                failed.append(row['path'])
        require(len(entries) == 46 and failed == [manifest], 'unexpected manifest difference')
        tab = pd.read_csv(io.BytesIO(read('outputs/ent_bench_v0_4_cal_val_test_thresholds.csv')),
                          float_precision='round_trip')
        glob = tab[tab.scope == 'global']
        require(len(glob) == 30 and not glob.duplicated(['metric', 'split']).any(), 'archive keys')
        for item in glob.itertuples():
            tally = counts(d[d.split == item.split], item.metric, cuts[item.metric])
            close([item.n, item.threshold, item.balanced_accuracy, item.trap_fpr],
                  [tally['n'], cuts[item.metric], tally['ba'], tally['trap_fp'] / tally['traps']])
        return dict(csv_byte_equal=True, original_generator_lines_11_to_206_equal=True,
                    manifest_matches=45, manifest_mismatch=failed, global_metric_split_rows_checked=30)


def repeat_check(replay, audit, cuts):
    ref = pd.read_csv(replay / 'replicates.csv', float_precision='round_trip')
    actual = ref.set_index(['seed', 'predictor'])
    grid = pd.MultiIndex.from_product([range(8405, 8455), sorted(cuts)])
    require(actual.index.is_unique and actual.index.sort_values().equals(grid), 'repeat grid')
    require(audit['seeds'] == list(range(8405, 8455)) and len(audit['by_seed']) == 50, 'seeds')
    for seed, record in zip(audit['seeds'], audit['by_seed']):
        require(set(record) == set(cuts), 'predictor set')
        for key, values in record.items():
            close(actual.loc[(seed, key)].to_numpy(), [values[k] for k in
                  ['ba', 'trap_fp', 'ordinary_ba', 'permuted_ba']])
    ba = ref.pivot(index='seed', columns='predictor', values='balanced_accuracy')
    x = ba[TARGET]
    return dict(predictor_seed_records_checked=len(ref), mean_ba=ba.mean().to_dict(),
                composite_range=[float(x.min()), float(x.max())],
                composite_wins_over_all_axes=int((x > ba[AXES].max(axis=1)).sum()),
                composite_wins_over_geometric=int((x > ba.S_geo).sum()),
                composite_wins_over_linear=int((x > ba.linear).sum()),
                composite_mean_shuffled_ba=float(ref[ref.predictor == TARGET].shuffled_balanced_accuracy.mean()))


def verify(run, replay, archive):
    payload = (run / 'rows.csv').read_bytes()
    require(hashlib.sha256(payload).hexdigest() == DIGEST, 'historical CSV digest')
    d = pd.read_csv(io.BytesIO(payload), float_precision='round_trip')
    require(np.array_equal(d.seed_id, np.arange(len(d))), 'row sequence')
    cycle = np.repeat(SPLITS, [4, 2, 4])
    require(np.array_equal(cycle[d.seed_id % 10], d.split), 'split sequence')
    require(np.array_equal(d.label, (d.control_param >= d.family_threshold) & (d.is_trap == 0)),
            'generated targets')
    require(d.groupby(['suite', 'family']).split.nunique().eq(3).all(), 'family recurrence')
    x = d[AXES].to_numpy()
    require(((x >= 0) & (x <= 1)).all(), 'axes outside unit interval')
    # Reconstruct every archived aggregate score, including the five-axis variant.
    for prefix, values in [('S_', x), ('S_strict_', x[:, [0, 2, 3, 5, 6]])]:
        floor = values.min(axis=1)
        geom = np.exp(np.log(np.maximum(values, 1e-6)).mean(axis=1))
        close(d[prefix + 'gate'], floor)
        close(d[prefix + 'geo'], geom)
        close(d[prefix + 'structurist'], np.sqrt(floor * geom))
    close(d.S_CRD, (1 - d.CRD_raw) * d.T_p_persistence)
    close(d.S_mean_diag, x.mean(axis=1))
    audit = json.loads((run / 'audit.json').read_text())
    cal = d.split == 'calibration'
    matrix = np.column_stack([np.ones(len(x)), x])
    weights = np.linalg.lstsq(matrix[cal], d.label[cal], rcond=None)[0]
    d['linear'] = matrix @ weights
    names = list(d.filter(regex='^S_')) + AXES + ['order_param', 'control_param', 'linear']
    cuts = {name: threshold(d.loc[cal, name], d.label[cal]) for name in names}
    require(set(cuts) == set(audit['cutoffs']), 'cutoff names')
    for key, value in cuts.items():
        close(value, audit['cutoffs'][key])
    cut = cuts[TARGET]
    close(cut, 0.29867192887087274)
    test = d.split == 'blind_test'
    b = d[test]
    # The archive's separate compute_scores helper, applied to the stored axes only.
    alt = .55 * x.min(axis=1) + .45 * np.exp(np.log(x + 1e-6).mean(axis=1)).clip(0, 1)
    crd = d.M_tight_modal * d.T_p_persistence * d.R_pert_resilience
    helper = dict(absolute_tolerance=1e-10,
                  differing_scores=int((abs(alt - d[TARGET]) > 1e-10).sum()),
                  differing_crd=int((abs(crd - d.S_CRD) > 1e-10).sum()),
                  changed_test_calls=int((((alt >= cut) != (d[TARGET] >= cut)) & test).sum()))
    ordinary = b[b.is_trap == 0]
    near = abs(ordinary.control_param - ordinary.family_threshold) <= .075
    selected = [TARGET, 'order_param', 'S_geo']
    by_suite = {s: {key: counts(group, key, cuts[key]) for key in selected}
                for s, group in b.groupby('suite')}
    boundary = {region: {key: counts(group, key, cuts[key]) for key in selected} for region, group
                in [('absolute_margin_le_0.075', ordinary[near]), ('absolute_margin_gt_0.075', ordinary[~near])]}
    results = {key: counts(b, key, cuts[key]) for key in names}
    for name in names:
        for field in ['ba', 'trap_fp', 'ordinary_ba']:
            close(results[name][field], audit['original'][name][field])
    y = b.label == 1
    rank_sum = b[TARGET].rank(method='average')[y].sum()
    auc = (rank_sum - y.sum() * (y.sum() + 1) / 2) / (y.sum() * (~y).sum())
    out = dict(scope='Synthetic ENT-Bench v0.4. Suite and margin breakdowns are retrospective.',
               csv_sha256=DIGEST, csv_bytes=len(payload), rows=len(d), suites=d.suite.nunique(),
               positive=int(d.label.sum()), negative=int((d.label == 0).sum()), traps=int(d.is_trap.sum()),
               recurring_suite_family_pairs=d.groupby(['suite', 'family']).ngroups,
               cutoff=cut, helper=helper, composite_by_split={s: counts(d[d.split == s], TARGET, cut) for s in SPLITS},
               test_auc=float(auc), test_label_r=b[TARGET].corr(b.label), test_order_r=b[TARGET].corr(b.order_param),
               test=results, test_by_suite_global_cutoffs=by_suite, ordinary_test_by_margin=boundary,
               repeated_generator=repeat_check(replay, audit, cuts))
    if archive:
        out['source_archive'] = archive_check(archive, payload, replay, d, cuts)
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    parser.add_argument('replay', type=Path)
    parser.add_argument('archive', type=Path, nargs='?')
    print(json.dumps(verify(**vars(parser.parse_args())), indent=2, allow_nan=False))
