# Offline adapter review · 24 December 2026

DVC, MLflow and PostgreSQL passed local transfer tests on synthetic data in both repositories. The AWS tests used SDK stubs with dummy credentials. Live AWS access, retention, remote DVC storage, hosted MLflow, database failover and recurring operations remain unverified by this review. No research finding, equation, threshold or stored observation changed.

[Results and source hashes](results.json) · [ENT source](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/a26b26ed41619ae184454f7fdb4daccd043944c9/tracking) · [SERI source](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/469395358a03dc65543a5f0d34a77342b8b56096/tracking)

## Checkpoints

| Review | Result |
| --- | --- |
| 1. Source and dependencies | Compared the test files and their inputs against the Git objects at the two cited revisions. Nine of eleven paths were identical. The ledger and its tests differed. All 120 pinned Python packages matched and the dependency check passed. |
| 2. Isolation | The [launcher](offline.py) set a temporary home, cleared inherited service settings and denied non-Unix socket creation for each test process and its children. IPv4 and IPv6 socket probes both failed as required. This precaution assumes a trusted host and trusted local tools. |
| 3. Receipts | Nine ENT and eight SERI ledger tests passed. ENT includes an additional block-boundary test. Both rejected altered evidence and preserved failed or incomplete checks. |
| 4. DVC and MLflow | Each checkout processed synthetic ENT, SERI and Necessity examples. DVC restored every payload from a fresh local cache. An independent SQLite query checked MLflow integrity, project, completion, receipt digest, review state and the exact unfavorable result. These are three fixture labels per checkout. |
| 5. PostgreSQL | Each checkout used two disposable PostgreSQL 17.12 clusters in single-user mode. Invalid rows, duplicate keys, forbidden operations and attempted edits were rejected. The ordered CSV round trip was byte-identical. |
| 6. AWS | Four SDK stub tests passed per checkout. They exercised redaction, simulated S3 retention and checksum readback, unsafe configuration refusal and the Batch job contract. No live bucket, queue, credential or production record was used. |
| 7. Cross-check | The [comparison](compare_receipts.py) supplied both ledger implementations with the same bytes at six input lengths across three project labels. All 18 receipt comparisons agreed, including the SHA-256, unfavorable outcome and review state. Two replays returned the same result digest. |

Repeated runs test reproducibility. The checks share software and synthetic inputs, so they supply no independent evidence of scientific validity.

## Reproduction

Use separate clean checkouts of the two source revisions linked above. Run from the directory containing this review and set `ENT` and `SERI` to their absolute paths. Prepare Linux x86-64 with libseccomp, an unprivileged user, Python 3.12.16 and matching PostgreSQL 17.12 executables on PATH. The verification used the Debian package identified in the JSON file. Its SHA-256 matched the package index checked against Debian's signed release metadata.

Install dependencies in an isolated environment first. The commands below assume the environment is active, with its `python` and `dvc` first on PATH.

```sh
set -eu
python -m pip install -r "$ENT/tracking/runs/optional-requirements.txt" boto3==1.45.8 botocore==1.45.8
python -m pip check
here="$PWD"
for repo in "$ENT" "$SERI"
do
  (cd "$repo/tracking/cloud" && python -B "$here/offline.py" python -B -m unittest -v check_cloud)
  (cd "$repo/tracking/postgres" && python -B "$here/offline.py" python -B test_postgres.py)
  (cd "$repo/tracking/runs" && python -B "$here/offline.py" python -B -m unittest -v test_ledger)
  (cd "$repo/tracking/runs" && python -B "$here/offline.py" python -B check_adapters.py)
done
python -B offline.py python -B compare_receipts.py "$ENT" "$SERI"
```

Compare the final JSON with the count and digest in `results.json` under `cross_check`. The comparison fixes a synthetic timestamp to make the digest reproducible. Other test runs create fresh temporary artifacts and may have different timestamps.
