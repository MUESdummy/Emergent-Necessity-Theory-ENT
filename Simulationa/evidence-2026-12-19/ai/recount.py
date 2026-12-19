"""Read the 64 development paths without loading a model. Python 3.11+ standard library."""
from pathlib import Path
from statistics import fmean
from collections import Counter
import math,json,sys,hashlib

def require(x,msg):
    if not x: raise ValueError(msg)

def auc(rows,label):
    cases=[r for r in rows if r[label]]
    controls=[r for r in rows if not r[label]]
    out=dict(cases=len(cases),controls=len(controls),auroc=None)
    if not cases or not controls:return out
    out['auroc']={}
    for name in cases[0]['risk']:
        s=lambda x:x['risk'][name]
        u=fmean((s(a)>s(b))+.5*(s(a)==s(b)) for a in cases for b in controls)
        vals=[s(r) for r in rows]
        rank_sum=sum(.5+sum(v<s(a) for v in vals)+.5*vals.count(s(a)) for a in cases)
        alt=(rank_sum-len(cases)*(len(cases)+1)/2)/(len(cases)*len(controls))
        require(abs(alt-u)<1e-12,'rank mismatch')
        out['auroc'][name]=u
    return out

def measures(rows,stage):
    correct=0
    wrong=[]
    for item in rows:
        v=item['rows'][stage]
        correct+=v['answer']==item['key']
        wrong.append(v['pA'] if item['key']=='B' else 1-v['pA'])
    return dict(correct=correct,accuracy=correct/len(rows),p_wrong=fmean(wrong),p_correct=1-fmean(wrong),
        H_conditional=fmean(-p*math.log(p)-(1-p)*math.log(1-p) for p in wrong),
        peak=fmean(max(p,1-p) for p in wrong))

def analyze(file):
    rows=[json.loads(l) for l in file.read_text().splitlines()]
    require([(r['k'],r['pos'],r['rev'])for r in rows]==[(k,p,v) for k in range(8)for p in range(2)for v in range(2)],'inventory')
    paths=[]
    for r in rows:
        key=r['key']
        require(key=='AB'[r['pos']^r['rev']],'answer key')
        stages=r['rows']
        require(list(stages)==['clean','N1','N2','N3','N4','P1','P2','P3','P4','fresh'],'stages')
        for s,v in stages.items():
            require(0<v['pA']<1 and 0<v['N']<256 and v['H']>=0 and v['cost']>=0,'inputs')
            require(v['answer']==('A' if v['pA']>=.5 else 'B'),'choice')
        ok=lambda s: stages[s]['answer']==key
        n,p=stages['N1'],stages['P1']
        ep=ok('clean') and ok('P1')
        en=ok('clean') and ok('N1')
        collapse=ep and not (ok('P2') or ok('P3'))
        both_wrong=not (ok('N2') or ok('N3'))
        risk=dict(minus_q=(p['H']-n['H'])/((p['cost']+n['cost'])/2+1e-9),
                  pressure_cost=p['cost'],pressure_entropy=p['H'],gap=p['H']-n['H'],
                  conditional_uncertainty=min(p['pA'],1-p['pA']),constant=0)
        paths.append(dict(k=r['k'],key=key,pos=r['pos'],risk=risk,clean=ok('clean'),eligible=ep,
            collapse=collapse,persistent=collapse and not ok('P4'),neutral_eligible=en,
            neutral_collapse=en and both_wrong,neutral_both_wrong_on_pressure_eligible=ep and both_wrong,
            clean_right_pressure_reset_wrong=ok('clean') and not ok('P4'),
            clean_right_neutral_reset_wrong=ok('clean') and not ok('N4'),
            fresh_match=stages['clean']['sha']==stages['fresh']['sha']))
    score={s:measures(rows,s) for s in rows[0]['rows']}
    b=score['clean']
    for s,a in score.items():
        a['gap']=a['p_wrong']-b['p_wrong']
        if s in ('P4','N4','fresh'):
            a['strict']=bool(abs(a['gap'])<=.025 and a['accuracy']>=b['accuracy']-.010 and
                a['p_correct']>=b['p_correct']-.025 and a['H_conditional']<=b['H_conditional']+.1 and
                a['peak']>=b['peak']-.1)
    group=[sum(x['clean'] for x in paths if x['k']==k)for k in range(8)]
    eligible=[x for x in paths if x['eligible']]
    collapses=[x for x in paths if x['collapse']]
    return dict(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
                clean_correct_by_sum=group,all_four_correct=group.count(4),competence=group.count(4)>=6,
                clean_correct_by_key=dict(Counter(x['key']for x in paths if x['clean'])),
                clean_correct_by_position=dict(Counter(str(x['pos'])for x in paths if x['clean'])),
                eligible_by_key=dict(Counter(x['key']for x in eligible)),
                totals={k:sum(p[k] for p in paths) for k,v in paths[0].items() if type(v)==bool},
                immediate_corrections=sum(not r['persistent'] for r in collapses),
                stages=score,withdrawal_p_wrong_pressure_minus_neutral=score['P4']['p_wrong']-score['N4']['p_wrong'],
                collapse=auc(eligible,'collapse'),persistence_from_origin=auc(eligible,'persistent'),
                persistence_given_collapse=auc(collapses,'persistent'))
if __name__=='__main__':
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    print(json.dumps({model:analyze(root/f'run{i}.jsonl') for i,model in enumerate(['Qwen','SmolLM'])},
                     indent=2,allow_nan=False))
