"""Second implementation for the ENT-Bench v0.4 synthetic experiment.

Run python audit_confirmation.py PATH_TO_PAPER_DIRECTORY > second_check.json.
Requires Python 3.12, NumPy 2.3.5, pandas 2.2.3. Takes the suite definitions
and frozen cutoffs/weights as data. No import from the benchmark or its tests.
The NumPy random number generator and the model specification remain shared.
"""
import ast
import hashlib
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import pandas as pd

METHODS = ['S_structurist', 'order_param', 'S_geo', 'linear']
BANDS = ['all', 'ordinary', 'near', 'far']
NOISE = dict(graph=.11, ising=.10, kuramoto=.12, cellular_automata=.16,
             reaction_diffusion=.16, wilson_cowan=.15, symbolic_ai=.17, random_boolean=.18)
STUDY = '652805f66d8b9165ac50afd5dc6166d036763510'


def require(ok, label):
    if not ok:
        raise ValueError(label)


def checked(path, digest):
    b = path.read_bytes()
    require(hashlib.sha256(b).hexdigest() == digest, path.name)
    return b


def panel(seed, specs, model):
    """Draw noisy base variables in the historical order. Compute the axes in arrays."""
    rng = np.random.default_rng(seed)
    u = rng.random

    def measure(mu, sd):
        return min(1., max(0., mu + rng.normal(0., sd)))

    samples = []
    for suite, design in specs.items():
        sd = NOISE[suite]
        for boundary in design['families'].values():
            for _ in range(design['n_per_family']):
                control = rng.uniform(.05, .95)
                delta = control - boundary
                latent = 1 / (1 + math.exp(-delta / .075))
                r = measure(.25 + .68 * latent, sd)
                h = measure(.2 + .72 * latent, sd)
                p = measure(.2 + .70 * latent - .1 * max(0., control - .85), sd)
                c = measure(.72 - .62 * latent + .1 * u(), sd)
                e = measure(.78 - .62 * latent + .12 * u(), sd)
                d = measure(.75 - .56 * latent + .05 * u(), sd)
                cost = measure(.18 + .45 * r + .22 * (1 - h) + .1 * u(), .08)
                if suite in {'symbolic_ai', 'reaction_diffusion', 'wilson_cowan'}:
                    cost = measure(cost + .06, .04)
                order = measure(.12 + .8 * latent, .9 * sd)
                samples.append((delta, False, r, h, p, c, e, d, cost, order))
        for _ in range(28 * len(design['traps'])):
            rng.uniform(.05, .95)
            samples.append((0., True, measure(.06 + .08*u(), .04), measure(.55 + .38*u(), .08),
                            measure(.70 + .25*u(), .06), measure(.10 + .20*u(), .06),
                            measure(.05 + .20*u(), .05), measure(.02 + .15*u(), .05),
                            measure(.03 + .18*u(), .04), measure(.62 + .34*u(), .08)))

    delta, trap, r, h, p, c, e, d, cost, order = np.array(samples, dtype=float).T
    ordinary = trap == 0
    y = ordinary & (delta >= 0)
    modal = (1-e) * (.22 + .78*np.sqrt(r))
    resilience = (1-d) * (.20 + .80*r) * (.35 + .65*p)
    support = (.30*r + .25*p + .25*h + .20*(1-c)) / (.30 + cost)
    efficiency = np.sqrt(r * (1 - np.abs(cost-.52)/.52)) * np.minimum(support, 1.)
    axes = np.column_stack([r, h, p, 1-c, modal, resilience, efficiency])
    geometric = np.maximum(axes, 1e-6).prod(axis=1) ** (1/7)
    score = np.sqrt(axes.min(axis=1) * geometric)
    b0, *weights = model['weight_intercept_then_axes']
    values = np.column_stack([score, order, geometric, b0 + axes @ weights])
    calls = values >= [model['cutoffs'][key] for key in METHODS]
    test = np.arange(len(y)) % 10 >= 6
    near = np.abs(delta) <= .075
    selectors = [test, test & ordinary, test & ordinary & near, test & ordinary & ~near]
    require((len(y), test.sum(), selectors[1].sum()) == (5110, 2044, 1820), seed)
    return y, ordinary, selectors, calls, values


def tally(seed, specs, model, reference=None):
    y, ordinary, selectors, calls, values = panel(seed, specs, model)
    if reference is not None:
        np.testing.assert_array_equal(reference.label, y)
        np.testing.assert_array_equal(reference.is_trap, ~ordinary)
        np.testing.assert_allclose(reference[METHODS[:3]], values[:, :3], rtol=0, atol=1e-12)
    for band, select in zip(BANDS, selectors):
        for method, call in zip(METHODS, calls.T):
            code = 2*y[select].astype(int) + call[select]
            tn, fp, fn, tp = map(int, np.bincount(code, minlength=4))
            ba = (F(tp, tp + fn) + F(tn, tn + fp)) / 2
            yield dict(seed=seed, band=band, method=method, n=int(select.sum()),
                       tp=tp, fn=fn, tn=tn, fp=fp, trap_fp=int(call[select & ~ordinary].sum()),
                       numerator=tp*(tn+fp)+tn*(tp+fn), ba=ba)


