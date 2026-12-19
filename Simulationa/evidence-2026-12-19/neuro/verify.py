"""Second computations use the same source reader. No outcome-based fitting."""
import json, argparse
from pathlib import Path
import numpy as np
from sklearn.covariance import ledoit_wolf
from get_data import check, sources, expected, hashfile, HERE
from pilot import sleep, operating_room

def second_tau(x):
    z=(x-x.mean(axis=0))/x.std(axis=0)
    cov,_=ledoit_wolf(z)
    scale=np.sqrt(np.diag(cov))
    r=cov/np.outer(scale,scale)
    np.fill_diagonal(r,1)
    if len(r)==2:
        a=abs(r[0,1])
        return -(1+a)*np.log1p(a)
    sums=np.abs(r).sum(axis=0)
    return -(sums@np.log(sums))/len(sums)

def second_entropy(x,fs):
    # Welch spectrum by direct windowing. Constant factors cancel.
    v=np.lib.stride_tricks.sliding_window_view(x,2*fs,axis=0)[::fs]
    v=(v-v.mean(axis=2,keepdims=True))*np.hanning(2*fs+1)[:-1]
    p=(abs(np.fft.rfft(v,axis=2)[:,:,1:81])**2).sum(axis=0)
    p=p/p.sum(axis=1,keepdims=True)
    se=(-p*np.log(p)).sum(axis=1).mean()/np.log(80)
    # Patterns via the three pairwise comparisons. Strict > retains stable ties.
    a,b,c=x[:-2],x[1:-1],x[2:]
    order=4*(a>b)+2*(a>c)+(b>c)
    counts=np.stack([(order==i).sum(axis=0) for i in [0,1,3,4,6,7]])
    check(np.all(counts.sum(axis=0)==len(order)),"pattern coding")
    q=counts/len(order)
    pe=-(q*np.log(np.where(q==0,1,q))).sum(axis=0).mean()/np.log(6)
    return se,pe

def pair_auc(x,y):
    pos=x[y,None]
    neg=x[~y]
    return float(((pos>neg).sum()+.5*(pos==neg).sum())/(len(pos)*len(neg)))

def main(d):
    for n,_,_ in sources(d):
        check(hashfile(d/n)==expected()[n],n)
    for p in ['plan.sha256','sensitivity.sha256']:
        for r in (HERE/p).read_text().splitlines():
            h,n=r.split()
            check(hashfile(HERE/n)==h,n)
    results=json.loads((HERE/"results.json").read_text())
    record={}
    for id,ref in results.items():
        eeg=id.startswith('SC')
        _,fs,blocks=sleep(d,id) if eeg else operating_room(d,id[-2:])
        data=np.array([(second_tau(x),second_tau(x[:100]),*second_entropy(x,fs)) for _,_,x in blocks])
        y=np.array([l in ('W','baseline') for _,l,_ in blocks])
        check(np.all(data[:,:2]<.5) and ref['primary']['TP']==ref['primary']['FP']==0,"fixed predictions")
        check(np.allclose([data[:,0].min(),data[:,0].max()],ref["tau_range"],rtol=0,atol=1e-9),"range")
        keys=['tau','first100_tau','spectral','permutation']
        def auc(ix):
            return {key:pair_auc(x,y[ix]) for key,x in zip(keys,data[ix].T)}
        masks={'primary':np.ones(len(y),bool)}
        if eeg:
            masks['secondary_W_vs_34']=np.array([l in ('W','3','4') for _,l,_ in blocks])
        for label,mask in masks.items():
            check(all(abs(ref[label]['rank_AUC'][k]-v)<1e-10 for k,v in auc(mask).items()),"rank check "+id+' '+label)
        if eeg:
            first,last=np.flatnonzero(~y)[[0,-1]]
            include=(np.arange(len(y))>=first-60)&(np.arange(len(y))<=last+60)
            record[id]=dict(wake=int(y[include].sum()),sleep=int((~y)[include].sum()),auc=auc(include))
        else:
            for vals,b in zip(data,ref["event_blocks"]):
                check(np.allclose(vals,[b[k] for k in keys],rtol=0,atol=1e-9),"block entropy")
    print(json.dumps({"matched_primary_and_secondary":True,"exploratory_shorter_wake":record},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('cache',type=Path)
    main(p.parse_args().cache)
