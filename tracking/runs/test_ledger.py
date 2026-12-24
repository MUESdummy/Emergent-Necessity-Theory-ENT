"""Exercise portable behavior without touching a live repository or experiment."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch, MagicMock
import os
import sys

import ledger
from synthetic import sample


class LedgerTest(unittest.TestCase):
    def setUp(self):
        area = TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.base = Path(area.name)
        self.source = self.base / "source"
        self.target = self.base / "archive"
        sample("SERI", "1" * 40, self.source)
        self.file = self.source / "run.json"
        self.run = json.loads(self.file.read_bytes())
        self.claim = self.run["claims"][0]

    def save(self):
        self.file.write_text(json.dumps(self.run), encoding="utf-8")

    def test_digest_boundaries(self):
        binary = self.base / "binary"
        sample_bytes = bytes(range(256)) * 2049
        for size in (0, 1, 262143, 262144, 262145, 524289):
            with self.subTest(size=size):
                content = sample_bytes[:size]
                binary.write_bytes(content)
                self.assertEqual(ledger.digest(binary), hashlib.sha256(content).hexdigest())

    def test_roundtrip(self):
        for project in ("SERI", "ENT", "Necessity"):
            self.run["project"] = project
            self.save()
            target = self.base / project
            h = ledger.seal(self.source, target)
            run, state = ledger.verify(target, h)
            self.assertEqual(run, self.run)
            self.assertEqual(state, "six_checks_recorded")
            self.assertEqual(run["claims"][0]["outcome"], "unfavorable")
            with self.assertRaises(FileExistsError):
                ledger.seal(self.source, target)

    def test_still_preserves_failed_or_incomplete_review(self):
        self.claim["checks"][0]["status"] = "fail"
        self.save()
        h = ledger.seal(self.source, self.target)
        self.assertEqual(ledger.verify(self.target, h)[1], "review_required")
        self.claim["checks"] = self.claim["checks"][1:]
        self.save()
        self.assertEqual(ledger.describe(self.source)[2], "review_required")

    def test_undeclared_changes(self):
        h = ledger.seal(self.source, self.target)
        with self.assertRaises(ValueError):
            ledger.verify(self.target, "0" * 64)
        payload = self.target / "payload"
        pair = payload / "inputs/pair.tsv"
        original = pair.read_bytes()
        pair.write_bytes(original.replace("ْ".encode(), b""))
        with self.assertRaises(ValueError):
            ledger.verify(self.target, h)
        pair.write_bytes(original)
        (payload / "outputs/added").touch()
        with self.assertRaises(ValueError):
            ledger.verify(self.target, h)
        (payload / "outputs/added").unlink()
        (payload / "outputs/result.json").unlink()
        with self.assertRaises(ValueError):
            ledger.verify(self.target, h)

    def test_no_repeated_check(self):
        self.claim["checks"][2]["file"] = self.claim["checks"][0]["file"]
        self.save()
        with self.assertRaises(ValueError):
            ledger.seal(self.source, self.target)

    def test_no_ambiguous_spec(self):
        self.file.write_text('{"threshold":"1","threshold":"2"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            ledger.seal(self.source, self.target)

    def test_reject_unsafe_input(self):
        (self.source / "outputs/link").symlink_to(self.file)
        with self.assertRaises(ValueError):
            ledger.seal(self.source, self.target)
        (self.source / "outputs/link").unlink()
        with self.assertRaises(ValueError):
            ledger.seal(self.source, self.source / "nested")

    def test_mock_dvc_failure_is_visible(self):
        h = ledger.seal(self.source, self.target)
        with patch("shutil.which", return_value="dvc"), patch("subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, "missing DVC pointer"):
                ledger.dvc_export(self.target, h, self.base / "cache")
            self.assertFalse(any("push" in c.args[0] for c in run.call_args_list))

    def test_mock_mlflow_stays_local(self):
        h = ledger.seal(self.source, self.target)
        mod = MagicMock()
        client = mod.MlflowClient.return_value
        data = client.get_run.return_value.data
        data.params = {}
        client.log_param.side_effect = lambda _, k, v: data.params.update({k: v})
        def create(experiment, tags):
            data.tags = tags
            return MagicMock()
        client.create_run.side_effect = create
        with patch.dict(sys.modules, {"mlflow": MagicMock(), "mlflow.client": mod}), \
             patch.dict(os.environ, {"MLFLOW_TRACKING_URI": "https://invalid.example"}):
            ledger.mlflow_export(self.target, h, self.base / "store")
        self.assertTrue(mod.MlflowClient.call_args.kwargs["tracking_uri"].startswith("sqlite:////"))
        self.assertEqual(data.params["outcome_0"], "unfavorable")
        self.assertEqual(data.tags["sha256"], h)
        client.set_terminated.assert_called_once()


if __name__ == "__main__":
    unittest.main()
