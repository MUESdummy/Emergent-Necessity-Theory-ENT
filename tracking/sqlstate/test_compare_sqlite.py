"""Only synthetic fixtures. Production databases are never opened by these tests."""
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path


class Compare(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.a, self.b = [Path(temp.name) / name for name in ('private-a', 'private-b')]
        rows = [(None,), (b'\0',), (1,), (1.0,), ('1',), ('نَعَمْ\0trial',), ('1',)]
        for path, records in [(self.a, rows), (self.b, rows[::-1])]:
            with closing(sqlite3.connect(path)) as db:
                db.executescript('CREATE TABLE secret(value); CREATE TABLE parent(k PRIMARY KEY);'
                                 'CREATE TABLE child(k REFERENCES parent(k));')
                db.executemany('INSERT INTO secret VALUES(?)', records)
                db.commit()

    def verdict(self, ok, path=None):
        result = subprocess.run([sys.executable, Path(__file__).with_name('compare_sqlite.py'),
                                 self.a, path or self.b], capture_output=True)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)
        self.assertEqual(result.stdout, b'PASS\n' if ok else b'FAIL\n')
        self.assertEqual(result.stderr, b'')

    def edit(self, script, path=None):
        with closing(sqlite3.connect(path or self.b)) as db:
            db.executescript(script)

    def test_reordered(self):
        self.verdict(True)

    def test_duplicate_changed(self):
        self.edit('DELETE FROM secret WHERE rowid=1; INSERT INTO secret VALUES(NULL);')
        self.verdict(False)

    def test_numeric_type(self):
        self.edit("UPDATE secret SET value=1.0 WHERE typeof(value)='integer';")
        self.verdict(False)

    def test_text_blob(self):
        self.edit("UPDATE secret SET value=CAST(value AS BLOB) WHERE typeof(value)='text';")
        self.verdict(False)

    def test_after_nul(self):
        self.edit("UPDATE secret SET value='نَعَمْ'||char(0)||'changed' WHERE rowid=2;")
        self.verdict(False)

    def test_schema(self):
        self.edit('CREATE INDEX extra ON secret(value);')
        self.verdict(False)

    def test_fk_both_invalid(self):
        for path in (self.a, self.b):
            self.edit('INSERT INTO child VALUES(7);', path)
        self.verdict(False)

    def test_unsafe_file(self):
        self.verdict(False, self.a)
        link = self.a.with_name('link')
        link.symlink_to(self.b)
        self.verdict(False, link)
        for suffix in ('-wal', '-shm', '-journal'):
            side = Path(str(self.b) + suffix)
            side.touch()
            self.verdict(False)
            side.unlink()
        self.edit('PRAGMA journal_mode=WAL;')
        self.verdict(False)

    def test_corrupt(self):
        self.b.write_bytes(self.b.read_bytes()[:512])
        self.verdict(False)


if __name__ == '__main__':
    unittest.main()
