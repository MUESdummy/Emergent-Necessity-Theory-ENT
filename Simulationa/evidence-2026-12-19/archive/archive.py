"""Audit archived v0.1-0.3 rows. Never estimates prospective performance."""
import zipfile,glob,hashlib,io
import pandas as pd
import numpy as np
from pathlib import Path
A=['recursion','coherence_eff','persistence','contradiction_resolved','modal_tightness','resilience','syntactic_efficiency']
names=['v01','v02_six','v02_five','v03']
axes=[['recursion','coherence','persistence','contradiction_inv','modal_tightness','resilience','cost_efficiency'],A,['nu_s','eta_c','T_p','C_supp','M_tight','R_pert','E_eff'],A]
header=['archive','subset','suite','N','positive','negative','traps','TP','TN','trap_FP','BA']
records=[]
def tally(name,split,s,d):
    x=d[A].to_numpy()
    assert np.isfinite(x).all() and x.min()>=0 and x.max()<=1
    gate=x.min(1)
    geo=np.maximum(x,1e-6).prod(1)**(1/7)
    score=np.sqrt(gate*geo)
    y=d.label.to_numpy()==1
    pred=score>=0.29867192887087274
    t=d.trap.to_numpy()==1
    ba=(pred[y].mean()+(~pred[~y]).mean())/2 if y.any() and (~y).any() else None
    records.append([name,split,s,len(d),y.sum(),(~y).sum(),t.sum(),(pred&y).sum(),(~pred&~y).sum(),(t&pred).sum(),ba])
def main():
    allrows=[]
    for i,f in enumerate(sorted(glob.glob('ent_bench*.zip'))):
        z=zipfile.ZipFile(f)
        data=z.read(next(x for x in z.namelist() if x.endswith('_raw_results.csv')))
        print(names[i],hashlib.sha256(data).hexdigest())
        d=pd.read_csv(io.BytesIO(data),keep_default_na=False,float_precision='round_trip')
        if i==0:
            d['trap']=(d.variant=='trap').astype(int)
            d['label']=d.label_emergent
        d.rename(columns=dict(zip(axes[i],A)),inplace=True)
        if i<3: d['split']='archive'
        d['archive']=names[i]
        allrows.append(d[['archive','suite','label','trap','split']+A])
    r=pd.concat(allrows,ignore_index=True)
    r.to_csv('rows.csv.gz',index=False)
def recount():
    rows=pd.read_csv(Path(__file__).with_name('rows.csv.gz'),float_precision='round_trip')
    for name,d in rows.groupby('archive',sort=False):
        for desc,x in [('all',d),('designated test',d[d.split=='blind_test'])]:
            if x.empty: continue
            for s,df in [('all',x),*list(x.groupby('suite'))]:tally(name,desc,s,df)
    return pd.DataFrame(records,columns=header).to_csv(index=False,float_format='%.8f')
if __name__=='__main__':
    if not Path(__file__).with_name('rows.csv.gz').exists(): main()
    print(recount(),end='')
