"""Descriptive follow-up. Run after run.py NEW_DIRECTORY --repeat."""
from pathlib import Path
import sys, json
import numpy as np
import generator as g
D=g.df
full="S_structurist"
test=D[D.split=="blind_test"]
runs=json.loads((Path(sys.argv[1])/'audit.json').read_text())['by_seed']
assert len(runs)==50
x=test[full]
def rate(a,b):
    return float(np.mean(a>b)+0.5*np.mean(a==b))
def auc(d):
    a=d.loc[d.label==1,full].to_numpy()
    b=d.loc[d.label==0,full].to_numpy()
    return rate(a[:,None],b[None,:])
held=[]
for s,sg in D.groupby('suite'):
    for f,t in sg.groupby('family'):
        train=sg[sg.family!=f]
        if min(train.label.nunique(),t.label.nunique())==2:
            cut=g.best_threshold(train.label,train[full])[0]
            held.append(dict(suite=s,family=f,cutoff=cut,ba=g.balanced_acc(t.label,t[full]>=cut)))
out=dict(order_r_all=D[full].corr(D.order_param),order_r_test=x.corr(test.order_param),
         label_r_test=x.corr(test.label),test_auc=auc(test),all_auc=auc(D),
         family_mean_ba=float(np.mean([v['ba'] for v in held])),two_class_family_folds=held,
         wins_out_of_50={k:sum(r[full]['ba']>r[k]['ba'] for r in runs) for k in runs[0] if k!=full},
         wins_against_best_single=sum(r[full]['ba']>max(r[k]['ba'] for k in g.axes_cols) for r in runs))
print(json.dumps(out,indent=1,allow_nan=False))
