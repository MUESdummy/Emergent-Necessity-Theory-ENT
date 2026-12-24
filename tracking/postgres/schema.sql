-- Install once as the schema owner in a separate research database.
BEGIN;
CREATE SCHEMA release_log;
REVOKE ALL ON SCHEMA release_log FROM PUBLIC;
CREATE TABLE release_log.receipt (
    project text COLLATE "C" NOT NULL CHECK (project IN ('ENT','SERI','Necessity')),
    source_sha text COLLATE "C" NOT NULL CHECK (source_sha ~ '^[0-9a-f]{40}([0-9a-f]{24})?$'),
    site_sha text COLLATE "C" CHECK (site_sha ~ '^[0-9a-f]{40}([0-9a-f]{24})?$'),
    receipt_sha256 text COLLATE "C" NOT NULL CHECK (receipt_sha256 ~ '^[0-9a-f]{64}$'),
    verified_at timestamptz NOT NULL CHECK (isfinite(verified_at)),
    logged_at timestamptz NOT NULL DEFAULT statement_timestamp(),
    passed integer NOT NULL,
    required integer NOT NULL CHECK (required > 0 AND passed = required),
    verdict text COLLATE "C" NOT NULL CHECK (verdict = 'PASS'),
    PRIMARY KEY (project, receipt_sha256)
);
CREATE FUNCTION release_log.prevent_mutation() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'Release receipts are append-only' USING ERRCODE = '55000';
END;
$$;
CREATE TRIGGER preserve_receipts BEFORE UPDATE OR DELETE OR TRUNCATE
    ON release_log.receipt FOR EACH STATEMENT EXECUTE FUNCTION release_log.prevent_mutation();
REVOKE ALL ON release_log.receipt FROM PUBLIC, release_receipt_writer, release_receipt_reader;
GRANT USAGE ON SCHEMA release_log TO release_receipt_writer, release_receipt_reader;
GRANT INSERT (project, source_sha, site_sha, receipt_sha256, verified_at, passed, required, verdict)
    ON release_log.receipt TO release_receipt_writer;
GRANT SELECT ON release_log.receipt TO release_receipt_reader;
COMMIT;
