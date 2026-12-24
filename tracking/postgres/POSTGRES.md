# Optional release receipt ledger

Use a dedicated research database. This adapter has no application credentials, payment functions, live migration or scheduled tasks. It records a verifier's claim that a release passed. It cannot independently verify the claim or authenticate the operator. Retain the exact receipt and evidence separately.

## Rehearse first

Run `python3 -B test_postgres.py` as an unprivileged Unix user with matching PostgreSQL 16 or newer `initdb` and `postgres` in PATH. It uses two disposable clusters in single-user mode, without sockets. Synthetic records test both roles, forbidden mutations, duplicates, invalid input and ordered CSV recovery. No operational data enters this test.

## Install and record

An operator should provision two distinct existing group roles named `release_receipt_writer` and `release_receipt_reader` without login or elevated privileges. Give the trusted verifier only the writer role and reviewers only the reader role. Keep both separate from the owner. Use a fresh research database with restrictive default privileges. Apply `schema.sql` once as that database's schema owner.

Use `append.sql` to prepare the insert on each writer connection. Only a trusted verifier should execute `record_receipt` after completing the project's mandatory checks. Supply these eight typed values in order via parameter binding. A client driver can use the INSERT body directly with the same placeholders.

| Parameter | What the ledger records |
| --- | --- |
| 1. project | ENT, SERI or Necessity |
| 2. source_sha | Full lowercase Git commit ID for the verified source |
| 3. site_sha | Full lowercase Sites commit ID, or SQL NULL when inapplicable |
| 4. receipt_sha256 | Lowercase SHA-256 of the exact archived receipt bytes |
| 5. verified_at | Verification time with explicit UTC offset |
| 6. passed | Number of required checks passed |
| 7. required | Positive mandatory count set by the project's policy before verification |
| 8. verdict | PASS only |

The server supplies `logged_at`. The pair of project and receipt digest must be unique. A duplicate raises an error. Compare the original metadata before treating a retry as equivalent. Preserve failures in the evidence archive. Corrections require a new receipt, with the predecessor recorded in that receipt. Keep personal data and secrets out of both the ledger and public evidence.

Readers can compare releases with this query.

```sql
SELECT project, source_sha, site_sha, receipt_sha256, verified_at, logged_at, passed, required
FROM release_log.receipt ORDER BY logged_at, project, receipt_sha256;
```

## Trust and recovery limits

The writer can insert only named fields. Statement triggers reject ordinary updates, deletes and truncation. Owners and administrators can change the protections. Store independent protected copies and compare their digests during recovery. The ledger cannot discover omitted checks, false claims or absent evidence.

The local test verifies a logical row transfer. It provides no production failover, backup or point-in-time recovery. Before enabling operational use, configure and drill independent backups, WAL archiving and durable synchronous replication where required. Measure write delays and behavior when a standby is unavailable. Keep database roles and recovery credentials separate from the repository.
