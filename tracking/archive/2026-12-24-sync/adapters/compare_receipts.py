"""Compare the two archived receipt implementations on one shared synthetic input."""
import hashlib
import json
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def require(value, message):
    if not value:
        raise ValueError(message)


def replay(ent, seri):
    readers = [runpy.run_path(str(repo / 'tracking/runs/ledger.py')) for repo in (ent, seri)]
    sample = runpy.run_path(str(ent / 'tracking/runs/synthetic.py'))['sample']
    summary = runpy.run_path(str(ent / 'tracking/cloud/runner.py'))['summarize']
    results = []
    with TemporaryDirectory() as tmp:
        for project in ('ENT', 'SERI', 'Necessity'):
            source = Path(tmp) / project
            sample(project, '1' * 40, source)
            payload = source / 'run.json'
            record = json.loads(payload.read_bytes())
            record['created_utc'] = '2026-12-24T00:00:00Z'
            payload.write_bytes(json.dumps(record, indent=2).encode() + b'\n')
            for size in (0, 1, 262143, 262144, 262145, 524289):
                data = (bytes(range(256)) * 2049)[:size]
                (source / 'inputs/block.bin').write_bytes(data)
                left, right = [reader['describe'](source) for reader in readers]
                require(left == right, 'disagreement between receipt implementations')
                raw, run, state = left
                require(run['claims'][0]['outcome'] == 'unfavorable', 'outcome changed')
                require(state == 'six_checks_recorded', 'review state changed')
                require(json.loads(raw)['files']['inputs/block.bin'] ==
                        {'bytes': size, 'sha256': hashlib.sha256(data).hexdigest()}, 'incorrect digest')
                digest = hashlib.sha256(raw).hexdigest()
                redacted = json.loads(summary(raw, digest, project))
                require(redacted['receipt_sha256'] == digest, 'receipt reference changed')
                require(redacted['files'] == sorted([v['bytes'], v['sha256']]
                        for v in json.loads(raw)['files'].values()), 'summary changed')
                results.append([project, size, digest])
    return results


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Supply ENT and SERI checkout paths.')
    outputs = replay(*map(Path, sys.argv[1:]))
    print(json.dumps({'comparisons': len(outputs), 'sha256_of_json_rows':
                      hashlib.sha256(json.dumps(outputs, separators=(',', ':')).encode()).hexdigest()}))
