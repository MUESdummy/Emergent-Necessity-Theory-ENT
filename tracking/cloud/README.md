# Optional private receipt archive and batch verification

This is opt-in code for an existing AWS environment. No infrastructure is created. The offline plan uses Python 3.11+ alone. SDK tests and AWS operations use `boto3==1.45.8` and `botocore==1.45.8`. Run `python3 -B -m unittest discover -s . -p 'check_cloud.py'` from this directory to exercise SDK stubs with dummy credentials.

## Review the plan

Set `RECEIPT` to a local ledger receipt and `DIGEST` to its independently retained SHA-256. Verify the complete local archive with the ledger first. This module checks the receipt digest only. Test with the placeholder configuration.

```sh
python3 runner.py plan example.json "$DIGEST" --receipt "$RECEIPT"
```

The plan lists the destination, workload and expected SHA-256 of the sanitized JSON. The JSON contains a project name, review state, format, receipt digest and sorted pairs of byte counts and file hashes. File names and contents stay local. Hashes can reveal whether a known document is present. Protect this metadata. It cannot restore lost files. Retain the full original snapshot and digest independently.

## Prepare an existing destination

Use a private configuration outside Git with the fields in `example.json` and a distinct project name (`ENT`, `SERI` or `Necessity`). Use an approved short-lived role. Keep credentials out of configuration files. Review expected costs, account, policies and retention duration before writes.

- S3 requires all public access blocks, an explicit nonpublic bucket policy, versioning and existing default [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) governance retention. Use a private, encrypted bucket with restricted principal access. Deny deletion and retention bypass to runtime roles. Governance can be bypassed by separately privileged operators. Each write uses the receipt digest in its key and refuses to overwrite a current object. The program never changes bucket settings.
- Use a dedicated private Fargate queue tagged `ReceiptOnly=true` with private subnets, restricted egress and AWS service endpoints. Restrict submission to the intended role and exact job revision. Set the job definition to the exact command array printed by `plan`, including the separate [Batch parameters](https://docs.aws.amazon.com/batch/latest/userguide/job_definition_parameters.html). Use a reviewed same-account ECR image by SHA-256 digest, no custom entrypoint, a read-only root, disabled public IP and no custom environment variables, secrets or mounts. Include Python, the SDK, `/app/runner.py` and `/app/config.json` containing **only** owner, bucket, region and project. Give the task read-only access to the required object versions and retention metadata. The worker verifies one receipt version. It never executes user code.
- The client checks queue and task settings. A queue tag and disabled public IP cannot independently establish network isolation, IAM restrictions or image safety. Inspect those before activation.

## Explicit actions and recovery

1. Re-run `plan` with your own configuration. To write the sanitized metadata once, replace `plan` with `store` and append `--approve store`. Save the returned version ID and checksum independently. A failed readback can follow a successful write. Inspect the version before retrying.
2. From a clean machine with a trusted receipt and its original digest, run the command below. It retrieves that version, checks active retention, hashes the stream and compares it with the local projection and S3 checksum. No local data is replaced.

```sh
python3 runner.py check "$CONFIG" "$DIGEST" --receipt "$RECEIPT" --version "$VERSION"
```

3. Optional paid execution requires replacing `check` with `submit` and appending `--approve submit`. The client verifies the remote object before submitting. Save the Batch ID and check final job status and worker logs independently. Submission does not establish completion. Avoid blind retries, which can create duplicate jobs.
