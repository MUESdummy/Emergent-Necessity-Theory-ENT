#!/usr/bin/env python3
"""Reproduce the ENT documentary audit. Python 3.8+; standard library only.

Print the deterministic JSON report:
    python3 scripts/verify_ent_proxy_audit.py

Also write all 4,225 grid inputs and both comparison results as JSON Lines:
    python3 scripts/verify_ent_proxy_audit.py --cases ent-proxy-grid.jsonl

Exact rational numbers in worked examples are serialized as strings.
The grids enumerate mathematical cases. The script takes no experimental data.
"""

import argparse
from contextlib import nullcontext
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sign(number):
    return (number > 0) - (number < 0)


def score(numerator, denominator):
    if denominator <= 0:
        raise ValueError("This instrument requires a positive denominator.")
    return Fraction(numerator, denominator)


def finite_comparisons():
    for n1, b1, n2, b2 in product(range(-4, 5), range(1, 6), range(-4, 5), range(1, 6)):
        observed = score(n2, b2) - score(n1, b1)
        cross_product = n2 * b1 - n1 * b2
        yield (n1, b1, n2, b2), sign(observed), sign(cross_product)


def affine_slope_comparisons():
    h = Fraction(1, 8)
    for n, b, dn, db in product(range(-4, 5), range(1, 6), range(-2, 3), range(-3, 4)):
        # Linear numerator and denominator around P=0. Both end costs are positive.
        before = score(n - h * dn, b - h * db)
        after = score(n + h * dn, b + h * db)
        centered_slope = (after - before) / (2 * h)
        derivative = Fraction(b * dn - n * db, b ** 2)
        yield (n, b, dn, db), sign(centered_slope), sign(derivative)


def reciprocal_comparisons():
    for u, v, w, x in product(range(1, 6), repeat=4):
        q, c = Fraction(u, v), Fraction(w, x)
        yield (u, v, w, x), q >= c, 1 / q <= 1 / c


def grid(name, fields, cases, expected_count, output):
    count = 0
    distribution = {}
    for inputs, direct, formula in cases:
        if direct != formula:
            raise ValueError(f"{name} at {inputs}: direct={direct}, formula={formula}")
        label = str(direct).lower()
        distribution[label] = distribution.get(label, 0) + 1
        count += 1
        if output is not None:
            record = {"grid": name, "inputs": dict(zip(fields, inputs)),
                      "direct": direct, "formula": formula}
            output.write(json.dumps(record, sort_keys=True) + "\n")
    require(count == expected_count, f"Unexpected {name} grid size: {count}")
    return {"cases": count, "mismatches": 0, "by_direct_result": distribution}


def falsification_table():
    # A = matched above-threshold exposure; S = persistent structure;
    # C = coherent behavior. Two directives to reject/revise are not negations.
    rows = []
    for above, structure, coherent in product((False, True), repeat=3):
        sufficiency_failure = above and not structure
        necessity_failure = structure and not above
        original_first_trigger = above and not structure
        original_second_trigger = above and coherent
        rows.append({
            "A": above, "S": structure, "C": coherent,
            "necessity_counterexample": necessity_failure,
            "sufficiency_counterexample": sufficiency_failure,
            "K84_first_trigger": original_first_trigger,
            "K84_second_trigger": original_second_trigger,
        })
    # If coherent behavior and persistent structure denote the same binary endpoint,
    # every A=true observation triggers the first or the second historical rule.
    matched = [r for r in rows if r["A"] and r["C"] == r["S"]]
    require(len(matched) == 2 and all(r["K84_first_trigger"] ^ r["K84_second_trigger"]
                                     for r in matched), "Exhaustivity with C=S")
    # Keeping endpoints distinct admits both an overlap and a gap.
    require(any(r["K84_first_trigger"] and r["K84_second_trigger"] for r in rows),
            "Missing overlap with distinct endpoints")
    require(any(r["A"] and not r["K84_first_trigger"] and not r["K84_second_trigger"]
                for r in rows), "Missing gap with distinct endpoints")
    return rows


def boundaries_and_witnesses():
    for invalid in (0, -1):
        try:
            score(1, invalid)
        except ValueError:
            continue
        raise ValueError(f"Invalid denominator accepted: {invalid}")
    require(score(0, 2) == score(0, 3) == 0, "Zero numerator")
    require(score(-1, 2) < score(-1, 3), "Signed cost partial")

    q, c = Fraction(-1), Fraction(1)
    require((q >= c) != (1 / q <= 1 / c), "Cross-zero reciprocal counterexample")
    require((q >= -2) != (q / -2 >= 1), "Negative cutoff reverses normalization")
    require(q - 0 < 0, "Margin at a zero cutoff")

    load, support, epsilon = 2, 1, Fraction(1, 10)
    inverse_load = (support + epsilon) / load
    swapped = support / (load + epsilon)
    require((inverse_load, swapped) == (Fraction(11, 20), Fraction(10, 21)),
            "Regularizer after exchanging numerator and denominator")

    trace = [Fraction(1, 2), Fraction(9, 5)]
    mean = sum(trace) / len(trace)
    require(mean == Fraction(23, 20) and min(trace) < 1, "Dwell versus mean")
    trace2 = [Fraction(1, 2), Fraction(3, 2)]
    mean_of_inverses = sum(1 / reading for reading in trace2) / len(trace2)
    inverse_of_mean = len(trace2) / sum(trace2)
    require((mean_of_inverses, inverse_of_mean) == (Fraction(4, 3), 1),
            "Averaging order")

    benign = [Fraction(9, 10), Fraction(1, 10)]
    adverse = benign[::-1]
    # Equal multisets give exactly equal Shannon sums; no rounded logs required.
    require(sorted(benign) == sorted(adverse) and sum(benign) == 1, "Entropy equality")
    choices = [p.index(max(p)) for p in (benign, adverse)]
    require(choices == [0, 1] and max(benign) == max(adverse), "Changed argmax")
    return {
        "denominators_rejected": [0, -1],
        "signed_reciprocal_example": {"q": str(q), "c": str(c)},
        "reciprocal_of_regularized_load": str(inverse_load),
        "swapped_regularized_ratio": str(swapped),
        "mean_of_equal_duration_readings": str(mean),
        "all_readings_ge_one": all(value >= 1 for value in trace),
        "mean_of_reciprocals": str(mean_of_inverses),
        "reciprocal_of_mean": str(inverse_of_mean),
        "entropy_permutation": {
            "benign": list(map(str, benign)), "adverse": list(map(str, adverse)),
            "correct_index": 0, "argmax_indices": choices,
            "selected_probabilities": [str(max(benign)), str(max(adverse))],
            "entropy_difference": "0", "paired_score_for_positive_cost": "0",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, help="write every grid case as JSON Lines")
    args = parser.parse_args()
    output = args.cases.open("w", encoding="utf-8") if args.cases else nullcontext(None)
    with output as stream:
        grids = {
            "finite": grid("finite", ["n1", "b1", "n2", "b2"],
                           finite_comparisons(), 2025, stream),
            "affine": grid("affine", ["n", "b", "dn", "db"],
                           affine_slope_comparisons(), 1575, stream),
            "positive_reciprocal": grid("positive_reciprocal", ["u", "v", "w", "x"],
                                        reciprocal_comparisons(), 625, stream),
        }
    result = {
        "record": "ENT-AI-SIGN-001", "grids": grids,
        "total_grid_cases": sum(item["cases"] for item in grids.values()),
        "logic_rows": falsification_table(), "constructed_examples": boundaries_and_witnesses(),
        "empirical_samples": 0,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
