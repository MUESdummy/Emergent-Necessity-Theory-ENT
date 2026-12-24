"""Isolated PostgreSQL regression and recovery test. No sockets or production database."""
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SCHEMA = (HERE / 'schema.sql').read_text()
APPEND = (HERE / 'append.sql').read_text()
ROLES = 'CREATE ROLE release_receipt_writer NOLOGIN; CREATE ROLE release_receipt_reader NOLOGIN;'
WRITER = 'SET ROLE release_receipt_writer;'
READER = 'SET ROLE release_receipt_reader;'
QUERY = 'SELECT * FROM release_log.receipt ORDER BY project, receipt_sha256'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('PG')}
ENV.update(PGTZ='UTC', LC_ALL='C')


def init(path):
    subprocess.run(['initdb', '-U', 'trial', '-D', path, '--locale=C', '-E', 'UTF8',
                    '--auth-local=trust', '--auth-host=reject', '--no-instructions'],
                   env=ENV, check=True, stdout=subprocess.DEVNULL)
    sql(path, ROLES, SCHEMA)


def sql(path, *blocks, errors=()):
    # In single-user mode -j separates SQL blocks on semicolon plus blank line.
    result = subprocess.run(['postgres', '--single', '-D', path, '-j', '-c', 'shared_buffers=8MB',
                             '-c', 'log_error_verbosity=verbose', 'postgres'],
                            input='\n\n'.join(block.strip() for block in blocks) + '\n\n',
                            env=ENV, text=True, capture_output=True, timeout=45, check=True)
    seen = re.findall(r'(?:ERROR|FATAL|PANIC):\s+(\w{5}):', result.stderr)
    if seen != list(errors):
        raise RuntimeError(f'Expected {errors}, received {seen}. {result.stderr}')
    return result.stdout


def event(**changes):
    fields = dict(project='ENT', source_sha='a' * 40, site_sha=None, receipt_sha256='1' * 64,
                  verified_at='2026-01-01T00:00:00Z', passed=6, required=6, verdict='PASS')
    values = ['NULL' if v is None else "'" + str(v).replace("'", "''") + "'"
              for v in (fields | changes).values()]
    return 'EXECUTE record_receipt(' + ','.join(values) + ');'


def run(tmp):
    first, second = tmp / 'first', tmp / 'second'
    before, after = tmp / 'before.csv', tmp / 'after.csv'
    source = str(before).replace("'", "''")
    restored = str(after).replace("'", "''")
    init(first)
    sql(first, WRITER, APPEND, event(),
        event(project='SERI', receipt_sha256='2' * 64, site_sha='b' * 40),
        event(project='Necessity', receipt_sha256='3' * 64, site_sha='c' * 40))
    bad = [dict(project='other'), dict(source_sha='test'), dict(site_sha='test'),
           dict(receipt_sha256='x'), dict(required=7), dict(verdict='FAIL'),
           dict(passed=0, required=0), dict(verified_at='infinity')]
    sql(first, WRITER, APPEND, event(), *(event(**v) for v in bad), QUERY + ';',
        errors=['23505'] + ['23514'] * len(bad) + ['42501'])
    sql(first, READER, 'DELETE FROM release_log.receipt;', errors=['42501'])
    sql(first, READER, QUERY + ';')
    sql(first, f"COPY ({QUERY}) TO '{source}' WITH (FORMAT csv, HEADER);")
    if len(before.read_bytes().splitlines()) != 4:
        raise RuntimeError('Expected header and one row per project')
    init(second)
    sql(second, f"COPY release_log.receipt FROM '{source}' WITH (FORMAT csv, HEADER MATCH);")
    edits = ['DELETE FROM release_log.receipt;', 'TRUNCATE release_log.receipt;',
             'UPDATE release_log.receipt SET passed = 1;']
    sql(second, *edits, errors=['55000'] * 3)
    sql(second, WRITER, *edits, APPEND, event(), errors=['42501'] * 3 + ['23505'])
    sql(second, f"COPY ({QUERY}) TO '{restored}' WITH (FORMAT csv, HEADER);")
    if before.read_bytes() != after.read_bytes():
        raise RuntimeError('Recovered rows differ')
    print('PASS. Three projects, invalid rows, duplicates, permissions, mutation guards, clean CSV restore.')


if __name__ == '__main__':
    with TemporaryDirectory() as directory:
        run(Path(directory).resolve())
