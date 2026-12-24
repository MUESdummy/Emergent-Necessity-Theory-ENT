"""Compare two quiescent offline SQLite files. See SQLITE.md for the exact scope."""
from collections import Counter
from contextlib import ExitStack, closing
from itertools import zip_longest
from pathlib import Path
import os
import sqlite3
from tempfile import TemporaryDirectory
import stat
import struct
import sys


class Text(bytes):
    """Keep SQLite TEXT bytes distinct from BLOB bytes."""


def require(condition):
    if not condition:
        raise ValueError('snapshot verification failed')


def inspect_file(path):
    require(not any(p.is_symlink() for p in [path, *path.parents]))
    require('..' not in path.parts)
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size >= 512)
    for suffix in ('-wal', '-shm', '-journal'):
        try:
            Path(str(path) + suffix).lstat()
        except FileNotFoundError:
            continue
        raise ValueError('sidecar present')
    with path.open('rb') as file:
        header = file.read(20)
    require(header[:16] == b'SQLite format 3\0' and header[18:] == b'\x01\x01')
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def schema(db):
    db.text_factory = Text
    db.executescript('PRAGMA trusted_schema=OFF; PRAGMA query_only=ON; PRAGMA temp_store=MEMORY; BEGIN;')
    require(db.execute('PRAGMA encoding').fetchone() == (b'UTF-8',))
    require(all(row[2] in (b'table', b'view') for row in db.execute('PRAGMA table_list')))
    require(db.execute('PRAGMA integrity_check').fetchall() == [(b'ok',)])
    require(db.execute('PRAGMA foreign_key_check').fetchone() is None)
    return (db.execute('PRAGMA user_version').fetchone(), db.execute('PRAGMA application_id').fetchone(),
            db.execute('SELECT type,name,tbl_name,sql FROM main.sqlite_schema ORDER BY type,name').fetchall())


def quote(name):
    return '"' + name.decode('utf-8').replace('"', '""') + '"'


def indexed_query(left, right, name):
    """Return a total order only when both copies have a usable, non-null primary key."""
    columns = left.execute('PRAGMA main.table_xinfo(' + name + ')')
    keys = [quote(c[1]) for c in sorted(columns, key=lambda c: c[5]) if c[5]]
    if not keys:
        return None
    order = ', '.join(k + ' COLLATE BINARY' for k in keys)
    query = 'SELECT * FROM main.' + name + ' ORDER BY ' + order
    missing = ' OR '.join(k + ' IS NULL' for k in keys)
    for db in (left, right):
        plan = db.execute('EXPLAIN QUERY PLAN ' + query)
        if any(b'TEMP B-TREE' in r[3] for r in plan):
            return None
        if db.execute('SELECT 1 FROM main.' + name + ' WHERE ' + missing + ' LIMIT 1').fetchone():
            return None
    return query


def rows(db, query):
    for row in db.execute(query):
        yield tuple((type(v), struct.pack('>d', v) if type(v) is float else v) for v in row)


def encode(row):
    """Encode complete rows with unambiguous field boundaries and SQLite storage types."""
    key = bytearray()
    for kind, value in row:
        if value is None:
            key += b'N'
        elif kind is int:
            key += b'I' + struct.pack('>q', value)
        elif kind is float:
            key += b'F' + value
        else:
            require(kind in (Text, bytes))
            key += b'T' if kind is Text else b'B'
            key += struct.pack('>Q', len(value))
            key += value
    return bytes(key)


def compare_disk(left, right, query, scratch):
    """Use exact encoded rows as keys. Only an explicit private directory permits disk spill."""
    with TemporaryDirectory(dir=scratch) as tmp:
        with closing(sqlite3.connect(Path(tmp) / 'counts.db')) as db:
            db.executescript('PRAGMA temp_store=MEMORY; PRAGMA cache_size=-8192;'
                             'CREATE TABLE counts(k BLOB PRIMARY KEY, n INTEGER NOT NULL) WITHOUT ROWID;')
            update = ('INSERT INTO counts VALUES(?,?) ON CONFLICT(k) DO UPDATE SET n=n+excluded.n')
            for source, step in ((left, 1), (right, -1)):
                db.executemany(update, ((encode(r), step) for r in rows(source, query)))
            require(db.execute('SELECT 1 FROM counts WHERE n<>0 LIMIT 1').fetchone() is None)


def compare_table(left, right, table, scratch):
    name = quote(table)
    ordered = indexed_query(left, right, name)
    if ordered:
        missing = object()
        for a, b in zip_longest(rows(left, ordered), rows(right, ordered), fillvalue=missing):
            require(a is not missing and b is not missing and a == b)
        return
    query = 'SELECT * FROM main.' + name
    if scratch is not None:
        compare_disk(left, right, query, scratch)
        return
    counts = Counter(rows(left, query))
    for row in rows(right, query):
        require(counts[row] > 0)
        counts[row] -= 1
        if not counts[row]:
            del counts[row]
    require(not counts)


def verify(paths):
    scratch = None
    if len(paths) == 4 and paths[0] == '--scratch':
        scratch = Path(paths[1]).absolute()
        require('..' not in scratch.parts and scratch.resolve(strict=True) == scratch)
        info = scratch.stat()
        require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and info.st_mode & 0o077 == 0)
        paths = paths[2:]
    require(len(paths) == 2 and sqlite3.sqlite_version_info >= (3, 37, 0))
    files = [Path(p).absolute() for p in paths]
    before = [inspect_file(p) for p in files]
    require(before[0][:2] != before[1][:2])
    with ExitStack() as stack:
        left, right = [stack.enter_context(closing(sqlite3.connect(
            p.as_uri() + '?mode=ro&immutable=1', uri=True))) for p in files]
        metadata = schema(left)
        require(metadata == schema(right))
        tables = [r[1] for r in metadata[2] if r[0] == b'table']
        require(any(not name.startswith(b'sqlite_') for name in tables))
        for table in tables:
            compare_table(left, right, table, scratch)
    require([inspect_file(p) for p in files] == before)


if __name__ == '__main__':
    try:
        verify(sys.argv[1:])
    except (OSError, sqlite3.Error, ValueError, OverflowError, MemoryError, RuntimeError, AttributeError):
        print('FAIL')
        sys.exit(1)
    print('PASS')
