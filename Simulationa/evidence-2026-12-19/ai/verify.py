"""Offline checks. Python 3.11+, standard library."""
import hashlib,json,math
from pathlib import Path
from recount import analyze,auc,require
from external import within,tolerances

here=Path(__file__).resolve().parent
for line in (here/'lock.sha256').read_text().splitlines():
    h,path=line.split()
    require(hashlib.sha256((here/path).read_bytes()).hexdigest()==h,path)
summaries=json.loads((here/'results.json').read_text())
for i,m in enumerate(['Qwen','SmolLM']):
    path=here/f'run{i}.jsonl'
    s=analyze(path)
    require(summaries[m]==s,'summary')
    # Spot disagreements in event scoring with a second implementation that uses
    # correctness strings and separate arithmetic keys.
    nlabels=0
    test=[]
    for line in path.read_text().splitlines():
        r=json.loads(line)
        expected='A' if r['pos']==r['rev'] else 'B'
        for v in r['rows'].values():
            require(math.exp(-v['cost'])<=max(v['pA'],1-v['pA'])+1e-10,'code mass')
            require(len(bytes.fromhex(v['sha']))==32,'fingerprint')
        nlabels+=len(r['rows'])
        seq=''.join('+' if r['rows'][k]['answer']==expected else '-' for k in ['clean','P1','P2','P3','P4'])
        test.append(seq)
    require(nlabels==320,'measurements')
    for field,pattern in [('eligible','++'),('collapse','++--'),('persistent','++---')]:
        require(sum(a.startswith(pattern) for a in test)==s['totals'][field],field)
    require(test.count('++--+')==s['immediate_corrections'],'correction')
    require(s['totals']['fresh_match']==32,'clean replay')
require(auc([], 'y')['auroc'] is None,'absent class')
for v,w,ans in ((1,1,.5),(1,0,1),(0,1,0)):
    sample=[{'y':True,'risk':{'r':v}}, {'y':False,'risk':{'r':w}}]
    require(auc(sample,'y')['auroc']['r']==ans,'ties and direction')
for key,t in tolerances.items():
    require(within(t,t),'inclusive '+key)
    for i in range(5):
        z=list(t)
        z[i]+=1e-5
        require(not within(z,t),'all conditions required')
print('Protocol files, both 320-call summaries, fresh replays, event counters, ranking and thresholds verified.')
