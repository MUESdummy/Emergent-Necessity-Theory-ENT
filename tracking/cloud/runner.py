"""Offline by default. Only explicit operations use an existing private AWS destination."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

COMMAND = ["python3", "-I", "/app/runner.py", "worker", "/app/config.json",
           "Ref::digest", "--version", "Ref::version", "--checksum", "Ref::checksum"]
BLOCKS = ["BlockPublicAcls", "IgnorePublicAcls", "BlockPublicPolicy", "RestrictPublicBuckets"]
HEX = r"[a-f0-9]{64}"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(items):
    require(len(items) == len(dict(items)), "duplicate key")
    return dict(items)


def validate(c, worker=False):
    base = {"owner", "bucket", "region", "project"}
    require(set(c) == (base if worker else base | {"queue", "definition", "image"}),
            "unexpected configuration")
    owner, region = c["owner"], c["region"]
    require(re.fullmatch(r"[0-9]{12}", owner) and re.fullmatch("[a-z]{2}-[a-z]+-[1-9]", region),
            "expected a commercial AWS account and region")
    require(re.fullmatch("[a-z0-9][a-z0-9-]{1,61}[a-z0-9]", c["bucket"]), "invalid bucket")
    require(c["project"] in ("ENT", "SERI", "Necessity"), "unknown project")
    if worker:
        return
    prefix = f"arn:aws:batch:{region}:{owner}:"
    require(re.fullmatch(prefix + r"job-queue/[a-zA-Z0-9_-]+", c["queue"]), "queue ARN")
    require(re.fullmatch(prefix + r"job-definition/[a-zA-Z0-9_-]+:[1-9][0-9]*", c["definition"]),
            "specific Batch revision required")
    image = re.escape(f"{owner}.dkr.ecr.{region}.amazonaws.com/")
    require(re.fullmatch(image + r"[a-z0-9][a-z0-9._/-]*@sha256:" + HEX, c["image"]),
            "private digest-pinned ECR image required")


def summarize(raw, expected, project):
    """Commit to the verified local receipt without exposing paths or raw source material."""
    require(hashlib.sha256(raw).hexdigest() == expected, "wrong local receipt digest")
    obj = json.loads(raw, object_pairs_hook=unique)
    require(set(obj) == {"format", "project", "state", "files"} and obj["format"] == 1
            and obj["project"] == project and obj["state"] in ("review_required", "six_checks_recorded")
            and isinstance(obj["files"], dict) and obj["files"], "unknown receipt")
    rows = []
    for f in obj["files"].values():
        require(set(f) == {"bytes", "sha256"} and type(f["bytes"]) is int and f["bytes"] >= 0
                and re.fullmatch(HEX, f["sha256"]), "invalid item")
        rows.append([f["bytes"], f["sha256"]])
    obj.update(files=sorted(rows), receipt_sha256=expected)
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def address(c, digest):
    require(re.fullmatch(HEX, digest), "invalid receipt digest")
    return dict(Bucket=c["bucket"], ExpectedBucketOwner=c["owner"],
                Key=f'receipts/{c["project"]}/{digest}.json')


def private_bucket(client, dest):
    opts = {key: dest[key] for key in ("Bucket", "ExpectedBucketOwner")}
    blocks = client.get_public_access_block(**opts)["PublicAccessBlockConfiguration"]
    require(all(blocks.get(k) is True for k in BLOCKS), "public access protections missing")
    require(client.get_bucket_policy_status(**opts)["PolicyStatus"]["IsPublic"] is False,
            "public policy")
    require(client.get_bucket_versioning(**opts)["Status"] == "Enabled", "versioning missing")
    lock = client.get_object_lock_configuration(**opts)["ObjectLockConfiguration"]
    require(lock["ObjectLockEnabled"] == "Enabled" and
            lock["Rule"]["DefaultRetention"]["Mode"] == "GOVERNANCE", "governance default required")


def check(client, dest, version, checksum):
    require(version and version != "null" and re.fullmatch(HEX, checksum), "version and checksum required")
    res = client.get_object(**dest, VersionId=version, ChecksumMode="ENABLED")
    stream = res["Body"]
    try:
        require(res["VersionId"] == version and res["ObjectLockMode"] == "GOVERNANCE"
                and res["ObjectLockRetainUntilDate"] > datetime.now(timezone.utc), "retention mismatch")
        actual = hashlib.file_digest(stream, "sha256")
        require(actual.hexdigest() == checksum and
                res["ChecksumSHA256"] == base64.b64encode(actual.digest()).decode(), "remote mismatch")
    finally:
        stream.close()


def store(client, dest, body):
    private_bucket(client, dest)
    sha = hashlib.sha256(body)
    response = client.put_object(**dest, Body=body, ContentType="application/json", IfNoneMatch="*",
                                 ChecksumAlgorithm="SHA256",
                                 ChecksumSHA256=base64.b64encode(sha.digest()).decode())
    version = response["VersionId"]
    print(json.dumps({"version": version, "checksum": sha.hexdigest()}), flush=True)
    check(client, dest, version, sha.hexdigest())


def submit(client, c, digest, version, checksum):
    queues = client.describe_job_queues(jobQueues=[c["queue"]])["jobQueues"]
    defs = client.describe_job_definitions(jobDefinitions=[c["definition"]])["jobDefinitions"]
    require(len(queues) == len(defs) == 1, "missing or ambiguous destination")
    q, job = queues[0], defs[0]
    require(q["jobQueueArn"] == c["queue"] and q["state"] == "ENABLED" and q["status"] == "VALID"
            and q.get("tags", {}).get("ReceiptOnly") == "true", "dedicated queue required")
    require(job["jobDefinitionArn"] == c["definition"] and job["status"] == "ACTIVE"
            and job["type"] == "container" and job["platformCapabilities"] == ["FARGATE"],
            "unexpected job revision or platform")
    spec = job["containerProperties"]
    require(spec["image"] == c["image"] and spec["command"] == COMMAND
            and spec["networkConfiguration"]["assignPublicIp"] == "DISABLED"
            and spec.get("readonlyRootFilesystem") is True
            and not any(spec.get(k) for k in ("environment", "secrets", "mountPoints", "privileged")),
            "unsafe task or unexpected command")
    result = client.submit_job(jobName="verify-" + digest[:20], jobQueue=c["queue"],
                               jobDefinition=c["definition"], retryStrategy={"attempts": 1},
                               timeout={"attemptDurationSeconds": 300},
                               parameters=dict(digest=digest, checksum=checksum, version=version))
    return result["jobId"]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["plan", "store", "check", "submit", "worker"])
    p.add_argument("config", type=Path)
    p.add_argument("digest")
    p.add_argument("--receipt", type=Path)
    p.add_argument("--version")
    p.add_argument("--checksum")
    p.add_argument("--approve", choices=["store", "submit"])
    a = p.parse_args()
    c = json.loads(a.config.read_bytes(), object_pairs_hook=unique)
    validate(c, worker=a.action == "worker")
    dest = address(c, a.digest)
    checksum = a.checksum
    if a.action != "worker":
        require(a.receipt, "local receipt required")
        body = summarize(a.receipt.read_bytes(), a.digest, c["project"])
        checksum = hashlib.sha256(body).hexdigest()
    if a.action == "plan":
        print(json.dumps({"destination": dest, "bytes": len(body), "checksum": checksum,
                          "job": c, "command": COMMAND}, indent=2))
        return
    if a.action in ("store", "submit"):
        require(a.approve == a.action, "explicit --approve action required")
    require(c["owner"] != "000000000000" and c["bucket"] != "replace-example-receipts",
            "placeholder destination")
    import boto3
    from botocore.config import Config
    opts = Config(region_name=c["region"], ignore_configured_endpoint_urls=True,
                  retries={"total_max_attempts": 1})
    s3 = boto3.client("s3", config=opts)
    if a.action == "store":
        store(s3, dest, body)
    else:
        check(s3, dest, a.version, checksum)
        if a.action == "submit":
            print(json.dumps({"job_id": submit(boto3.client("batch", config=opts),
                                               c, a.digest, a.version, checksum)}))
    print("receipt version verified")


if __name__ == "__main__":
    main()
