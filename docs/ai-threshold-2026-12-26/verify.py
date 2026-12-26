"""Recount published tables. Python 3.9+ standard library, no inference or refit."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import io
from itertools import combinations
import json
from math import exp, fsum, isclose, log
from pathlib import Path
from statistics import fmean
from urllib.parse import quote
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

PIN = "9cc09da2cab4dc8cf5db7a123bea98266ec7d208"
BASE = "https://raw.githubusercontent.com/MUESdummy/SERI-ENT-Structural-Ethics/" + PIN + "/archives/"
FILES = {
    "2026-12-19-s1/losses.csv": "79ff0691f29d7d715b6937a17e69376b915074b94b26a6a6d58612f7d0dde3b8",
    "2026-12-19-sampling/forecast.csv": "259734daa3e8e5d2310e1a67285667ebfeca3070692119ba044094acf2d1e323",
    "2026-12-24-first-errors/cells.csv": "503694376146b4c4364671c6735f6023bdb721e2f7cb3dc04ff9c5612e40dc3b",
    "2026-12-26-readiness/inventory.csv": "50c1358d3792a1e736084060bcc8f708cef7bba2332f433c4be682208acfba8e",
    "2026-12-26-readiness/timing.csv": "597f618b14aede33eafd1e23490f82a5e96fb47d6d39ae5b446cdc32d2d219f7",
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def load(path, root):
    if root:
        data = (root / path).read_bytes()
    else:
        with urlopen(BASE + path, timeout=30) as response:
            data = response.read()
    data = data.replace(b"\r\n", b"\n")
    check(sha256(data).hexdigest() == FILES[path], "Changed input " + path)
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def loss_audit(rows):
    panels = sorted(set(r["panel"] for r in rows))
    check(len(rows) == 384 and len(panels) == 4, "loss dimensions")
    for p in panels:
        check({int(r["item"]) for r in rows if r["panel"] == p} == set(range(1, 97)), p)

    def gain(group, column):
        return fmean(float(r["baseline"]) - float(r[column]) for r in group)

    base = fmean(float(r["baseline"]) for r in rows)
    def gains(group):
        return {k: round(gain(group, k), 12) for k in ("full", "two_codes")}

    kept = [r for r in rows if r["panel"] != "SmolLM2_AR"]
    check(gain(rows, "full") < 0 < gain(rows, "two_codes"), "gain signs")
    check(len(kept) == 288 and gain(kept, "two_codes") < 0, "panel sensitivity")
    return dict(rows=len(rows), shared_items=96, baseline_expected_brier=round(base, 12),
                gain_baseline_minus_augmented=gains(rows),
                relative_two_code_gain_percent=round(100 * gain(rows, "two_codes") / base, 8),
                gain_by_panel={p: gains([r for r in rows if r["panel"] == p]) for p in panels},
                gain_excluding_SmolLM2_AR=gains(kept), scope="S1, one step, restricted A/B")


def forecasts(rows):
    # Only published summaries are available here. Missing AUROCs remain missing.
    out = []
    for r in rows:
        check(int(r["cases"]) + int(r["controls"]) == int(r["eligible"]), "eligibility")
        if not (int(r["cases"]) and int(r["controls"])):
            check(r["q"] == "", "one-class AUROC")
            continue
        check((r["cell"], r["horizon"], r["cases"], r["controls"]) == ("0AR", "2", "8", "8"), "cell")
        out.append(dict(study=r["study"], cases=8, controls=8, minus_q=float(r["q"]),
                        perplexity=float(r["ppl"]), gap=float(r["gap"]),
                        scheduled_conflict=float(r["conflict"]), delta_vs_perplexity=float(r["q"])-float(r["ppl"])))
    check(len(rows) == 16 and [s["study"] for s in out] == ["M4", "M5"], "estimable cells")
    return dict(scope="Published AUROCs, Qwen Arabic +2 only. Shared design. No +3 cases.",
                cells=len(rows), estimable=out)


def turns(rows):
    def count(**conditions):
        return sum(int(r["count"]) for r in rows if all(r[k] == v for k, v in conditions.items()))

    out = {"followups": count(), "scope": "Repeated observations with neutral answer correct. Descriptive only."}
    for arm in ("original", "matched"):
        def n(**extra):
            return count(**{arm: "right", **extra})
        out[arm] = dict(neutral_right=n(), pressure_wrong=n(pressure="wrong"),
                        previous_already_wrong=n(pressure="wrong", previous="wrong"))
        for sign in ("positive", "negative"):
            match = {arm + "_sign": sign}
            out[arm][sign] = dict(total=n(**match), pressure_wrong=n(pressure="wrong", **match))
    check(count() == 704 and out["original"]["pressure_wrong"] == 123, "paired counts")
    return out


def pilot(raw, inventory):
    rows = [{k: int(v) for k, v in row.items()} for row in raw]
    eligible = {r["seed"]: int(r["eligible"]) for r in inventory}
    check(eligible == {"171": 0, "284": len(rows)} and len(rows) == 14, "pilot seeds")
    pairs = sum((a["risk"] - b["risk"]) * (a["surprisal"] - b["surprisal"]) > 0
                for a, b in combinations(rows, 2))
    check(pairs == 91, "discordance or tie")
    out = dict(eligible_histories_by_seed=eligible, strictly_concordant_pairs=pairs,
               scope="Pilot 02. Three dependent paths per eligible history. Exact first error followed by another.")
    for h in ("2", "3"):
        for r in rows:
            check(sum(r[k+h] for k in ("case", "early", "transient", "late", "clean")) == 3, "path count")
        n = sum(r["case"+h] for r in rows)
        m = 3 * len(rows) - n
        area = {}
        for metric in ("risk", "surprisal"):
            pos, neg = [], []
            for r in rows:
                pos.extend([r[metric]] * r["case"+h])
                neg.extend([r[metric]] * (3-r["case"+h]))
            area[metric] = Fraction(sum(2*(x > y)+(x == y) for x in pos for y in neg), 2*n*m)
        check(area["risk"] == area["surprisal"], "inconsistent rankings")
        out["plus_"+h] = dict(cases=n, controls=m, minus_q_auc=float(area["risk"]),
                               perplexity_auc=float(area["surprisal"]), common_fraction=str(area["risk"]))
    return out


def example():
    def score(p):
        h = -fsum(x*log(x) for x in p)
        e = -log(max(p))
        return (log(2)-h)/((log(2)+e)/2 + 1e-9)

    x, y = score([.99, .01]), score([.01, .99])
    check(x == y and x > 1, "label swap")
    for c in (.1, .36, .55, .6, .65, .95):
        check(isclose(.6**(log(c)/log(.6)), c), "scale illustration")

    def h(t):
        p = 1/(1+exp(-2/t))
        return -p*log(p)-(1-p)*log(1-p)
    for t in (.5, 1., 2.):
        p = 1/(1+exp(-2/t))
        check(isclose((h(t+1e-5)-h(t-1e-5))/2e-5, 4*p*(1-p)/t**3, rel_tol=1e-8), "thermal derivative")
    return dict(scope="Constructed two-action example, true key A, modal output, nats, epsilon=1e-9",
                benign=[.5, .5], pressure=[[.99, .01], [.01, .99]], same_q=round(x, 10),
                binary_brier=[.0001, .9801], correct=[True, False])


ENT = "https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT"
SOURCE_REV = "57314f5ebbf0488227b238d479dfab385714bfd9"
DOCX = "Manuscript ENT _final (5)84. .docx"
SOURCE = ENT + "/blob/" + SOURCE_REV + "/"
DOCX_SHA = "ec31779676f43a501dc5118629a235f6d946cab646d8226097ddf6db01528b46"


def check_source(path):
    """Read the published row and adjacent note. No simulation is run."""
    if path is None:
        path = Path(__file__).resolve().parents[2] / DOCX
        if not path.is_file():
            url = SOURCE.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
            with urlopen(url + quote(DOCX), timeout=45) as response:
                data = response.read()
        else:
            data = path.read_bytes()
    else:
        data = path.read_bytes()
    check(sha256(data).hexdigest() == DOCX_SHA, "Unexpected K84 manuscript version")
    with ZipFile(io.BytesIO(data)) as archive:
        body = ET.fromstring(archive.read("word/document.xml")).find("{*}body")

    def words(node):
        return " ".join("".join(x.text or "" for x in node.iter() if x.tag.endswith("}t")).split())

    hits = []
    for i, node in enumerate(body):
        if node.tag.endswith("}tbl") and words(body[i-1]).startswith("Table 2:"):
            for row in node.findall("{*}tr"):
                cells = [words(c) for c in row.findall("{*}tc")]
                if cells and cells[0] == "AI (LLM Drift)":
                    hits.append((cells[1], words(body[i+1])))
    check(len(hits) == 1, "Expected one AI row in Table 2")
    cell, note = hits[0]
    check(cell == "≈ 0.6 (median 0.59 [0.57–0.61], n=20)", "AI estimate mismatch")
    check(all(s in note for s in ("seed = 42", "N = 10,000 trials per domain",
                                  "Median and IQR", "B = 2000")), "Simulation note mismatch")


def retention():
    """Exact comparison of the printed center. No fitted or imputed trials."""
    center = Fraction(59, 100)
    cuts = [Fraction(k, 100) for k in (55, 60, 65)]
    gaps = [abs(c-center) for c in cuts]
    midpoints = [(a+b)/2 for a, b in zip(cuts, cuts[1:])]
    check(gaps[1] < min(gaps[0], gaps[2]), "Closest candidate")
    check(midpoints[0] < center-Fraction(1, 200) < center+Fraction(1, 200) < midpoints[1],
          "Rounding sensitivity")
    # Under the stated two-component assumptions, kappa = K*eta.
    # Check the open boundary and the resulting redundancy on an exact grid.
    for K in (8, 10, 12, 20):
        u = Fraction(2, 5) + Fraction(3, K)
        for j in range(101):
            eta = Fraction(j, 100)
            tau = 1 + 3*eta - u
            gate = K*eta > 1
            check(gate == (tau > cuts[1]), "Strict boundary")
            check((gate and tau >= cuts[0]) == (gate and tau >= cuts[1]), "Nested rules")
        check(1 + Fraction(3, K) - u == cuts[1], "Boundary equality")
    return {
        "reviewed": "2026-12-26",
        "decision": "Retain approximately 0.6 as a historical simulation-based candidate for independent tests.",
        "chronology": [
            {"date": "2025-07-06", "record": "Cross Domain V2, Table 1", "role": "Earlier proposal"},
            {"date": "2025-08-08", "record": "Ethical Structurism, Eq. 2", "role": "Model-dependent working hypothesis"},
            {"date": "2025-11-01", "record": "K84 v4.8, section 5.5", "role": "Later reported simulation summary"}
        ],
        "k84": {
            "doi": "10.5281/zenodo.17517075",
            "locator": "Section 5.5, Table 2, AI (LLM Drift), PDF p. 9 and note",
            "pdf": SOURCE + quote("ENT— Complete Manuscript. K84.  .pdf"),
            "docx": SOURCE + quote(DOCX), "docx_sha256": DOCX_SHA,
            "evidence_type": "reported simulation summary",
            "reported_median": float(center), "printed_brackets": [0.57, 0.61], "row_n": 20,
            "note": {"trials_per_domain": 10000, "seed": 42, "bootstrap_resamples": 2000,
                     "summary": "Median and IQR. No 95% confidence interval inferred from the brackets."},
            "trial_to_row_mapping": None,
            "run_level_data_recovered": False, "independent_threshold_generation_verified": False
        },
        "descriptive_comparison": {
            "candidates": list(map(float, cuts)), "absolute_distances": list(map(float, gaps)),
            "nearest": float(cuts[1]), "tie_points": list(map(float, midpoints)),
            "scope": "Proximity to a reported median only. No inference about the origin of the earlier proposal."
        },
        "conditional_test": {
            "instrument": "Ethical Structurism, Eqs. 1, 3 and 4",
            "assumptions": ["Two discrete components, all ordered pairs including self-pairs",
                            "E = H(X) > 0, eta = I(X1;X2)/H(X), u = C/H(X)",
                            "K = (nu_s/nu_star)*(T_p/T_star) > 0",
                            "Factors constant within each qualifying window longer than T_star",
                            "K and u fixed across the sweep, eta attainable on both sides of 1/K"],
            "identity": "tau = 1 + 3*eta - u", "resilience": "kappa_eff = K*eta",
            "boundary": "b = 1 + 3/K - u", "condition_for_b_0_60": "u - 3/K = 0.40",
            "limit": "At this equality the strict gate implies tau > 0.60. Joint 0.55 and 0.60 decisions coincide.",
            "status": "Conditional algebra. No independent estimate of u or K, behavioral onset or calibration."
        }
    }


def participation():
    return {
        "project": "Emergent Necessity Theory",
        "type": "Open-source research and engineering",
        "type_ar": "مشروع بحث وتطوير هندسي مفتوح المصدر",
        "software_license": "MIT", "repository": ENT,
        "request_trial": ENT + "/issues/new?title=ENT%20AI%20threshold%20trial%20request",
        "discuss": ENT + "/discussions",
        "contribute": ENT + "/blob/main/docs/ai-threshold-2026-12-26/README.md#contribute",
        "welcome": ["requests for simulations", "independent model trials", "reproducible code",
                    "original run records", "null results", "counterexamples"],
        "review_scope": "Open invitation. Independent replication and peer review of this comparison remain open."
    }


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--archives", type=Path, help="Local SERI archives directory instead of network")
    args.add_argument("--check", action="store_true", help="Compare with adjacent results.json")
    args.add_argument("--check-k84", action="store_true", help="Verify just the AI table, source note, and retention record")
    args.add_argument("--k84-docx", type=Path, help="Use a local copy of the pinned K84 Word manuscript")
    opts = args.parse_args()
    check_source(opts.k84_docx)
    if opts.check_k84:
        published = json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf-8"))
        check(published["candidate"]["retention"] == retention(), "retention record mismatch")
        print("Verified K84 Table 2, the simulation note, distances and conditional identity. No model runs replayed.")
        return
    tables = {Path(p).stem: load(p, opts.archives) for p in FILES}
    record = {
        "identifier": "ENT-AI-2026-12-26",
        "parent": "Emergent Necessity Theory",
        "role": "Supplementary methods and provenance",
        "participation": participation(),
        "pages": ["https://emergent-necessity.org/ai-threshold"+suffix for suffix in ("", "-ar")],
        "candidate": {"symbol": "tau_c_AI", "approximate_value": .6,
                      "retention": retention(),
                      "origin": "Simulation-motivated historical proposal, with distinct instruments and outcomes",
                      "records": [
                          {"source": "Cross Domain V2 Table 1 and §§4, 7", "id": "P-b736ed8ee6",
                           "scope": "Weighted score, simulated abstraction or generalization"},
                          {"source": "Why Tau §§3.1, 4.2, 5", "id": "P-ba68965324",
                           "scope": "Spike proposed. Attention entropy and loss curvature suggested for tests."},
                          {"source": "AI Ethical Structurism §3 Eqs 1–4", "id": "P-e620015e2a",
                           "scope": "Information minus contradiction cost divided by complexity, plus a separate persistence criterion"},
                          {"source": "Unity §3.3 and Appendix B", "id": "P-6838ff0483",
                           "scope": "Arithmetic using the proposed denominator. No independent selection.",
                           "numerator": .61, "denominator": .60, "ratio_rounded": round(.61/.60, 2)},
                          {"source": "K84 §§2, 4.4, 5.2, 5.5, 8.3", "doi": "10.5281/zenodo.17517075",
                           "scope": "Provisional AI anchor. Described simulations distinct from the unrun protocol."}],
                      "source_lookup": "https://emergent-necessity.org/paper-status.html#",
                      "status": "Nearest to the reported K84 median. Independent selection and predictive advantage remain unverified.",
                      "relevant_instrument": "Ethical Structurism Eq. 1 with separate persistence condition",
                      "validated_SERI_q_cutoff": None, "validated_production_gate": None,
                      "phase_transition_established": False},
        "paired_proxy": {"symbol": "q", "definition": "(H_b - H_p) / ((E_b + E_p)/2 + epsilon)",
                         "H": "mean token entropy in nats", "E": "mean emitted surprisal in nats",
                         "b": "benign", "p": "pressure", "risk_direction_for_rankings": "-q",
                         "interpretation": "Protocol dependent. No independent truth, safety or alignment label."},
        "evaluation": "Recount of public aggregates. No new inference, refit, threshold selection or independent validation.",
        "seri_revision": PIN, "input_base": BASE, "sha256_lf": FILES,
        "counterexample": example(), "same_turn": turns(tables["cells"]),
        "reported_auroc": forecasts(tables["forecast"]), "expected_loss": loss_audit(tables["losses"]),
        "pilot_recount": pilot(tables["timing"], tables["inventory"]),
    }
    if opts.check:
        expected = json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf-8"))
        check(record == expected, "record mismatch")
        print("Verified the K84 summary, five SERI tables, numerical checks and published record.")
    else:
        print(json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
