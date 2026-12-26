"""Verify documentary evidence only. Python 3.9+ and Git, full repository history.
Never execute archived code or synthesize observations. See README.md.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PIN = "3964431549742f7185be2ad01497d795db1d2edf"
PDF = "ENT— Complete Manuscript. K84.  .pdf"
DOC = "Manuscript ENT _final (5)84. .docx"
SOURCES = [
    ("5131e9af24b12c16518fd9d867cff9ca6ff2743b", "ENT_Py.Code for Complete Simulations.py", "lines 12–21"),
    ("48e093c37628a5f363ac165fd13c54bc254904db", "ENT- Simulation—Py.pdf.pdf", "secs. 2–3"),
    ("f35b6aa88b589f32328ba34512c9558cad0e9e7d", "ENT_Cross Domain Simulations. V2. .pdf", "Table 1, sec. 7"),
    ("65ced4b8b9dc0ac78f8049181bf36c49b901508f", "Why Tau Thresh_Scientific Humility Framwork. .pdf", "secs. 3.1 and 5"),
    ("ddee0963f05279cf6f13ae11e98b20ba23474cad", "README.md", "line 11"),
    ("92440b682514f84464dfeec17b5bed70cbe2f5b6", "ENT_Unity—FINAL. .pdf", "sec. 3.3 and Appendix B"),
    ("7bca6367a9ec21d1d62d618d4f3207066de0bbdc", "AI Ethical Structurism— In Emergent Necessity theory.pdf", "Eq. 2"),
    (PIN, "README.md", "line 11"),
    (PIN, "ENT_Py.Code for Complete Simulations.py", "lines 12–21"),
    (PIN, "Simulationa/iit_correlation.py", "lines 5–35"),
    (PIN, "Simulationa/Neural_validation.py", "connectivity"),
    (PIN, "Simulationa/Quantum_validation.py", "qubit"),
    (PIN, "Simulationa/protein_validation.py", "trajectory"),
    (PIN, "Unifying ENT_ev.py", "three examples"),
    ("78ad155a6babae95eab51e76161b3844a0959c45", DOC, "Table 2"),
    ("f8af3acf9a213ac69a092ccd8cdea9ccd6c32385", PDF, "pp. 7–9 and 17"),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(*args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    return subprocess.check_output(["git", "-C", str(ROOT), *args], env=env)


def read_table(raw):
    with ZipFile(io.BytesIO(raw)) as z:
        require(not any(k.startswith(("word/embeddings/", "word/charts/")) for k in z.namelist()),
                "Inspect embedded data")
        body = ET.fromstring(z.read("word/document.xml")).find("{*}body")

    def words(node):
        return " ".join("".join(n.text or "" for n in node.iter() if n.tag.endswith("}t")).split())

    tables = [i for i, n in enumerate(body) if i and n.tag.endswith("}tbl")
              and words(body[i-1]).startswith("Table 2:")]
    require(len(tables) == 1, "Table 2 count")
    i = tables[0]
    rows = [[words(c) for c in r.findall("{*}tc")] for r in body[i].findall("{*}tr")]
    require(rows[0][:3] == ["Domain", "τcestimate", "κR estimate"], "Column identity")
    ai = [r for r in rows if r[0] == "AI (LLM Drift)"]
    require(len(ai) == 1 and ai[0][1:3] == ["≈ 0.6 (median 0.59 [0.57–0.61], n=20)",
                                         "≈ 1.02 (median 1.01 [1.00–1.03], n=20)"], "AI entries")
    note = words(body[i+1])
    for part in ["seed = 42", "N = 10,000 trials per domain", "Median and IQR",
                 "B = 2000", "bias-corrected and accelerated"]:
        require(part in note, "Table note " + part)
    return dict(row=ai[0][0], threshold_cell=ai[0][1], resilience_cell=ai[0][2],
                seed=42, trials_per_domain=10000, bootstrap_resamples=2000,
                note_describes="Median and IQR, bias-corrected and accelerated bootstrap",
                ai_threshold=dict(n=20, median="0.59", printed_brackets=["0.57", "0.61"]))


def collect():
    sources, blobs = [], {}
    for sha, path, locator in SOURCES:
        ref = sha + ":" + path
        raw = git("cat-file", "blob", ref)
        sources.append(dict(commit=sha, path=path, location=locator, bytes=len(raw),
                            sha256=sha256(raw).hexdigest()))
        if path in blobs and path != "README.md":
            require(blobs[path] == raw, "Divergent code " + path)
        blobs[path] = raw
        if path == "README.md":
            require("LLM Symbolic Drift: τₚ = 0.6, κR = 1.02" in raw.decode().splitlines()[10],
                    "Nominal AI reference")
    require(blobs[DOC] == (ROOT / DOC).read_bytes() and blobs[PDF] == (ROOT / PDF).read_bytes(),
            "Working manuscript differs from October publication")
    expected = sorted(p for c, p, _ in SOURCES if c == PIN and p.endswith(".py"))
    files = git("ls-tree", "-rz", "--name-only", PIN).decode().rstrip("\0").split("\0")
    require(len(files) == 53 and sorted(p for p in files if p.endswith(".py")) == expected, "Cited code")
    require(sum(p.startswith("Simulationa/") for p in files) == 8, "Simulationa inventory")
    iit = blobs["Simulationa/iit_correlation.py"].decode()
    require("np.linspace(0.1, 1.0, 100)" in iit and "np.random.normal(0, 0.05, 100)" in iit,
            "Synthetic IIT pairs")
    vac = blobs["ENT_Py.Code for Complete Simulations.py"].decode().splitlines()
    require("STRING VACUA" in vac[11] and vac[13] == "np.random.seed(42)"
            and all("10000" in v for v in vac[14:16]), "Vacuum example")
    return {"sources": sources, "reported": read_table(blobs[DOC])}


def verify(folder=HERE):
    data = json.loads((folder / "record.json").read_bytes())
    proof = collect()
    for field in proof:
        require(data[field] == proof[field], "Mismatch in " + field)
    require(data["recovery"] == dict(
        status="unresolved", verified_estimate_count=0, verified_trial_link_count=0,
        original_estimates=None, trial_records=None, unit_of_n=None, trial_to_estimate_map=None,
        resampling_unit=None, generation_code=None, used_0_60_to_generate_estimates=None,
        generated_independently_of_0_60=None, new_simulations=0),
        "Evidence status changed. Review in a new version.")
    originals = folder / "originals"
    require(sorted(p.name for p in originals.iterdir()) == ["README.md"],
            "Unreviewed files in originals. Preserve separately and assess before updating.")
    records = json.loads((folder / "deposits.json").read_bytes())
    require(len(records) == 6 and sum(len(r["snapshots"]) for r in records) == 8, "Deposit scope")
    require(sum(len(r["entries"]) for r in records) == 9 and
            len({f["pdf_sha256"] for r in records for f in r["entries"]}) == 8, "PDF counts")
    for rec in records:
        require(len(rec["entries"]) == rec["count"] and
                sum(f["size"] for f in rec["entries"]) == rec["total_bytes"], "File totals")
        require(all(f["key"].lower().endswith(".pdf") for f in rec["entries"]), "New deposit type")
    for key in ("17465609", "17517075"):
        matches = [r for r in records if r["id"] == key]
        require(len(matches) == 1 and matches[0]["count"] == 1, "K84 record " + key)
        rec = matches[0]
        require(rec["entries"][0]["key"] == PDF and rec["total_bytes"] == proof["sources"][-1]["bytes"]
                and rec["entries"][0]["pdf_sha256"] == proof["sources"][-1]["sha256"], "K84 file")
    # Exact implications, no artificial observations.
    require(Fraction("0.61") / Fraction("0.60") == Fraction(61, 60), "Unity ratio")
    med = Fraction(proof["reported"]["ai_threshold"]["median"])
    require(med + Fraction(1, 200) < Fraction("0.60"), "Nearest-hundredth upper bound")
    require([(19 * k // 4 + 1, 19 * k // 4 + 2) for k in (1, 2, 3)]
            == [(5, 6), (10, 11), (15, 16)], "Conditional linear quantile positions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    verify()
    print("Documentary checks passed. Zero original estimates verified. Generation remains unresolved.")
