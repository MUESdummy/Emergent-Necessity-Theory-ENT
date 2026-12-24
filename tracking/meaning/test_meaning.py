"""From this directory run python3 -B -m unittest test_meaning."""
import hashlib
import os
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path


# Load the companion script even if the surrounding project has its own meaning package.
spec = importlib.util.spec_from_file_location("reference", Path(__file__).with_name("meaning.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class Tests(unittest.TestCase):
    def setUp(self):
        self.raw = m.CATALOG.read_bytes()
        self.ref = m.catalog(self.raw)

    def test_replay(self):
        self.assertEqual(len(set(m.replay(self.ref))), 6)

    def test_changed_catalog(self):
        with self.assertRaisesRegex(ValueError, "catalog bytes"):
            m.catalog(self.raw.replace(b"\n", b"\r\n"))

    def test_source_damage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "sample"
            expected = "بلى.\n".encode()
            record = {"sources": {p.name: {"sha256": hashlib.sha256(expected).hexdigest()}}}
            with self.assertRaises(FileNotFoundError):
                m.read_sources(record, root=root)
            p.write_bytes(expected)
            self.assertEqual(m.read_sources(record, root=root)[p.name].encode(), expected)
            p.write_bytes("نعم.\n".encode())
            with self.assertRaisesRegex(ValueError, "changed bytes"):
                m.read_sources(record, root=root)

    def test_git_snapshot_differs_from_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args], text=True,
                     env={"PATH": os.environ["PATH"], "HOME": tmp, "GIT_CONFIG_GLOBAL":os.devnull,
                          "GIT_CONFIG_NOSYSTEM":"1"}).strip()
            git("init", "-q")
            p = root / "sample"
            p.write_bytes(b"first")
            git("add", "sample")
            git("-c", "user.name=Test", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
            record = {"commit": git("rev-parse", "HEAD"),
                      "sources": {"sample": {"sha256": hashlib.sha256(b"first").hexdigest()}}}
            p.write_bytes(b"second")
            self.assertEqual(m.read_sources(record, git=root), {"sample": "first"})
            with self.assertRaisesRegex(ValueError, "changed bytes"):
                m.read_sources(record, root=root)

    def test_grid_damage(self):
        for grid in self.ref["reference_grid"].values():
            grid["cases"] += 1
            with self.assertRaisesRegex(ValueError, "grid changed"):
                m.replay(self.ref)
            grid["cases"] -= 1

    def test_instrument_substitution(self):
        self.ref["formulas"]["k84_raw"] = self.ref["formulas"]["wiki_gain"]
        with self.assertRaisesRegex(ValueError, "formula identity"):
            m.replay(self.ref)

    def test_false_equivalence(self):
        with self.assertRaisesRegex(ValueError, "identity failed"):
            m.check_grid({}, [(1, -1)])


if __name__ == "__main__":
    unittest.main()
