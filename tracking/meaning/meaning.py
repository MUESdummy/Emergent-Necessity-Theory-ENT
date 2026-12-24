#!/usr/bin/env python3
"""Replay a locked reference catalog without network access or production writes.

python3 meaning.py                       Check the frozen catalog and examples only.
python3 meaning.py --root /path/to/repo  Also compare selected working file bytes.
python3 meaning.py --git /path/to/repo   Also replay the original committed blobs.

The embedded digest guards against accidental drift. Use a trusted copy of the
verifier. A change requires a new reviewed record. Never auto-rewrite a baseline.
"""
import argparse
import os
import hashlib
import json
import subprocess
from fractions import Fraction as F
from pathlib import Path

from collections import Counter
from itertools import product

CATALOG = Path(__file__).with_name("meaning.json")
DIGEST = "5dd9b3380c5f549061f1efe209e512c3474547c3316ba117902ca2e624fdc4ca"


def require(condition, message):
    """Fail the check even when Python optimization disables assertions."""
    if not condition:
        raise ValueError(message)


def catalog(raw):
    """Verify the exact bytes, including UTF-8 spelling, before parsing."""
    require(hashlib.sha256(raw).hexdigest() == DIGEST, "catalog bytes changed")
    return json.loads(raw.decode("utf-8"))


def read_sources(record, root=None, git=None):
    """Read only pinned paths. Do not execute code taken from the checked source."""
    require((root is None) != (git is None), "choose one source mode")
    files = {}
    for path, item in record["sources"].items():
        if git is not None:
            ref = record["commit"] + ":" + path
            data = subprocess.check_output(["git", "--no-replace-objects", "-C", str(git),
                                            "cat-file", "blob", ref],
                                           env={"PATH": os.environ["PATH"], "GIT_CONFIG_NOSYSTEM":"1",
                                                "GIT_CONFIG_GLOBAL":os.devnull, "GIT_NO_LAZY_FETCH":"1"})
        else:
            file = root / path
            require(file.resolve().is_relative_to(root.resolve()) and not file.is_symlink(),
                    f"source is redirected: {path}")
            data = file.read_bytes()
        require(hashlib.sha256(data).hexdigest() == item["sha256"], f"changed bytes: {path}")
        files[path] = data.decode("utf-8")
    return files


def sign(x):
    return (x > 0) - (x < 0)


def check_grid(expected, pairs):
    """Compare exact decisions and their whole distribution to the audit."""
    totals = Counter()
    for outcome, alternative in pairs:
        require(outcome == alternative, "grid identity failed")
        totals[str(outcome).lower()] += 1
    require(totals == expected["by_direct_result"] and sum(totals.values()) == expected["cases"]
            and expected["mismatches"] == 0, "reference grid changed")


def replay(ref):
    """Use exact fractions to replay constructed cases, including signed values."""
    grid = ref["reference_grid"]
    nums, costs = range(-4, 5), range(1, 6)
    check_grid(grid["finite"], (
        (sign(F(y, b) - F(x, a)), sign(y * a - x * b))
        for x, a, y, b in product(nums, costs, nums, costs)))
    # Evaluate the function at +/- 1/8 using integer-scaled numerators and costs.
    check_grid(grid["affine"], (
        (sign(F(8*x+u, 8*a+v) - F(8*x-u, 8*a-v)), sign(a*u - x*v))
        for x, a, u, v in product(nums, costs, range(-2, 3), range(-3, 4))))
    check_grid(grid["positive_reciprocal"], (
        (F(x, a) >= F(y, b), F(a, x) <= F(b, y))
        for x, a, y, b in product(costs, repeat=4)))
    require((-1 >= -2) != (F(-1, -2) >= 1), "negative threshold witness")
    series = [F(1, 2), F(9, 5)]
    require(sum(series)/2 == F(23, 20) and min(series)<1, "mean versus dwell")
    forms = ref["formulas"]
    require(forms["k84_raw"] == "tau = delta_S_syn / E_drift" and
            forms["wiki_gain"] == "tau = delta_S_syn / E_syn", "formula identity")
    return ["finite changes", "affine slopes", "positive reciprocals",
            "negative cutoff", "residence versus mean", "instrument separation"]


def compare(ref, sources):
    """Check provenance, test counts, historical logic and the quantum hold."""
    audit = json.loads(sources["docs/ENT_AI_Proxy_Sign_Convention_2026-12-03.json"])
    require({r["id"]: r["formula"] for r in audit["definitions"] if "formula" in r}
            == ref["formulas"], "historical formulas")
    report = audit["replication"]["results"]
    require(report["empirical_samples"] == 0 and report["total_grid_cases"] == 4225
            and report["grids"] == ref["reference_grid"], "grid scope")
    rows = report["logic_rows"]
    require(len(rows) == len({(r["A"], r["S"], r["C"]) for r in rows}) == 8, "logic coverage")
    for row in rows:
        a, s, c = row["A"], row["S"], row["C"]
        require(row["necessity_counterexample"] == (s and not a)
                and row["sufficiency_counterexample"] == (a and not s)
                and row["K84_first_trigger"] == (a and not s)
                and row["K84_second_trigger"] == (a and c), "threshold clauses")
    require("0.2 versus 1.5 | Integrity pause" in sources["docs/ENT_Public_Corrections_2026-12-13.md"],
            "quantum exclusion")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--git", type=Path, help="repository with the recorded commit")
    mode.add_argument("--root", type=Path, help="checkout containing current source files")
    args = parser.parse_args()
    try:
        ref = catalog(CATALOG.read_bytes())
        checks = replay(ref)
        verification = "CATALOG_ONLY"
        count = 0
        if args.root is not None or args.git is not None:
            files = read_sources(ref, args.root, args.git)
            compare(ref, files)
            count = len(files)
            verification = "WORKING_FILES" if args.root is not None else "HISTORICAL_COMMIT"
        print(json.dumps({"project": ref["project"], "reference_commit": ref["commit"],
                          "checked": verification, "source_files_verified": count,
                          "checks_passed": checks, "status": "PASS"}, ensure_ascii=False))
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError,
            IndexError, ArithmeticError) as error:
        raise SystemExit(f"REVIEW REQUIRED: {error}") from error


if __name__ == "__main__":
    main()
