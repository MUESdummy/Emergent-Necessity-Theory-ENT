"""Replay this project's pinned transfer checks. No network, cloud credentials or production data required."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import argparse
import json
import os
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
ENV = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
ENV.update(GIT_NO_REPLACE_OBJECTS='1', GIT_NO_LAZY_FETCH='1',
           GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull, PYTHONDONTWRITEBYTECODE='1')
PY = [sys.executable, '-B']


def require(condition, text):
    if not condition:
        raise ValueError(text)


def git(folder, *args):
    return subprocess.check_output(['git','-C',folder,*args], env=ENV).decode().strip()


def verify_files(m):
    require(git(ROOT,'rev-parse',m['baseline']+'^{tree}') == m['tree'], 'wrong Git tree')
    git(ROOT,'merge-base','--is-ancestor',m['baseline'],'HEAD')
    for name, expected in m['files'].items():
        p = ROOT / name
        require(p.resolve().is_relative_to(ROOT) and p.is_file() and not p.is_symlink(), name)
        require(sha256(p.read_bytes()).hexdigest()==expected, 'review changed source '+name)
    if m['project']=='ENT':
        report=json.loads((ROOT/'seri-tracker-feed.json').read_bytes())
        require(set(report)=={'version','revision','observed','fingerprints','changes'} and
                report['version']==1 and type(report['revision']) is int and report['revision']>=2,
                'unknown tracker revision')
        import re
        require(len(report['fingerprints'])==31 and all(re.fullmatch('[0-9a-f]{64}',v)
                for v in report['fingerprints'].values()), 'unexpected fingerprint representation')
        prior=git(ROOT,'show',m['baseline']+':seri-tracker-feed.json')
        require(set(report['fingerprints']) == set(json.loads(prior)['fingerprints']), 'feed keys changed')
        if report['revision']==2:
            require(sha256((ROOT/'seri-tracker-feed.json').read_bytes()).hexdigest()==m['feed_at_review'],
                    'same feed revision has different bytes')
    print(len(m['files']), 'selected files match',flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site',type=Path,help='optional restricted source checkout, read-only')
    parser.add_argument('--ent',type=Path,help='ENT checkout for joint SERI verification')
    parser.add_argument('--receipt',type=Path,help='unused JSON path outside this repository')
    parser.add_argument('--core-only',action='store_true',help='record a limited run without Lean')
    a=parser.parse_args()
    data=(BASE/'edition.json').read_bytes()
    m=json.loads(data)
    project=m['project']
    if a.ent and project!='SERI':
        parser.error('--ent applies to SERI only')
    if a.receipt:
        require(not a.receipt.resolve().is_relative_to(ROOT) and not a.receipt.exists(),'choose a new external receipt path')
    results=[]
    commit=git(ROOT,'rev-parse','HEAD')
    def run(name, task):
        started=time.monotonic()
        print('Checking',name,flush=True)
        try:
            if callable(task):
                task()
            else:
                subprocess.run(task,cwd=ROOT,env=ENV,check=True)
            outcome='PASS'
        except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError) as error:
            print(name,'requires review',str(error),file=sys.stderr)
            outcome='FAIL'
        results.append(dict(check=name,outcome=outcome,seconds=round(time.monotonic()-started,3)))
    def proof():
        version=subprocess.check_output(['lean','--version'],cwd=BASE/'formal',env=ENV).decode()
        require('version 4.12.0,' in version, 'expected pinned Lean 4.12.0')
        subprocess.run(['lean','-DwarningAsError=true','Boundary.lean'],check=True,cwd=BASE/'formal',env=ENV)
    def check_site():
        require(git(a.site,'rev-parse',m['site_commit']+'^{tree}')==m['site_tree'],'wrong source tree')
        require(git(a.site,'rev-parse','HEAD')==m['site_commit'],'different Sites revision')
        require(not git(a.site,'status','--porcelain','--untracked-files=no'),'tracked checkout changes')
    def clean():
        require(commit==git(ROOT,'rev-parse','HEAD'),'HEAD moved')
        require(not git(ROOT,'status','--porcelain','--untracked-files=normal','--','tracking','TRACKING.md'),
                'tracking changes outside the committed release')
        git(ROOT,'diff','--exit-code','--quiet','HEAD','--',*m['files'])
    run('baseline and selected source fingerprints',lambda:verify_files(m))
    run('Bilingual ihkām publication',PY+['-I','tracking/release/check_ihkam.py'])
    run('SERI bilingual publication and original counts',PY+['tracking/release/check_first_errors.py'])
    if project=='ENT':
        run('SERI public source index and feed',PY+['-I','tracking/release/test_sync_tracker.py'])
    for option in ('--git','--root'):
        run('meaning '+option,PY+['tracking/meaning/meaning.py',option,'.'])
    for test in ['meaning/test_meaning','recover/test_recover','runs/test_ledger','sqlstate/test_compare_sqlite']:
        run(test,PY+['tracking/'+test+'.py'])
    if not a.core_only:
        run('formal lemmas',proof)
    if project=='Necessity':
        run('550 portable files and reconstructed Git root',PY+['tracking/release/verify.py'])
    if a.ent:
        run('31 archived public tracker fingerprints',['node','tracking/release/check-feed.mjs','.',a.ent])
    if a.site:
        run('Sites commit and tree',check_site)
    run('source stayed fixed',clean)
    ok=all(r['outcome']=='PASS' for r in results)
    status=('CORE_ONLY' if a.core_only else 'PASS') if ok else 'REVIEW_REQUIRED'
    receipt=dict(format=1,project=project,commit=commit,source_tree=git(ROOT,'rev-parse',commit+'^{tree}'),
                 checked_utc=datetime.now(timezone.utc).isoformat(),edition_sha256=sha256(data).hexdigest(),
                 site_verified=bool(a.site and any(r['check']=='Sites commit and tree' and r['outcome']=='PASS' for r in results)),
                 joint_feed_checked=bool(a.ent),scope='Selected release checks only. No live database, scientific approval or publication.',checks=results,status=status)
    raw=(json.dumps(receipt,indent=2)+'\n').encode()
    if a.receipt:
        with a.receipt.open('xb') as f:
            f.write(raw)
    print(raw.decode(), 'receipt SHA-256',sha256(raw).hexdigest())
    return 0 if ok else 1

if __name__=='__main__':
    raise SystemExit(main())
