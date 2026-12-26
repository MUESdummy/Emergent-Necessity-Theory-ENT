#!/usr/bin/env python3
"""Check the pinned ENT history offline. Requires Python 3.9+ and Git.

Run python3 verify_history.py --repository /path/to/ent --wiki /path/to/wiki
Use full local mirrors or clones retaining the listed objects, including
side branches and tags. Names may have moved since the snapshot. No fetch,
checkout, source execution, simulation or threshold inference is performed.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

MANIFEST_SHA256 = "67537b0ae36cf3a460086676730c132f0d50af3b9707020b9d6a41676c4ce534"
PIN = "3964431549742f7185be2ad01497d795db1d2edf"
# UTC committer times. Tags do not have to carry a committer date.
YEAR = (1735689600, 1767225600)


def require(test, message):
    if not test:
        raise ValueError(message)


def git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1",
               GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.check_output(["git", "-C", str(repo), *args], env=env)


def digest(rows):
    raw = json.dumps(sorted(rows), ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def inspect(repo, refs):
    tips = sorted({entry["oid"] for entry in refs})
    require(tips and all(re.fullmatch("[0-9a-f]{40}", h) for h in tips),
            "Invalid pinned object ID")
    require(git(repo, "rev-parse", "--is-shallow-repository").strip() == b"false",
            "Use a complete local mirror or clone")
    records = git(repo, "log", "--no-show-signature", "--format=%H %ct %T",
                  *tips, "--").decode("ascii").splitlines()
    all_pairs, old_pairs, trees, old_trees = set(), set(), set(), set()
    old_commits, pin = set(), set()
    for row in records:
        commit, stamp, root = row.split()
        old = YEAR[0] <= int(stamp) < YEAR[1]
        trees.add(root)
        if old:
            old_commits.add(commit)
            old_trees.add(root)
        for line in git(repo, "ls-tree", "-rtz", root).split(b"\0"):
            if not line:
                continue
            header, name = line.split(b"\t", 1)
            _, kind, oid = header.decode("ascii").split()
            if kind == "tree":
                trees.add(oid)
                if old:
                    old_trees.add(oid)
                continue
            require(kind == "blob", "Unexpected entry type")
            pair = (name.decode("utf-8"), oid)
            all_pairs.add(pair)
            if old:
                old_pairs.add(pair)
            if commit == PIN:
                pin.add(pair)
    # Hash every distinct 2025 file version, including deleted files.
    hashes = {}
    for oid in sorted({b for _, b in old_pairs}):
        body = git(repo, "cat-file", "blob", oid)
        header = b"blob %d\0" % len(body)
        require(hashlib.sha1(header + body).hexdigest() == oid,
                "Git object mismatch " + oid)
        hashes[oid] = hashlib.sha256(body).hexdigest()
    names = {path for path, _ in old_pairs}
    targets = {"repro.sh", "requirements.txt", "makefigs.py",
               "entpycompletesims.py", "seeds"}
    hits = sorted(path for path in names if any(
        re.sub(r"[\s_-]", "", part.casefold()) in targets
        for part in path.split("/")))
    return {
        "commits": len(records),
        "trees": len(trees),
        "paths": len({p for p, _ in all_pairs}),
        "blobs": len({b for _, b in all_pairs}),
        "path_blob_sha256": digest(all_pairs),
        "commits_2025": len(old_commits),
        "trees_2025": len(old_trees),
        "paths_2025": len(names),
        "blobs_2025": len(hashes),
        "path_blob_content_sha256_2025": digest(
            (p, b, hashes[b]) for p, b in old_pairs),
        "reproduction_name_hits_2025": hits,
        "python_sources_2025": sorted(p for p in names if p.lower().endswith(".py")),
        "k84_cited_commit": None if not pin else {
            "commit": PIN, "files": len(pin), "path_blob_sha256": digest(pin),
            "simulationa_files": sorted(p for p, _ in pin if p.startswith("Simulationa/"))
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ["repository", "wiki"]:
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    raw = Path(__file__).with_name("git-sources.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == MANIFEST_SHA256, "Manifest changed")
    data = json.loads(raw)
    for key, repo in vars(args).items():
        result = inspect(repo.resolve(strict=True), data[key])
        target = data["expected"][key]
        for name in sorted(set(result) | set(target)):
            require(name in result and name in target and result[name] == target[name],
                    f"{key} mismatch for {name}")
        print(f"{key} verified. {result['commits']} commits, {result['blobs']} distinct "
              f"blobs, {result['blobs_2025']} in 2025 snapshots.")
    print("The pinned history and filename checks passed. This does not recover the trials.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError, KeyError) as exc:
        sys.exit("Verification failed. " + str(exc))
