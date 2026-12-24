"""Run on Linux with Python 3.12. Pass the path to the reviewed compare_sqlite.py.
Only synthetic records are used. The two databases are temporary. Run in an
isolated directory with sufficient RAM for one million distinct rows.
"""
from contextlib import closing
import hashlib
import json
import math
from pathlib import Path
import resource
import sqlite3
import subprocess
import sys
import tempfile
import time


def run(checker):
    digest = hashlib.sha256(checker.read_bytes()).hexdigest()
    if digest != 'e92fee17d43e83118d81b057fd53f779fea7db91119e017f628776ab3dc08167':
        raise RuntimeError('Use the checker from a recorded release')
    n = 1_000_000
    report = dict(rows=n, evidence='synthetic', program_sha256=digest, python=sys.version.split()[0],
                  sqlite=sqlite3.sqlite_version, trials=[],
                  limits='One local table of short rows. The primary key allows streaming. This test does not cover the keyless path. Timing and peak memory depend on the host. No production or throughput conclusion.')
    with tempfile.TemporaryDirectory() as work:
        a, b = (Path(work)/x for x in ('left.db','right.db'))
        with closing(sqlite3.connect(a)) as src, closing(sqlite3.connect(b)) as dest:
            src.execute('CREATE TABLE sample(seq INTEGER PRIMARY KEY, label TEXT, reading REAL, payload BLOB, absent INTEGER)')
            src.executemany('INSERT INTO sample VALUES(?,?,?,?,?)',
                            ((i, 'بَلَى' if i%2 else 'yes', i/8, i.to_bytes(4, 'little'), None) for i in range(1, n+1)))
            src.commit()
            src.backup(dest)
        report['source_bytes'] = a.stat().st_size

        def trial(name, expect, edit=None, arg=None):
            if edit:
                with closing(sqlite3.connect(b)) as c:
                    if c.execute(edit,(arg,n-1)).rowcount != 1:
                        raise RuntimeError('Wrong number of rows affected')
                    c.commit()
            start = time.perf_counter()
            p = subprocess.run([sys.executable,'-B',checker,a,b],capture_output=True, text=True)
            result = dict(case=name, expected=expect, actual=p.stdout.strip(), exit=p.returncode,
                          elapsed_seconds=round(time.perf_counter()-start,3))
            if (result['actual'],p.returncode) != (expect,int(expect=='FAIL')) or p.stderr:
                raise RuntimeError(result)
            report['trials'].append(result)
            print(name, 'as expected', file=sys.stderr, flush=True)

        trial('untouched backup','PASS')
        trial('remove one Arabic diacritic','FAIL','UPDATE sample SET label=? WHERE seq=?','بَلى')
        with closing(sqlite3.connect(b)) as c:
            c.execute('UPDATE sample SET label=? WHERE seq=?',('بَلَى',n-1))
            c.commit()
        trial('advance one binary64 step','FAIL','UPDATE sample SET reading=? WHERE seq=?',math.nextafter((n-1)/8, math.inf))
        trial('restore both original values','PASS','UPDATE sample SET reading=? WHERE seq=?',(n-1)/8)
    report['largest_child_peak_rss_KiB_linux']=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    return report


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]).resolve()),indent=2))
