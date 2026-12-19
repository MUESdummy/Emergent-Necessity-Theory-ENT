"""Recheck the 900 supplemental rows with the original generator and pairwise comparisons."""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
if not __debug__:
    raise RuntimeError('Run without -O to enable all checks.')
d=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(d/'replay'))
import run
m = json.loads((d/'replay/summary.json').read_text())
r = pd.read_csv(d/'comparison/ranking.csv').set_index(['seed','group'],verify_integrity=True)
assert len(r)==900
def pairs(x, y):
    a, b = x[y], x[~y]
    return ((a[:,None]>b).mean()+.5*(a[:,None]==b).mean())
checks=0
for seed in range(8455,8555):
    df=run.augmented(run.generate(seed),m['weight_intercept_then_axes'])
    t=df[(df.split=='blind_test') & (df.is_trap==0) & ((df.control_param-df.family_threshold).abs()<=.075)]
    for name,b in [('combined',t),*t.groupby('suite')]:
        row=r.loc[(seed,name)]
        y=b.label.to_numpy()==1
        assert len(y)==row.n and y.sum()==row.positives
        outcomes={}
        for key in ('S_structurist','order_param','S_geo','linear'):
            x=b[key].to_numpy()
            p=x>=m['cutoffs'][key]
            outcomes[key]=p==y
            assert abs(run.calc(y,p)-row[key+'_BA'])<1e-14 and abs(pairs(x,y)-row[key+'_AUROC'])<1e-14
        c,o=outcomes['S_structurist'],outcomes['order_param']
        assert (c&~o).sum()==row.corrected_by_composite and (o&~c).sum()==row.introduced_by_composite
        assert abs(run.calc(y,b.order_param.to_numpy()>=.52)-row.order_midpoint_BA)<1e-14
        checks+=1
print('All',checks,'rows match. Recomputed 3,600 rank areas using explicit pairs, 4,500 balanced accuracies and both reclassification counts.')
