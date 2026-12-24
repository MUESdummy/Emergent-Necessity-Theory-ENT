# Research transfer receipts · 24 December 2026

[Download the public ZIP](Research_Transfer_Receipts_2026-12-24_Public.zip) · [SHA-256 checksum](Research_Transfer_Receipts_2026-12-24_Public.zip.sha256) · [Tracking guide](../../../TRACKING.md)

Use these 55 files to check the selected release evidence for ENT, SERI and Necessity. The ZIP includes the verification program, individual check results, synthetic load measurements and an internal checksum list. The original project inputs remain in their respective Git histories. The archive contains no production database rows.

## Verify before running the code

Save both linked files in the same directory. On Linux, run the following commands there.

```sh
sha256sum -c Research_Transfer_Receipts_2026-12-24_Public.zip.sha256
unzip -n Research_Transfer_Receipts_2026-12-24_Public.zip -d transfer-review
cd transfer-review
sha256sum -c SHA256SUMS
```

Read the enclosed README.md before running verify.py. You need the full Git history of the project you choose. Use the release commit in its audit.json and write the reconstruction to a new directory.

## Publication review

The public edition removes account links and deployment identifiers from the guide and audit summaries. The ZIP header dates were normalized and the internal checksum list was rebuilt. All other 50 files match the original bytes. The three reconstructed evidence snapshots matched their original DVC copies. Public commit hashes are retained for reproducibility. Git history outside the ZIP has its own author metadata.

The tests measure transfer integrity. They preserve the historical ENT Python workflow failure and the limitations of the research. They do not certify production recovery or validate scientific claims.
