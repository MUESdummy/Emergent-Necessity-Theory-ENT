"""Offline audit of the pinned ENT simulation examples. Requires Python 3 and NumPy."""
import ast
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np

if __package__:
    from .quantum_history import SOURCE, historical_bytes
else:
    from quantum_history import SOURCE, historical_bytes

HERE = Path(__file__).resolve().parent


def protein():
    """Recompute the numerical core of protein_validation.py, lines 9–51."""
    def potential(x, y):
        return (0.5 * np.exp(1 - 1.4*x**2 - y**2)
                + 1.2 * np.exp(-0.8*(x-0.5)**2 - 0.9*(y+0.5)**2))

    rng = np.random.RandomState(42)
    x = y = 1.5
    dt, gamma, h = 0.01, 0.1, 1e-5
    amp = np.sqrt(2 * 0.596 * dt / gamma)
    fret = np.empty(5000)
    for i in range(len(fret)):
        baseline = potential(x, y)
        dx = (potential(x+h, y)-baseline) / h
        dy = (potential(x, y+h)-baseline) / h
        x += -dx*dt/gamma + amp*rng.normal()
        y += -dy*dt/gamma + amp*rng.normal()
        fret[i] = 1 / (1 + np.exp(-2*(x**2+y**2)))
    t = np.arange(len(fret))*dt
    kappa = -np.log(fret/fret[0]) / (-np.log(0.7))
    indices = np.flatnonzero(kappa > 1.2)
    return dict(n=len(t), kappa_mean=float(kappa.mean()), kappa_max=float(kappa.max()),
                samples_over_1_2=len(indices), event_time=float(t[indices[0]]) if len(indices) else None,
                historical_argmax_index=int(np.argmax(kappa > 1.2)),
                gradient_numerical=float(-np.gradient(-np.log(fret+1e-10), t).mean()))


def reproduce(root):
    phi = np.linspace(0.1, 1.0, 100)
    k = 0.85*phi + 0.3 + np.random.RandomState(42).normal(0, 0.05, 100)
    slope, intercept = np.polyfit(phi, k, 1)
    rng = np.random.RandomState(42)
    score = abs(rng.normal(1, 0.3, 10000)) / np.sqrt(abs(rng.normal(0.5, 0.2, 10000)))
    x = np.linspace(0, 10, 1000)
    field = 2*np.exp(-0.5*((x-5)/1.5)**2)
    curvature = np.max(abs(np.gradient(np.gradient(field, x[1]), x[1])))
    diagonal = [int(-((-1)**(a+b) + (-1)**(b+c))) for a in range(2)
                for b in range(2) for c in range(2)]
    original = historical_bytes(root, SOURCE)
    try:
        ast.parse(original)
    except SyntaxError as exc:
        line = exc.lineno
    else:
        raise ValueError('Expected a syntax error in the historical quantum source.')
    passing = [m for m in range(1,1025) if -math.log2(m/1024) > 1.15]
    return {
        'protein': protein(),
        'iit': dict(n=len(k), r=float(np.corrcoef(phi, k)[0, 1]), slope=float(slope),
                    intercept=float(intercept)),
        'quantum': dict(parse_error_line=line, kappa_at_half=-math.log2(0.5),
                        passing_counts_in_1024=[min(passing), max(passing)]),
        'tsz': dict(fp_from_rounded_means=[1/(1+9*math.exp(-12*(0.267-v)))
                                           for v in (0.267, 0.266, 0.263, 0.278, 0.268)]),
        'xtc': dict(gamma_at_equal_rates=(1-0.75)/0.7, rate_at_035=0.75+0.7*0.35,
                    rate_at_040=0.75+0.7*0.40),
        'vacuum': dict(n=len(score), selected=int(sum(score >= 1.8)),
                       below_threshold_median=float(np.median(score[score < 1.8])),
                       exponential_dimensionless=float(np.exp(1.8-np.median(score[score < 1.8])))),
        'gravity': dict(grid_max=float(curvature), quotient=float(1e-19/curvature)),
        'qaoa': dict(hamiltonian_diagonal=diagonal, objective_max=-min(diagonal),
                     support_011_110=[-diagonal[3], -diagonal[6]], reported_fraction=1.982/2),
        'products': dict(quantum=0.1*1.17*(-0.002)*0.3, protein=2.5*1.28*12.1*0.9,
                         neural=0.8*1.18*0.15*1.2),
        'stsr': dict(gpt4=800/100*0.10*0.01, mues=500/100*0.90*3)
    }


def compare(x, y, path):
    if isinstance(x, dict):
        if x.keys() != y.keys():
            raise ValueError(path + ' fields differ')
        for key in x:
            compare(x[key], y[key], path+'.'+key)
    elif isinstance(x, list):
        if len(x) != len(y):
            raise ValueError(path + ' lengths differ')
        for i, item in enumerate(x):
            compare(item, y[i], f'{path}[{i}]')
    elif isinstance(x, float):
        if not math.isclose(x, y, rel_tol=1e-8, abs_tol=0):
            raise ValueError(f'{path} {x} != {y}')
    elif type(x) is not type(y) or x != y:
        raise ValueError(f'{path} {x} != {y}')


def main(root):
    data = json.loads((HERE/'results.json').read_text(encoding='utf-8'))
    verified = set()
    html = (root/'paper-status.html').read_text(encoding='utf-8')
    for entry in data['records'] + data['related'] + data['paper_index']:
        for url in entry['review_urls']:
            if 'id="' + url.split('#')[1] + '"' not in html:
                raise ValueError('Missing review anchor ' + url)
        for source in entry['sources']:
            path = source['path']
            if hashlib.sha256(historical_bytes(root, path)).hexdigest() != source['sha256']:
                raise ValueError('Changed source ' + path)
            verified.add(path)
    observed = reproduce(root)
    expected = {item['id']:item['checks'] for item in data['records'] + data['related']
                if 'checks' in item}
    compare(observed, expected, 'checks')
    print(json.dumps(observed, indent=2, allow_nan=False))
    print(f'Matched {len(verified)} source hashes, local review anchors and {len(observed)} check groups.')
    print('These diagnostics do not verify the original experiments or establish predictive accuracy.')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent)
