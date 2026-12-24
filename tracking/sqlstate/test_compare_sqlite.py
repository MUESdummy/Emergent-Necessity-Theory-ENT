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
        options = ['--scratch', self.scratch] if hasattr(self, 'scratch') else []
        result = subprocess.run([sys.executable, Path(__file__).with_name('compare_sqlite.py'),
                                 *options, self.a, path or self.b], capture_output=True)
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

    def test_indexed_counts_and_types(self):
        for path in (self.a, self.b):
            self.edit('CREATE TABLE inventory(id INTEGER PRIMARY KEY, x);'
                      'INSERT INTO inventory VALUES(1,0.0),(3,7);', path)
        self.verdict(True)
        self.edit('UPDATE inventory SET x=-0.0 WHERE id=1;')
        self.verdict(False)
        self.edit('UPDATE inventory SET x=0.0 WHERE id=1; INSERT INTO inventory VALUES(5,1);')
        self.verdict(False)

    def test_extra_indexed_row_either_side(self):
        for path in (self.a, self.b):
            self.edit('CREATE TABLE keyed(k INTEGER PRIMARY KEY, value);'
                      'INSERT INTO keyed VALUES(1,NULL);', path)
        self.verdict(True)
        for path in (self.a, self.b):
            self.edit('INSERT INTO keyed VALUES(2,NULL);', path)
            self.verdict(False)
            self.edit('DELETE FROM keyed WHERE k=2;', path)
            self.verdict(True)

    def test_key_order_and_nulls(self):
        for path, vals in ((self.a, "(NULL,'a'),(NULL,'b'),(1,'x')"),
                           (self.b, "(1,'x'),(NULL,'b'),(NULL,'a')")):
            self.edit('CREATE TABLE unkeyed(k PRIMARY KEY,x); INSERT INTO unkeyed VALUES '+vals, path)
        self.verdict(True)
        self.edit("UPDATE unkeyed SET x='b' WHERE x='a'")
        self.verdict(False)

    def test_composite_and_collations(self):
        for path, vals in ((self.a, "('a',2),('A',2)"), (self.b, "('A',2),('a',2)")):
            self.edit('CREATE TABLE paired("k""y" TEXT COLLATE NOCASE, other,'
                      'PRIMARY KEY("k""y" COLLATE BINARY,other)) WITHOUT ROWID;'
                      'INSERT INTO paired VALUES '+vals, path)
        self.verdict(True)

    def test_private_scratch(self):
        private = self.a.parent / 'protected'
        private.mkdir(mode=0o700)
        self.scratch = private
        self.verdict(True)
        for path in (self.a, self.b):
            self.edit("CREATE TABLE pairs(a,b); INSERT INTO pairs VALUES('ab','c'),(-7,1.0);", path)
        self.verdict(True)
        self.edit("UPDATE pairs SET a='a',b='bc' WHERE a='ab'")
        self.verdict(False)
        self.edit("UPDATE pairs SET a='ab',b='c' WHERE a='a';"
                  "DELETE FROM secret WHERE rowid=1; INSERT INTO secret VALUES(NULL);")
        self.verdict(False)
        self.assertEqual(list(private.iterdir()), [])

    def test_refuse_scratch_accessible_by_others(self):
        self.scratch = self.a.parent / 'shared'
        self.scratch.mkdir()
        self.scratch.chmod(0o750)
        self.verdict(False)

    def test_corrupt(self):
        self.b.write_bytes(self.b.read_bytes()[:512])
        self.verdict(False)


if __name__ == '__main__':
    unittest.main()
