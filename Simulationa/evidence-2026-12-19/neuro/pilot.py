"""EEG transfer of an archived raw score. No imputation or synthetic fallback."""
import argparse, json, math, re, statistics
from collections import Counter
from pathlib import Path
import numpy as np
from nilearn.connectome import ConnectivityMeasure
from scipy.signal import welch
from scipy.special import entr
from scipy.stats import rankdata
from get_data import check, hashfile, windows, read_tsv, expected, sources

def header(b):
    d=int(b[252:256])
    def cols(pos,width,fn=float):
        return [fn(b[256+pos*d+i*width:256+pos*d+(i+1)*width].strip()) for i in range(d)]
    names=cols(0,16,lambda x:x.decode())
    size=cols(216,8,int)
    low,high,dmin,dmax=(np.array(cols(off,8)) for off in (104,112,120,128))
    check(len(names)==len(set(names)) and np.all(dmin<dmax),"invalid EDF")
    def decode(buf,channels):
        rec=np.frombuffer(buf,dtype="<i2").reshape(-1,sum(size))
        signals=[]
        for label in channels:
            i=names.index(label)
            z=rec[:,sum(size[:i]):sum(size[:i+1])].flatten().astype(float)
            signals.append(low[i]+(z-dmin[i])*(high[i]-low[i])/(dmax[i]-dmin[i]))
        return np.stack(signals,axis=1)
    return names,size,decode

