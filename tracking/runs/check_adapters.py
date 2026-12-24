"""Opt-in offline DVC checkout and independent MLflow SQLite readback for each project."""
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

import ledger
from synthetic import sample


def exercise(root, project):
    source = root / "source"
    archive = root / "archive"
    sample(project, "1" * 40, source)
    digest = ledger.seal(source, archive)
    ledger.dvc_export(archive, digest, root / "dvc")
    recovered = root / "dvc/data"
    run, state = ledger.verify(recovered, digest)
    ledger.need(ledger.inventory(source) == ledger.inventory(recovered / "payload"),
                "DVC checkout changed a file")
    ledger.mlflow_export(recovered, digest, root / "mlflow")
    uri = (root / "mlflow/runs.sqlite").as_uri() + "?mode=ro"
    db = sqlite3.connect(uri, uri=True)
    try:
        ledger.need(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite error")
        names = db.execute("SELECT experiments.name, runs.status FROM runs "
                           "JOIN experiments USING (experiment_id)").fetchall()
        ledger.need(names == [(project, "FINISHED")], "unexpected run or project")
        tags = dict(db.execute("SELECT key, value FROM tags"))
        params = dict(db.execute("SELECT key, value FROM params"))
        ledger.need(tags["sha256"] == digest and tags["checks"] == state, "invalid MLflow tags")
        ledger.need(params["outcome_0"] == "unfavorable" and
                    params["result_0"] == run["claims"][0]["result"], "incorrect outcome")
    finally:
        db.close()
    print(project, "synthetic DVC and MLflow checks passed")


if __name__ == "__main__":
    for name in ("ENT", "SERI", "Necessity"):
        with TemporaryDirectory() as folder:
            exercise(Path(folder), name)