def compare(generated, path, fields):
    idx = ['seed', 'band', 'method']
    stored = pd.read_csv(path, float_precision='round_trip').rename(columns={'balanced_accuracy':'ba'})
    stored = stored.set_index(idx, verify_integrity=True).sort_index()
    actual = generated.set_index(idx, verify_integrity=True).sort_index()
    require(actual.index.equals(stored.index), path.name + ' keys')
    np.testing.assert_array_equal(actual[fields], stored[fields])
    np.testing.assert_allclose(actual.ba.astype(float), stored.ba, rtol=0, atol=2e-16)


def summaries(data):
    output = {}
    for band in BANDS:
        rows = data[data.band == band]
        rates = rows.pivot(index='seed', columns='method', values='ba')
        block = {}
        for key in METHODS:
            r = rows[rows.method == key]
            diff = rates.S_structurist - rates[key]
            n = len(diff)
            avg = sum(diff) / n
            err = math.sqrt(float(sum((x-avg)**2 for x in diff) / (n * (n-1))))
            block[key] = dict(mean_ba=float(sum(rates[key])/n), composite_minus_method=float(avg),
                              mcse=err, composite_wins=int((diff > 0).sum()), ties=int((diff == 0).sum()),
                              n=int(r.n.sum()), errors=int((r.fn+r.fp).sum()), trap_fp=int(r.trap_fp.sum()))
        output[band] = block
    return output


def audit(root):
    replay = root.parents[1] / 'Simulationa/evidence-2026-12-19/replay'
    checked(root/'confirm.py', '85c35d019beea7ea80d2187f307d797989764d444e650b119291fd0e8d372034')
    checked(root/'confirmation-plan.md', '206bc4378c9f357bc68a4da008f1a9f989d1a74f795fc5c38c5a730c09817167')
    tree = ast.parse(checked(replay/'generator.py', '148e53276dc1182f6cee0b22d94697cb45c4a011005c551b01b8bc5866c278f5'))
    specs = next(ast.literal_eval(s.value) for s in tree.body if isinstance(s, ast.Assign)
                 and getattr(s.targets[0], 'id', '') == 'suite_specs')
    model = json.loads(checked(replay/'summary.json', '74722d47c14bd8d53fec92823675e3101e11b17a2720e354084f95c861eaff63'))
    original = pd.read_csv(root/'rows.csv', float_precision='round_trip')
    data = pd.DataFrame(row for seed in range(8404, 8555)
                        for row in tally(seed, specs, model, original if seed == 8404 else None))
    basic = ['n','tp','fn','tn','fp']
    compare(data[data.seed < 8455], root/'margins.csv', basic)
    confirm = data[data.seed >= 8455]
    compare(confirm, root/'confirmation.csv', basic + ['trap_fp', 'numerator'])
    stats = summaries(confirm)
    stored = json.loads((root/'confirmation.json').read_text())
    for band in BANDS:
        for key in METHODS:
            for field, value in stats[band][key].items():
                reported = stored['descriptive'][band][key][field]
                require(abs(reported-value) <= 5e-16, (band, key, field))
    # Compute an exact tail by repeated convolution of fair Bernoulli variables.
    mass = [1]
    for _ in range(100):
        mass = [x+y for x, y in zip(mass+[0], [0]+mass)]
    threshold = next(k for k in range(101) if sum(mass[k:])*20 <= sum(mass))
    primary = stats['near']['order_param']
    wins = primary['composite_wins']
    prob = F(sum(mass[wins:]), sum(mass))
    require(stored['seeds'] == [8455, 8554] and stored['seed_count'] == 100, 'seeds')
    require(threshold == 59 and wins == stored['strict_wins'], 'wins')
    require(float(prob) == stored['binomial_upper_tail'], 'tail')
    require((wins >= threshold) == stored['directional_criterion_met'], 'direction')
    require((primary['composite_minus_method'] > 0) == stored['mean_positive'], 'mean')
    return dict(scope='Second implementation within one project, same synthetic design and NumPy RNG.',
                protocol_commit=STUDY, original_seed_score_check_rows=len(original),
                exploratory_records_matched=len(data)-len(confirm), confirmation_records_matched=len(confirm),
                primary_wins=wins, exact_binomial_tail=str(prob), tail=float(prob), critical_wins=threshold,
                descriptive=stats)


if __name__ == '__main__':
    print(json.dumps(audit(Path(sys.argv[1]).resolve()), indent=2, allow_nan=False))
