"""A diagnostic for one new ENT-inspired observable, with no empirical data.

Run python oscillator_check.py OUTPUT_DIR with NumPy and SciPy installed.
The directory must be new. Cases are mathematical design points, not samples.
"""
import argparse
import csv
import hashlib
import json
import math
import platform
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir', type=Path)
    out = parser.parse_args().output_dir
    out.mkdir(parents=True, exist_ok=False)
    eps = F(1,16)
    horizon = 16 * math.pi
    cases = [(F(i,8), F(j,8)) for i in range(1,33) for j in range(1,33) if i != j]
    k, d = np.array(cases, dtype=float).T
    score = [a / (b*b/4 + eps) for a,b in cases]
    expected = [a > b for a,b in cases]
    at_origin = np.zeros_like(k)
    solutions = []
    for method,rtol,atol in [('DOP853',1e-10,1e-12),('RK45',1e-9,1e-11)]:
        sol = solve_ivp(lambda t,y: d-k*np.sin(y), (0,horizon), at_origin,
                        method=method, t_eval=[horizon], rtol=rtol, atol=atol)
        if not sol.success or not np.isfinite(sol.y).all():
            raise RuntimeError(sol.message)
        end = sol.y[:,0]
        # Starting aligned, all trajectories are monotone by the autonomous ODE.
        if not np.array_equal(end < 2*math.pi, expected):
            raise RuntimeError('Numerical endpoint classification disagrees with proof.')
        solutions.append(end)
    by_score = defaultdict(Counter)
    n_threshold_over_four = 0
    output = out/'oscillator_cases.csv'
    with output.open('w',newline='',encoding='utf-8') as f:
        columns = ('k','d','initial_score','fixed_d_boundary','k_minus_d',
                   'expected_long_time_regime','psi_H_DOP853','psi_H_RK45')
        writer = csv.writer(f)
        writer.writerow(columns)
        for i,((a,b),x,locked) in enumerate(zip(cases,score,expected)):
            boundary = b / (b*b/4 + eps)
            if (x > boundary) != locked or (x > 4 and not locked):
                raise AssertionError('Restricted result failed.')
            n_threshold_over_four += x > 4
            by_score[x][locked] += 1
            writer.writerow([a,b,x,boundary,a-b,'lock' if locked else 'slip',
                             float(solutions[0][i]),float(solutions[1][i])])
    # Exhaust all partitions induced by increasing threshold rules x >= c.
    # Sweeping tied scores together also covers every possible strict threshold.
    errors = sum(not y for y in expected)
    counts = [errors]
    for x in sorted(by_score):
        errors += by_score[x][True] - by_score[x][False]
        counts.append(errors)
    min_any = sum(min(z[False],z[True]) for z in by_score.values())
    if len(cases)!=992 or sum(expected)!=496 or min_any<1:
        raise AssertionError('Unexpected design or missing equal-score counterexample.')
    result = dict(
        scope='New deterministic mathematical diagnostic of one declared proxy. No empirical runs or held-out predictive estimate.',
        design='k and d each 1/8 through 32/8 in steps of 1/8. All 32 semistable equality cases are outside the two open regimes.',
        initial_phase_difference=0, epsilon=str(eps), horizon='16*pi',
        initial_score='k / (d^2 / 4 + epsilon)', ode='dpsi/ds = d - k * sin(psi)',
        numerical_test='No complete slip through the horizon iff unwrapped psi(H) < 2*pi for these monotone solutions.',
        solver_settings={'DOP853':{'rtol':1e-10,'atol':1e-12},'RK45':{'rtol':1e-9,'atol':1e-11}},
        rows=len(cases),stable_locks=sum(expected),slips=len(cases)-sum(expected),
        distinct_scores=len(by_score),mixed_label_score_groups=sum(len(v)==2 for v in by_score.values()),
        minimum_errors_any_deterministic_scalar_classifier=min_any,
        minimum_errors_increasing_scalar_threshold=min(counts),
        threshold_partitions_examined=len(counts),
        empirical_or_validation_interpretation=False,
        cases_strictly_above_4=n_threshold_over_four,
        slipping_cases_strictly_above_4=0,
        exact_boundary_errors_given_d=0,
        numerical_classification_mismatches={'DOP853':0,'RK45':0},
        max_absolute_difference_in_final_phase_between_solvers=float(np.max(abs(solutions[0]-solutions[1]))),
        python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
        csv_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'oscillator_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
