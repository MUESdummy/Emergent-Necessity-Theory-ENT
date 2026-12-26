"""Offline checks for published reference destinations and dated repair annotations."""
from html import unescape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
OLD = "https://www.cam.ac.uk/research/news/human-brain-is-on-the-edge-of-chaos"
CURRENT = "https://www.cam.ac.uk/research/news/the-human-brain-is-on-the-edge-of-chaos"
REPAIR = "https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/a26b26ed41619ae184454f7fdb4daccd043944c9/"
LINKS = [REPAIR + "Simulationa/Quantum_validation.py", REPAIR + "docs/python-repair-2026-12-24/branch-review.md"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check(root):
    def read(name):
        return (root / name).read_text(encoding="utf-8")

    claims = json.loads(read("ent-claims.json"))
    record = next(x for x in claims["findings"] if x["finding_id"] == "WEB-012")
    update = claims["reference_updates"]["WEB-012"]
    archive = update["archived_reference"]
    require(archive["origin"] + archive["superseded_path"] == OLD, "Original source pointer missing")
    require(record["external_primary_sources"][0] == CURRENT and OLD not in read("ent-claims.json"),
            "The live register must direct readers to the working Cambridge article")
    require([row["source"] for row in update["annotations"]] == [
        "https://nmr.mgh.harvard.edu/publications/journal_articles/1887",
        "https://www.mdpi.com/2306-5729/10/6/81",
        "https://arxiv.org/pdf/2402.15733v2",
        "https://arxiv.org/abs/2402.15733v3",
    ], "Check the four dated source annotations and the two distinct paper versions")
    for name in ("simulations", "archive-guide", "corrections", "paper-status"):
        page = read(name + ".html")
        expected = "https://emergent-necessity.org/" + name + ".html"
        require(f'<link rel="canonical" href="{expected}">' in page and
                page.count(f'<meta property="og:url" content="{expected}">') == 1,
                name + " Open Graph and canonical addresses")
    md = read("docs/ENT_Paper_Status_2026-12-13.md")
    require(OLD not in md and f"]({CURRENT})" in md, "Cambridge Markdown target")
    for suffix in ("", "-ar"):
        status = read(f"paper-status{suffix}.html")
        record = status.split('id="WEB-012"', 1)[1].split("</article>", 1)[0]
        require(OLD not in status and record.count(f'href="{CURRENT}"') == 1, "Cambridge link " + suffix)
        visible = unescape(re.sub("<[^>]*>", "", record))
        for row in update["annotations"]:
            require(f'href="{row["source"]}"' in record and row["source"] in md, "Source notes link")
            require(row["note_ar" if suffix else "note"] in visible, "Source note text " + suffix)
        for value in ("74.8%", "4.9", "97.25%"):
            require(value in visible, "Missing EEG qualification " + value)
        phrases = ("time zero", "no observed exceedance", "integrity pause remains in force")
        if suffix:
            phrases = ("الزمن صفر", "عدم رصد أيّ تجاوز", "معلّقًا")
        for page, key in [("simulations", "quantum"), ("corrections", "ENT-Q-005")]:
            name = f"{page}{suffix}.html"
            body = read(name)
            require(body.count('id="quantum-software"') == 1, name)
            block = re.split("</article>|</section>", body.split(f'id="{key}"', 1)[1], 1)[0]
            note = block.split('id="quantum-software"', 1)[1].split("</p>", 1)[0]
            require(re.findall(r'href="([^"]+)"', note) == LINKS, name + " repair links")
            require(all(s in note for s in phrases), name + " scope")
            if key == "quantum":
                text = unescape(re.sub("<[^>]*>", "", block))
                require(("السطر 58" if suffix else "Line 58 fails to parse") in text, name + " archived error")
                require("κ > 1.15" in text and "461" in text, name + " archived cutoff")
                require('href="#quantum"' in body and
                        ("صُحّح الخطأ في نسخة لاحقة" if suffix else "A later revision fixed it") in body,
                        name + " overview")


if __name__ == "__main__":
    check(ROOT)
    print("Bilingual Cambridge references and archived versus repaired quantum source notes passed.")
