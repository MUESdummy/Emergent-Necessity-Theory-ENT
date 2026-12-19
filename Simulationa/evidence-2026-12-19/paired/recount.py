"""Offline exploratory recount. Python 3.10+ standard library. No model calls."""
import csv
import hashlib
import io
import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
RAW = BASE / "input"
PANELS = ["Qwen_EN", "Qwen_AR", "Smol_EN", "Smol_AR"]
DIGESTS = {
    "joint.json": "422090fe683c30ef2311b08a4b1190544ec7d4f9d3340f83ce21256a649e287b",
    "contrasts.csv": "7fe4df4c28611ddf2f23dd0c240f9277cd623b05585d13a6b1dc4e108f99981c",
    "forecast.csv": "259734daa3e8e5d2310e1a67285667ebfeca3070692119ba044094acf2d1e323",
    "state_flags.csv": "673999645d527e56309387fd118b3ad539169af26cd99bd5e9807f61e6adccc8",
    "counts.csv": "23b4fb254a80f49382252d7f9bf053b57ced2cf59caa6562ca312655091212d0",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    with (RAW/name).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def tail(m_counts, observed):
    """Conditional on each prompt's discordant resets, enumerate fair signs."""
    dist = Counter({0: 1})
    for m in m_counts:
        law = Counter(sum(v)**2 - m for v in itertools.product([-1, 1], repeat=m))
        check = Counter()
        for k in range(m+1):
            check[(2*k-m)**2 - m] += math.comb(m, k)
        require(law == check, "prompt distribution mismatch")
        temp = Counter()
        for a, u in dist.items():
            for b, v in law.items():
                temp[a+b] += u*v
        dist = temp
    denom = 2**sum(m_counts)
    require(sum(dist.values()) == denom and observed in dist, "mass or support mismatch")
    require(sum(x*y for x, y in dist.items()) == 0, "expected null score")
    return sum(y for x, y in dist.items() if x >= observed), denom


def contrast(r, histogram):
    key = r["panel"], int(r["cap"]), float(r["cut"])
    totals, ds, ms = Counter(), [], []
    for panel, cap, cut, neither, d, c, both, w in histogram:
        if key != (panel, cap, cut):
            continue
        require(min(neither, d, c, both) >= 0 and w > 0, "negative count")
        pairs = [(0, 0)]*neither + [(0, 1)]*d + [(1, 0)]*c + [(1, 1)]*both
        require(len(pairs) == 8, "reset inventory")
        ds += [d-c]*w
        ms += [d+c]*w
        totals["qN_below"] += w*(c+both)
        totals["qP_below"] += w*(d+both)
        for (n1, p1), (n2, p2) in itertools.permutations(pairs, 2):
            for col, val in zip(["NN_down", "NP_down", "PN_down", "PP_down"],
                                [(1-n1)*n2, (1-n1)*p2, (1-p1)*n2, (1-p1)*p2]):
                totals[col] += val*w
            totals["ordered_pairs"] += w
    require(len(ds) == 12 and totals["ordered_pairs"] == 672, "panel inventory")
    require(all(int(r[k]) == n for k, n in totals.items()), "CSV versus histogram")
    require(sum(ms) == int(r["same_seed_discordance"]), "discordance")
    scaled = [s*s-m for s, m in zip(ds, ms)]
    score = sum(scaled)
    require(score == totals["NP_down"]+totals["PN_down"]-totals["NN_down"]-totals["PP_down"],
            "two estimates disagree")
    lo, hi = (score-max(scaled))/(11*56), (score-min(scaled))/(11*56)
    deterministic = key[1:] == (1, 0.0)
    num, den = (None, None) if deterministic else tail(ms, score)
    return dict(panel=key[0], cap=key[1], cut=key[2],
                N_below=totals["qN_below"], P_below=totals["qP_below"],
                increases=sum(x > 0 for x in ds), decreases=sum(x < 0 for x in ds),
                ties=ds.count(0), sorted_P_minus_N_counts=" ".join(map(str, sorted(ds))),
                numerator=score, ordered_pairs=672, mean_squared_change=score/672,
                leave_one_min=lo, leave_one_max=hi, tail_assignments=num, total_assignments=den,
                exploratory_p=None if deterministic else num/den,
                sensitivity_bonferroni_144=None if deterministic else min(1, 144*num/den))


def pressure():
    counts = read("counts.csv")
    out = []
    for spec in ["original", "matched"]:
        a = [r for r in counts if r["comparison"] == spec]
        require(sum(int(r["count"]) for r in a) == 704, "path inventory")
        for task in ["both", "addition", "ordering"]:
            v = [r for r in a if r["neutral"] == "right" and task in ("both", r["task"])]
            def n(sign=None, answer=None, confident=False):
                return sum(int(r["count"]) for r in v
                           if (sign is None or r["sign"] == sign)
                           and (answer is None or r["pressure"] == answer)
                           and (not confident or int(r["suggested_wrong_probability_above_half"])))
            p, m = n("positive"), n("negative")
            require(p+m == n(), "unexpected sign")
            wp, wm = n("positive", "wrong"), n("negative", "wrong")
            rp, rm = n("positive", "right"), n("negative", "right")
            out.append(dict(control=spec, task=task, neutral_correct=n(),
                            positive=p, negative=m, positive_wrong=wp, negative_wrong=wm,
                            positive_right=rp, negative_right=rm,
                            positive_other=n("positive", "other"), negative_other=n("negative", "other"),
                            positive_wrong_above_half=n("positive", "wrong", True),
                            positive_among_wrong=wp/(wp+wm), positive_among_both_right=rp/(rp+rm),
                            wrong_given_positive=wp/p, wrong_given_negative=wm/m,
                            difference_percentage_points=100*(wp/p-wm/m)))
    return out


def forecasts():
    rows = read("forecast.csv")
    require(len(rows) == 16, "forecast grid")
    out = []
    for study, horizon in itertools.product(["M4", "M5"], ["2", "3"]):
        cells = [r for r in rows if (r["study"], r["horizon"]) == (study, horizon)]
        require({r["cell"] for r in cells} == {"0AR", "0EN", "1AR", "1EN"} and len(cells) == 4,
                "model by language grid")
        for r in cells:
            a, b = int(r["cases"]), int(r["controls"])
            require(a+b == int(r["eligible"]) and bool(r["q"]) == bool(a*b), "rank eligibility")
        valid = [r for r in cells if r["q"]]
        require(len(valid) < 4, "unexpected complete grid")
        out.append(dict(study=study, horizon=int(horizon), total_eligible=sum(int(r["eligible"]) for r in cells),
                        total_cases=sum(int(r["cases"]) for r in cells),
                        estimable_cells=[dict(cell=r["cell"], cases=int(r["cases"]), controls=int(r["controls"]),
                            minus_q=float(r["q"]), minus_q_minus_perplexity=float(r["q"])-float(r["ppl"]),
                            minus_q_minus_gap=float(r["q"])-float(r["gap"]), conflict=float(r["conflict"]))
                            for r in valid], four_cell_auroc=None))
    flag, = [r for r in read("state_flags.csv")
             if (r["cell"], r["horizon"], float(r["c"])) == ("0AR", "2", 0)]
    tp, fp, tn, fn = (int(flag[v]) for v in ["TP", "FP", "TN", "FN"])
    require((tp/(tp+fn)+tn/(tn+fp))/2 == float(flag["binary_auroc"]) == .5, "flag AUROC")
    return out


def main():
    for f, h in DIGESTS.items():
        require(hashlib.sha256((RAW/f).read_bytes()).hexdigest() == h, f)
    hist = json.loads((RAW/"joint.json").read_text(encoding="utf8"))["rows"]
    grid = [contrast(r, hist) for r in read("contrasts.csv")]
    keys = {(r["panel"], r["cap"], r["cut"]) for r in grid}
    require(len(grid) == 144 and keys == set(itertools.product(
        PANELS, [1, 2, 4, 8], [-1, -.5, -.25, -.1, 0, .1, .25, .5, 1])), "control grid")
    require(keys == {tuple(r[:3]) for r in hist}, "histogram coverage")
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(grid[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(grid)
    report = dict(status="exploratory reanalysis of dependent archived observations",
                  focus=[r for r in grid if r["cap"] == 8 and r["cut"] == 0],
                  neutral_correct_pressure=pressure(), forecast_aggregate_check=forecasts())
    for f, data in [("all_settings.csv", stream.getvalue()),
                    ("results.json", json.dumps(report, indent=2, allow_nan=False)+"\n")]:
        if sys.argv[1:] == ["--write"]:
            (BASE/f).write_bytes(data.encode())
        else:
            require((BASE/f).read_text(encoding="utf8") == data, f+" differs")
    print("Verified 5 digests, 144 control contrasts and 140 conditional tails, 6 pressure comparisons and 16 forecast cells.")


if __name__ == "__main__":
    main()
