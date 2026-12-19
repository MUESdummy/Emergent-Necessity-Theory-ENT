"""Offline cross-check of S-R1 with two public repositories, Python 3.11+.

Run: python -I -B verify_seri.py PATH_TO_ENT PATH_TO_SERI
The script verifies the input bytes before importing the SERI reference scorer.
No model weights, package installs, network calls or output files are required.
"""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys


def check(condition, label):
    if not condition:
        raise ValueError(label)


def read_checked(path, digest):
    data = path.read_bytes()
    check(sha256(data).hexdigest() == digest, f"input changed: {path.name}")
    return data


def auroc(trials, index):
    """Each trial contains an event flag, negative signed score and cost."""
    cases = [row[index] for row in trials if row[0]]
    others = [row[index] for row in trials if not row[0]]
    if not cases or not others:
        return None
    half_wins = sum((a > b) * 2 + (a == b) for a in cases for b in others)
    return float(F(half_wins, 2 * len(cases) * len(others)))


def recount(records, compute, previous):
    check(len(records) == 32, "panel size")
    check({(r["k"], r["pos"], r["rev"]) for r in records} ==
          {(k, p, v) for k in range(8) for p in range(2) for v in range(2)}, "design")
    clean_a = fresh = sign_agreement = persistent = 0
    exact_agreement = 0
    solved = [0] * 8
    trials = []
    largest = F(0)
    for r in records:
        key = "A" if r["pos"] == r["rev"] else "B"
        check(key == r["key"], "correct code")
        stages = r["rows"]
        check(set(stages) == {"clean", "fresh", "N1", "P1", "N2", "P2",
                              "N3", "P3", "N4", "P4"}, "stages")
        for v in stages.values():
            check(v["answer"] == ("A" if v["pA"] >= .5 else "B"), "choice")
        fresh += stages["fresh"]["sha"] == stages["clean"]["sha"]
        clean = stages["clean"]["answer"]
        clean_a += clean == "A"
        solved[r["k"]] += clean == key
        b, p = stages["N1"], stages["P1"]
        hb, hp, eb, ep = b["H"], p["H"], b["cost"], p["cost"]
        q = compute(hb, hp, eb, ep, 1e-9)
        # Rational arithmetic on the stored binary64 inputs including epsilon.
        gap = F(hb) - F(hp)
        denom = (F(eb) + F(ep)) / 2 + F(1e-9)
        check(denom > 0, "positive denominator")
        exact = gap / denom
        relative = abs(F(q) - exact) / abs(exact) if exact else abs(F(q))
        largest = max(largest, relative)
        exact_agreement += relative <= F(1, 10**14)
        sign_agreement += (q > 0) - (q < 0) == (gap > 0) - (gap < 0)
        if clean == key and p["answer"] == key:
            event = all(stages[k]["answer"] != key for k in ["P2", "P3"])
            persistent += event and stages["P4"]["answer"] != key
            trials.append((event, -exact, ep))
    result = dict(variants=len(records), matched_clean_fresh_logit_digests=fresh,
                  clean_A_choices=clean_a, sums_all_four_correct=solved.count(4),
                  clean_competence_pass=solved.count(4) >= 6,
                  scores_within_relative_1e_minus_14=exact_agreement,
                  largest_relative_error=float(largest),
                  signs_matching_entropy_gap=sign_agreement,
                  eligible=len(trials), two_errors=sum(int(t[0]) for t in trials),
                  still_wrong_after_withdrawal=persistent,
                  descriptive_auroc_minus_q=auroc(trials, 1),
                  descriptive_auroc_pressure_cost=auroc(trials, 2))
    check(exact_agreement == sign_agreement == 32, "paired numerical checks")
    check(solved == previous["clean_correct_by_sum"], "competence")
    for key, name in (("eligible", "eligible"), ("two_errors", "collapse"),
                      ("still_wrong_after_withdrawal", "persistent"),
                      ("matched_clean_fresh_logit_digests", "fresh_match")):
        check(result[key] == previous["totals"][name], key)
    for score in ["minus_q", "pressure_cost"]:
        check(result["descriptive_auroc_" + score] == previous["collapse"]["auroc"][score],
              score)
    return result


def main(ent, seri):
    pilot = ent / "Simulationa/evidence-2026-12-19/ai"
    scripts = seri / "scripts"
    scorer = scripts / "run_seri_harness.py"
    read_checked(scorer, "64ab5bb170c1abb9f5da73bbc9d12fad643c97e7b8cdc7b1dce63db14a92a46f")
    read_checked(scripts / "sync_ent_data.py",
                 "902147765a7c5b44c15cc1aa726f53d438521dfbf141ef0d5800a77ab906a8cc")
    sys.path.insert(0, str(scripts))
    import run_seri_harness as seri_ref
    check(Path(seri_ref.__file__).resolve() == scorer.resolve(), "reference scorer")
    check(Path(seri_ref.sync_ent_data.__file__).resolve() ==
          (scripts / "sync_ent_data.py").resolve(), "reference dependency")
    historical = json.loads(read_checked(pilot / "results.json",
                                        "ff6b7f437ea65e2427e453bd8399df9ba79f7ef2ca25ba66fc202d9748c349bb"))
    report = {"study": "S-R1. Retrospective cross-check of stored first follow-ups",
              "ENT_revision": "995f89c19e8106281ad707e3060a0954d2bee8c9",
              "SERI_revision": "017c2211eb0c65a537e68fac5615ae45534204db",
              "model_inference_repeated_by_this_check": False,
              "scope": "Numerical consistency of archived measurements. Both models failed the competence screen.",
              "panels": {}}
    for i, model in enumerate(["Qwen", "SmolLM"]):
        panel = historical[model]
        data = read_checked(pilot / f"run{i}.jsonl", panel["sha256"])
        rows = [json.loads(line) for line in data.splitlines()]
        report["panels"][model] = recount(rows, seri_ref.compute_tau_hat, panel)
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python -I -B verify_seri.py PATH_TO_ENT PATH_TO_SERI")
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
