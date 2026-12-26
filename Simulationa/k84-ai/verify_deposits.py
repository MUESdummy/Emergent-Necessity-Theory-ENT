"""Verify archived Zenodo inventories and PDFs by content using Python 3.9+.
Use an offline directory or --fetch with a local cache. No publication or execution.
"""
import argparse
import gzip
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if "data-record" in dict(attrs):
            self.rows.append(json.loads(dict(attrs)["data-record"]))


def checked(folder, digest, url, suffix, fetch):
    require(re.fullmatch("[0-9a-f]{64}", digest), "Invalid digest")
    dest = folder / (digest + suffix)
    if dest.is_file():
        raw = dest.read_bytes()
    else:
        if not fetch:
            raise FileNotFoundError(f"Missing local evidence {dest.name} from {url}")
        require(re.fullmatch(r"https://(?:web\.archive\.org/web/[0-9]{14}id_/https://)?"
                             r"zenodo\.org/records/[0-9]+(?:/files/[^#]+)?", url), "Unexpected origin")
        with urlopen(url, timeout=60) as response:
            raw = response.read()
        if raw.startswith(b"\x1f\x8b"):
            raw = gzip.decompress(raw)
    require(hashlib.sha256(raw).hexdigest() == digest, "Digest mismatch " + url)
    if not dest.exists():
        with dest.open("xb") as out:
            out.write(raw)
    return raw


def replay(folder, fetch=False):
    if fetch:
        folder.mkdir(parents=True, exist_ok=True)
    catalog = json.loads((HERE / "deposits.json").read_bytes())
    seen, captures, files = set(), 0, 0
    for rec in catalog:
        key = rec["id"]
        for shot in rec["snapshots"]:
            captures += 1
            raw = checked(folder, shot["html_sha256"], shot["url"], ".html", fetch)
            parser = Reader()
            parser.feed(raw.decode("utf-8"))
            parser.close()
            require(parser.rows and all(r == parser.rows[0] for r in parser.rows), "Record disagreement")
            row = parser.rows[0]
            require((str(row["id"]), row["metadata"]["publication_date"], row["created"], row["revision_id"])
                    == (key, rec["issued"], rec["created"], rec["revision"]), "Record mismatch " + key)
            inv = row["files"]
            require(inv["count"] == rec["count"] == len(inv["entries"]) == len(rec["entries"])
                    and inv["total_bytes"] == rec["total_bytes"] == sum(e["size"] for e in rec["entries"]),
                    "Totals " + key)
            for e in rec["entries"]:
                original = inv["entries"][e["key"]]
                require(all(e[k] == original[k] for k in ["key", "size", "checksum", "id"]), "Entry " + key)
        for e in rec["entries"]:
            files += 1
            raw = checked(folder, e["pdf_sha256"], e["capture_url"], ".pdf", fetch)
            # Match the provider's checksum for identification. SHA-256 was checked above.
            require(raw.startswith(b"%PDF") and len(raw) == e["size"] and
                    "md5:" + hashlib.md5(raw, usedforsecurity=False).hexdigest() == e["checksum"],
                    "PDF identity " + key)
            seen.add(e["pdf_sha256"])
    require((len(catalog), captures, files, len(seen)) == (6, 8, 9, 8), "Unexpected inventory")
    print("Verified six records, eight captured inventories, nine PDF entries and eight distinct PDF contents.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path, help="Local evidence directory, named by SHA-256 and extension")
    ap.add_argument("--fetch", action="store_true", help="Retrieve missing items from recorded URLs")
    args = ap.parse_args()
    replay(args.folder, args.fetch)
