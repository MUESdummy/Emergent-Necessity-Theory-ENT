"""Replay and challenge ENT-Bench v0.4. Reads no model files or network."""
import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd
import generator as gen

def require(ok, key):
    if not ok: raise ValueError(key)

def generate(seed):
    rng=np.random.default_rng(seed)
    rows=[]
    for suite,spec in gen.suite_specs.items():
        for family,thr in spec["families"].items():
            for _ in range(spec["n_per_family"]):
                rows.append(gen.simulate_row(suite,family,thr,len(rows),None,rng))
        for trap in spec['traps']:
            thr=float(np.median(list(spec['families'].values())))
            for _ in range(28):
                rows.append(gen.simulate_row(suite,trap,thr,len(rows),trap,rng))
    return pd.DataFrame(rows)

def augmented(d,weights):
    d=d.copy()
    d['linear']=np.column_stack([np.ones(len(d)),d[gen.axes_cols].to_numpy()])@weights
    return d

def calc(y,p):
    return float((p[y].mean()+(~p[~y]).mean())/2)

def evaluate(d,seed,cuts):
    b=d[d.split=='blind_test']
    y=b.label.to_numpy()==1
    trap=b.is_trap.to_numpy()==1
    noise=np.random.default_rng(993000+seed)
    z=y.copy()
    for s in sorted(b.suite.unique()):
        k=b.suite.to_numpy()==s
        z[k]=noise.permutation(y[k])
    res={}
    for col,h in cuts.items():
        p=b[col].to_numpy()>=h
        res[col]=dict(ba=calc(y,p),trap_fp=int(p[trap].sum()),ordinary_ba=calc(y[~trap],p[~trap]),permuted_ba=calc(z,p))
    return res

def check(out,extra):
    d=gen.df
    csv=d.to_csv(index=False).encode()
    digest=hashlib.sha256(csv).hexdigest()
    require(digest=='e8c78c3e2e03e0a40cd8cb34081723661c09f95e571176eb8cc2c151d74c4f10','historical rows differ, check pinned environment')
    require(((d.label==1)==((d.control_param>=d.family_threshold)&(d.is_trap==0))).all(),'construction')
    cal=d[d.split=='calibration']
    weights=np.linalg.lstsq(np.column_stack([np.ones(len(cal)),cal[gen.axes_cols].to_numpy()]),cal.label.to_numpy(),rcond=None)[0]
    cal=augmented(cal,weights)
    cuts={c:gen.best_threshold(cal.label,cal[c])[0] for c in gen.metric_cols+gen.axes_cols+['linear']}
    key='S_structurist'
    exact=cuts[key]
    require(abs(exact-0.29867192887087274)<1e-12,'archived cutoff')
    b=d[d.split=='blind_test']
    helper=.55*b.S_gate+.45*np.exp(np.log(b[gen.axes_cols]+1e-6).mean(axis=1)).clip(0,1)
    changed=int(((helper>=exact)!=(b[key]>=exact)).sum())
    require(changed==15,'helper mismatch')
    held={}
    for s in sorted(d.suite.unique()):
        f=d.suite==s
        h=gen.best_threshold(d.label[~f],d[key][~f])[0]
        held[s]=calc(d.label[f].to_numpy()==1,d[key][f].to_numpy()>=h)
    design=dict(cutoffs=cuts,helper_changed_calls=changed,weight_intercept_then_axes=weights.tolist(),
                split_counts=d.split.value_counts().to_dict(),original_sha256=digest,
                held_suite_ba=held,mean_held_suite_ba=float(np.mean(list(held.values()))),
                original=evaluate(augmented(d,weights),8404,cuts))
    if extra:
        runs=[evaluate(augmented(generate(seed),weights),seed,cuts) for seed in range(8405,8455)]
        def summarize(arr):
            return {name:float(fn(arr)) for name,fn in [('mean',np.mean),('min',np.min),('max',np.max)]}
        design['additional_seeds']={}
        for name in cuts:
            ent={col:summarize([r[name][col] for r in runs]) for col in runs[0][name]}
            ent['structurist_minus_this_ba']=summarize([r[key]['ba']-r[name]['ba'] for r in runs])
            design['additional_seeds'][name]=ent
        design['seeds']=list(range(8405,8455))
        design['by_seed']=runs
    out.mkdir(exist_ok=False)
    (out/'rows.csv').write_bytes(csv)
    (out/'audit.json').write_text(json.dumps(design,allow_nan=False,indent=1)+'\n')
    design.pop('by_seed',None)
    print(json.dumps(design,allow_nan=False,indent=1))
if __name__=='__main__':
    check(pathlib.Path(sys.argv[1]),'--repeat' in sys.argv[2:])
