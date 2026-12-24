"""Seal and recheck a single research run. External integrations are opt-in and local."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def need(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def bad_number(token):
    raise ValueError(f"invalid JSON number {token}")


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(256 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def fields(obj, names, other=()):
    names = names.split()
    need(isinstance(obj, dict) and set(obj) == set(names).union(other),
         f"expected fields {names} and {other}")
    for name in names:
        need(isinstance(obj[name], str) and obj[name].strip(), f"text required for {name}")


def validate(run, inventory):
    fields(run, "project id created_utc commit protocol model tokenizer software seed "
           "evidence labels languages equation sign units threshold precision",
           ("claims",))
    need(run["project"] in ("ENT", "SERI", "Necessity"), "unknown project")
    need(run["evidence"] in ("synthetic", "empirical", "formal", "reproduction"), "split evidence types")
    need(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", run["commit"]), "full Git object ID required")
    from datetime import datetime
    datetime.strptime(run["created_utc"], "%Y-%m-%dT%H:%M:%SZ")
    claims = run["claims"]
    need(isinstance(claims, list) and claims, "expected one or more claims")
    reviewed = True
    for claim in claims:
        fields(claim, "statement result outcome", ("checks",))
        need(claim["outcome"] in ("favorable", "unfavorable", "inconclusive", "error"),
             "unknown outcome")
        checks = claim["checks"]
        need(isinstance(checks, list), "checks must be a list")
        methods, hashes = set(), set()
        for check in checks:
            fields(check, "method reviewer status file")
            need(check["status"] in ("pass", "fail", "pending"), "unknown check status")
            path = check["file"]
            need(path.startswith("checks/") and path in inventory, "missing check evidence")
            method = check["method"].strip().casefold()
            fingerprint = inventory[path]["sha256"]
            need(method not in methods and fingerprint not in hashes and inventory[path]["bytes"],
                 "repeated method, empty file or duplicate check evidence")
            methods.add(method)
            hashes.add(fingerprint)
            reviewed &= check["status"] == "pass"
        reviewed &= len(checks) >= 6 and claim["outcome"] != "error"
    return "six_checks_recorded" if reviewed else "review_required"


def inventory(root):
    need(root.is_dir() and not root.is_symlink(), "expected a real directory")
    result = {}
    for folder, dirs, files in os.walk(root, onerror=raise_io):
        for name in dirs + files:
            path = Path(folder) / name
            key = path.relative_to(root).as_posix()
            need(not path.is_symlink() and not name.startswith(".") and "\\" not in name,
                 f"unsafe or hidden path {key}")
            if name in dirs:
                need(key.split("/")[0] in ("inputs", "outputs", "checks"), f"unexpected {key}")
                continue
            need(path.is_file() and (key == "run.json" or "/" in key), f"unexpected file {key}")
            result[key] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    for area in ("inputs/", "outputs/"):
        need(any(name.startswith(area) for name in result), f"missing {area} file")
    need("run.json" in result, "missing run.json")
    return result


def raise_io(error):
    raise error


def describe(data):
    files = inventory(data)
    run = json.loads((data / "run.json").read_text(encoding="utf-8"),
                     object_pairs_hook=unique, parse_constant=bad_number)
    state = validate(run, files)
    record = {"format": 1, "project": run["project"], "state": state, "files": files}
    return json.dumps(record, sort_keys=True, ensure_ascii=False, indent=2).encode() + b"\n", run, state


def fresh(path, source):
    need(not path.resolve().is_relative_to(source.resolve()), "destination within source")
    path.mkdir(mode=0o700)


def seal(source, target):
    before, _, _ = describe(source)
    fresh(target, source)
    shutil.copytree(source, target / "payload", symlinks=True)
    after, _, _ = describe(target / "payload")
    need(before == after == describe(source)[0], "source or copy changed")
    with (target / "receipt.json").open("xb") as stream:
        stream.write(before)
    expected = hashlib.sha256(before).hexdigest()
    verify(target, expected)
    return expected


def verify(target, expected):
    need(not target.is_symlink() and {p.name for p in target.iterdir()} == {"payload", "receipt.json"},
         "unexpected snapshot layout")
    record = target / "receipt.json"
    need(not record.is_symlink() and record.is_file() and digest(record) == expected,
         "receipt does not match separately retained digest")
    data, run, state = describe(target / "payload")
    need(data == record.read_bytes(), "payload differs from receipt")
    return run, state


def dvc_export(target, expected, output):
    """Use only a fresh offline DVC cache. Read back every file from that cache."""
    verify(target, expected)
    tool = shutil.which("dvc")
    need(tool, "dvc is not installed")
    fresh(output, target)
    env = {"PATH": os.environ["PATH"], "HOME": str(output.resolve()), "DVC_NO_ANALYTICS": "true"}
    def dvc(*args):
        subprocess.run([tool, *args], cwd=output, env=env, check=True)
    dvc("init", "--no-scm")
    shutil.copytree(target, output / "data", symlinks=True)
    verify(output / "data", expected)
    dvc("add", "data")
    need((output / "data.dvc").is_file(), "missing DVC pointer")
    (output / "data").rename(output / "first_copy")
    dvc("checkout", "data.dvc")
    verify(output / "data", expected)
    shutil.rmtree(output / "first_copy")


def mlflow_export(target, expected, output):
    """Index selected metadata in a new local SQLite store. Never upload raw evidence."""
    run, state = verify(target, expected)
    fresh(output, target)
    output = output.resolve()
    need(not any(c in str(output) for c in ("?", "#", "%")), "unsafe database URL path")
    uri = "sqlite:///" + str(output / "runs.sqlite")
    os.environ.update(MLFLOW_DISABLE_TELEMETRY="true", MLFLOW_TRACKING_URI=uri,
                      MLFLOW_REGISTRY_URI=uri)
    from mlflow.client import MlflowClient
    client = MlflowClient(tracking_uri=uri, registry_uri=uri)
    experiment = client.create_experiment(run["project"], artifact_location=output.as_uri())
    tags = {"sha256": expected, "checks": state, "evidence": run["evidence"],
            "source_commit": run["commit"], "run_id": run["id"]}
    ident = client.create_run(experiment, tags=tags).info.run_id
    params = {k: run[k] for k in ("model", "tokenizer", "protocol", "seed", "threshold", "units")}
    for i, claim in enumerate(run["claims"]):
        params[f"outcome_{i}"] = claim["outcome"]
        params[f"result_{i}"] = claim["result"]
    for key, value in params.items():
        client.log_param(ident, key, value)
    saved = client.get_run(ident).data
    need(tags.items() <= saved.tags.items() and params.items() <= saved.params.items(),
         "MLflow metadata mismatch")
    client.set_terminated(ident)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True, dest="command")
    make = sub.add_parser("seal")
    make.add_argument("source", type=Path)
    make.add_argument("snapshot", type=Path)
    for command in ("verify", "dvc", "mlflow"):
        p = sub.add_parser(command)
        p.add_argument("snapshot", type=Path)
        p.add_argument("sha256")
        if command != "verify":
            p.add_argument("output", type=Path)
    a = parser.parse_args()
    if a.command == "seal":
        print(seal(a.source, a.snapshot))
    elif a.command == "verify":
        run, state = verify(a.snapshot, a.sha256)
        print(json.dumps({"project": run["project"], "id": run["id"], "state": state,
                          "outcomes": [claim["outcome"] for claim in run["claims"]]}))
    else:
        {"dvc": dvc_export, "mlflow": mlflow_export}[a.command](a.snapshot, a.sha256, a.output)
        print("local export verified")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ImportError, subprocess.CalledProcessError) as exc:
        sys.exit(f"stopped: {exc}")
