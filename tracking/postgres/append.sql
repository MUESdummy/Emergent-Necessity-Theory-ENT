-- Prepare once per connection. Bind the eight parameters in the order shown.
PREPARE record_receipt(text, text, text, text, timestamptz, integer, integer, text) AS
INSERT INTO release_log.receipt
    (project, source_sha, site_sha, receipt_sha256, verified_at, passed, required, verdict)
VALUES ($1, $2, $3, $4, $5, $6, $7, $8);
