"""Seal a completed, local, public reproduction audit into a fresh evidence directory."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import ledger

ROOT=Path(__file__).resolve().parents[2]


def package(target):
    ledger.need(not target.resolve().is_relative_to(ROOT), 'choose storage outside the repository')
    with TemporaryDirectory() as scratch:
        folder=Path(scratch)
        for name in ['inputs','outputs','checks']:
            (folder/name).mkdir()
        report=folder/'outputs/replay.json'
        subprocess.run([sys.executable,'-B',ROOT/'tracking/check.py','--receipt',report],
                       stdout=sys.stderr,check=True)
        result=json.loads(report.read_bytes())
        ledger.need(result['status']=='PASS','partial review')
        for name in ['edition.json','meaning/meaning.json','formal/Boundary.lean']:
            (folder/'inputs'/Path(name).name).write_bytes((ROOT/'tracking'/name).read_bytes())
        definition=json.loads((folder/'inputs/meaning.json').read_bytes())
        for name,item in definition['sources'].items():
            path=ROOT/name
            ledger.need(path.resolve().is_relative_to(ROOT) and not path.is_symlink(),'invalid path')
            raw=path.read_bytes()
            ledger.need(hashlib.sha256(raw).hexdigest()==item['sha256'],'input changed')
            out=folder/'inputs/sources'/name
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_bytes(raw)
        checks=[]
        for i,c in enumerate(result['checks']):
            name=f'checks/{i+1}.json'
            (folder/name).write_text(json.dumps(c,sort_keys=True)+'\n')
            checks.append(dict(method=c['check'],reviewer='automatic replay',status=c['outcome'].lower(),file=name))
        moment=datetime.fromisoformat(result['checked_utc']).strftime('%Y-%m-%dT%H:%M:%SZ')
        metadata=dict(project=result['project'],id='replay-'+ledger.digest(report)[:24],
                      created_utc=moment,commit=result['commit'],protocol='Transfer verification v1',
                      model='No model executed',tokenizer='No retokenization',seed='deterministic checks',
                      software='Python '+platform.python_version()+' / Lean 4.12.0',evidence='reproduction',
                      labels='automated, no human labels',languages='UTF-8 original bytes as selected',
                      equation='see inputs/meaning.json',sign='per source definition',units='per cited instrument',
                      threshold='unchanged, see frozen catalog',precision='file bytes exact, mathematical scope in catalog',
                      claims=[dict(statement='Scoped software checks reproduce on this checkout.',
                                   result=result['status'],outcome='favorable',checks=checks)])
        (folder/'run.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
        return ledger.seal(folder,target)


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Pass one new external snapshot directory.')
    print(package(Path(sys.argv[1])))
