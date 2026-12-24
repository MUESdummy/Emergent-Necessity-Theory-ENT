"""Compare two quiescent offline SQLite files. See SQLITE.md for the exact scope."""
from collections import Counter
from contextlib import ExitStack, closing
from pathlib import Path
import sqlite3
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


def rows(db, table):
    quoted = '"' + table.decode().replace('"', '""') + '"'
    for row in db.execute('SELECT * FROM main.' + quoted):
        yield tuple((type(v), struct.pack('>d', v) if type(v) is float else v) for v in row)


def verify(paths):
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
            counts = Counter(rows(left, table))
            for row in rows(right, table):
                require(counts[row] > 0)
                counts[row] -= 1
                if not counts[row]:
                    del counts[row]
            require(not counts)
    require([inspect_file(p) for p in files] == before)


if __name__ == '__main__':
    try:
        verify(sys.argv[1:])
    except (OSError, sqlite3.Error, ValueError, OverflowError, MemoryError):
        print('FAIL')
        sys.exit(1)
    print('PASS')
