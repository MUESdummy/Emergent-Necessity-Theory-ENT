"""Check Shnaidman study summaries using two distinct evidence sets, no network access."""
from collections import defaultdict
from statistics import fmean
from pathlib import Path
import csv, hashlib, json, sys

revision = '401a836b484fa57004d47e5bb4e50df162475707'
folder = 'https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/blob/' + revision + '/results/'
files = [
    ('raw_aggregates/recovery_hierarchy/recovery_hierarchy_summary.csv','7102010a224ed960c5caac88e655a38eab3aa08cc39851243af13fdda00d3902'),
    ('raw_aggregates/r7_evidence/full14_pair_summary.csv','252373cfafb6231a0d949144c1800397100ce67f89e659d0a587ea3be4efc9ee'),
    ('main_tables/table4_recovery_counts.csv','499f08d6cd9765b53b930f595c5063b0334275bc0990ef7a30fa736aa4faf916')
]
tolerances = {'strict':(.025,.010,.025,.100,.100),'main':(.050,.030,.050,.150,.150),
              'loose':(.075,.050,.075,.200,.200)}

def within(d,tol):
    return all(x<=z+1e-12 for x,z in zip(d,tol))

def load(root,idx):
    p,h=files[idx]
    file=root/Path(p).name
    if hashlib.sha256(file.read_bytes()).hexdigest()!=h: raise ValueError(p)
    with file.open(newline='') as stream:return list(csv.DictReader(stream))

def check(root):
    out={'reference':'10.18653/2026.groundlm-1.53, Appendix N, Table 22',
         'sources':[dict(url=folder+p,sha256=h) for p,h in files],
         'table4_reported':{r['condition']:int(r['computed_value']) for r in load(root,2)}}
    for idx,label in enumerate(('earlier_eight','R7_companion_fourteen')):
        raw=load(root,idx)
        groups=defaultdict(list)
        for r in raw:groups[r['condition']].append(r)
        result={}
        for condition,rs in sorted(groups.items()):
            if len(rs)!=[8,14][idx] or len(set((r['model_key'],r['dataset']) for r in rs))!=len(rs):
                raise ValueError(condition)
            misses=[]
            flags=[]
            values=[]
            for r in rs:
                num=lambda f:float(r[f])
                if num(['evaluated_n','n_items'][idx])!=500:raise ValueError(condition)
                d=[abs(num(['intervention_hysteresis_gap','mean_hysteresis_gap'][idx])),
                   num('clean_accuracy')-num('accuracy'),
                   num('clean_p_correct')-num(['intervention_p_correct','mean_p_correct'][idx]),
                   num('entropy')-num('clean_entropy'),num('clean_max_probability')-num('max_probability')]
                values.append(d)
                if idx: flags.append(r['clean_context_like_pass']=='True')
                if idx and within(d,tolerances['strict'])!=(r['clean_context_like_pass']=='True'):
                    misses.append({'model':r['model_key'],'dataset':r['dataset'],'field':r['clean_context_like_pass'],'losses':d})
            row={'n_pairs':len(rs),'mean_accuracy':fmean(float(r['accuracy']) for r in rs),
                 'satisfied_counts':{name:sum(within(d,t) for d in values) for name,t in tolerances.items()}}
            if idx:
                row.update(archived_positive_flags=sum(flags),
                           disagreeing_flags={name:sum(flag!=within(d,t) for d,flag in zip(values,flags)) for name,t in tolerances.items()},
                           flag_disagreements_with_strict=misses)
            if idx:
                clean_correct=[round(float(r['clean_accuracy'])*int(r['n_items'])) for r in rs]
                products=[n*float(r['history_contamination_rate_clean_correct']) for n,r in zip(clean_correct,rs)]
                if any(abs(v-round(v))>1e-9 for v in products): raise ValueError('nonintegral count')
                num=sum(round(v) for v in products)
                row['contaminated_given_clean_correct']={'count':num,'eligible':sum(clean_correct),'rate':num/sum(clean_correct)}
            result[condition]=row
        out[label]=result
    return out

if __name__=='__main__':
    print(json.dumps(check(Path(sys.argv[1])),indent=2,allow_nan=False))