def sleep(cache,record):
    p=(cache/(record+"E0-PSG.edf")).read_bytes()
    hyp,=[cache/n for n in expected() if n.startswith(record) and "Hypnogram" in n]
    h=hyp.read_bytes()
    check(h[168:184]==p[168:184] and int(h[184:192])==512,"misaligned")
    count=int(p[236:244])
    names,size,decode=header(p)
    channels=["EEG Fpz-Cz","EEG Pz-Oz"]
    check(float(p[244:252])==30 and int(p[184:192])==2048 and names[:2]==channels and size[:2]==[3000]*2,"PSG format")
    data=decode(p[2048:],channels).reshape(count,3000,2)
    labels=[]
    for line in h[512:].split(b"\0"):
        if not line or line==b"+0\x14\x14":continue
        match=re.fullmatch(rb"\+(\d+)\x15(\d+)\x14(Sleep stage [WR1234?]|Movement time)\x14",line)
        check(match is not None,"annotation")
        start,dur,tag=match.groups()
        check(int(start)==30*len(labels) and int(dur)%30==0,"gap")
        labels.extend([tag.decode().split()[-1]]*(int(dur)//30))
    check(len(labels)>=count and all(t=="?" for t in labels[count:]),"alignment")
    return channels,100,[(i*30,labels[i],b) for i,b in enumerate(data)]

def operating_room(cache,n):
    h=(cache/(n+"head")).read_bytes()
    names,size,decode=header(h)
    channels=[r['name'] for r in read_tsv(cache/(n+'channels.tsv')) if r['type']=='EEG' and r['status']=='good']
    check(len(channels)>=2 and float(h[244:252])==.4 and len(h)==int(h[184:192])==18176,"EDF header")
    check(sum(size)==27612 and size[-1]==12 and all(size[names.index(c)]==400 for c in channels),"EDF samples")
    blocks=[]
    for label,k in windows(cache/(n+'events.tsv')):
        b=(cache/(n+label)).read_bytes()
        check(len(b)==75*55224,"range")
        for i in range(75):
            time=float(b[(i+1)*55224-24:(i+1)*55224].split(b"\x14")[0])
            check(abs(time-.4*(k+i))<1e-6,"EDF clock")
        blocks.append((round(k*.4,1),label,decode(b,channels)))
    return channels,1000,blocks

def tau(R):
    check(np.isfinite(R).all() and np.allclose(np.diag(R),1,rtol=0,atol=1e-12),"bad correlation")
    p=np.abs(R).mean(axis=0)
    value=-np.sum(p*np.log(p/(np.ones_like(p)/len(p))))
    check(value<=1e-12,"sign")
    if len(p)==2:
        r=abs(R[0,1])
        check(abs(value+(1+r)*np.log1p(r))<1e-12,"two-channel identity")
    return float(value)

def pe(x):
    ranks=np.argsort(np.lib.stride_tricks.sliding_window_view(x,3),axis=1,kind="stable")
    counts=np.bincount(3*ranks[:,0]+ranks[:,1])
    return float(entr(counts/counts.sum()).sum()/np.log(6))

def complexity(x,fs):
    freq,p=welch(x,fs=fs,window="hann",nperseg=2*fs,noverlap=fs,axis=0)
    p=p[(freq>=.5)&(freq<=40)]
    check((p.sum(axis=0)>0).all(),"no spectral power")
    spectral=entr(p/p.sum(axis=0)).sum(axis=0).mean()/np.log(len(p))
    return float(spectral),statistics.fmean(pe(a) for a in x.T)

def compare(y,scores):
    n=int(y.sum())
    m=len(y)-n
    check(min(m,n)>0,"missing class")
    def auc(s):
        return float((rankdata(s)[y].sum()-n*(n+1)/2)/(m*n))
    flag=scores[:,0]>=.5
    return dict(positive=n,negative=m,TP=int(flag[y].sum()),FP=int(flag[~y].sum()),
                balanced_accuracy=float((flag[y].mean()+(~flag[~y]).mean())*.5),
                rank_AUC=dict(zip(["tau","first100_tau","spectral","permutation"],map(auc,scores.T))))

def evaluate(channels,fs,blocks):
    valid=[(t,a,x) for t,a,x in blocks if a in ("W","1","2","3","4","R","baseline","loc")]
    clean=[(t,a,x) for t,a,x in valid if np.isfinite(x).all() and (np.ptp(x,axis=0)>0).all()]
    r=ConnectivityMeasure(kind="correlation")
    def raw(length):
        indices=[i for i,(_,_,x) in enumerate(clean) if (np.ptp(x[:length],axis=0)>0).all()]
        scores=np.full(len(clean),np.nan)
        scores[indices]=[tau(R) for R in r.fit_transform([clean[i][-1][:length] for i in indices])]
        return scores
    signals=np.array([complexity(x,fs) for _,_,x in clean])
    full=raw(None)
    short=raw(100)
    check(np.isfinite(full).all() and np.isfinite(signals).all(),"invalid score")
    score=np.column_stack((full,short,signals))
    labs=np.array([a for _,a,_ in clean])
    y=np.isin(labs,['W','baseline'])
    out=dict(channels=channels,sampling_Hz=fs,recorded=dict(Counter(a for t,a,x in blocks)),
             omitted_annotations=len(blocks)-len(valid),invalid_blocks=len(valid)-len(clean),
             invalid_first100=int(np.isnan(short).sum()),tau_range=[float(full.min()),float(full.max())],
             first100_above=int((short>=.5).sum()),primary=compare(y,score))
    if fs==100:
        sel=np.isin(labs,['W','3','4'])
        out['secondary_W_vs_34']=compare(y[sel],score[sel])
    else:
        out['event_blocks']=[dict(seconds=t,tag=tag,tau=float(row[0]),first100_tau=float(row[1]),
                                   spectral=float(row[2]),permutation=float(row[3]))
                             for (t,tag,_),row in zip(clean,score)]
    return out

def main(cache):
    for n,_,_ in sources(cache):
        check(hashfile(cache/n)==expected()[n],n)
    out={r:evaluate(*sleep(cache,r)) for r in ("SC4001","SC4011")}
    for r in ("02","03"):
        out["sub-"+r]=evaluate(*operating_room(cache,r))
    print(json.dumps(out,indent=2,allow_nan=False))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument('cache',type=Path)
    main(p.parse_args().cache)
