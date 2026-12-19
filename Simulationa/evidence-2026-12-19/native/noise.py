"""Read the projection summaries. Recalculate the two documented perturbation schedules."""
import csv
import sys
import numpy as np
from original import CODES, ZipFile, unique


def auc(s, y):
    neg = np.sort(s[~y])
    low = np.searchsorted(neg, s[y], side='left')
    high = np.searchsorted(neg, s[y], side='right')
    return ((high+low)/2).mean()/len(neg)


def noise(files):
    axes = ['recursion','coherence_eff','persistence','contradiction_resolved',
            'modal_tightness','resilience','syntactic_efficiency']
    for i in (1,2,3):
        with ZipFile(files[i]) as z:
            data, _ = unique(z,'_raw_results.csv')
            table, _ = unique(z, 'stress_summary.csv' if i==1 else 'projection_noise_summary.csv')
        expected = {(float(r.get('level',r.get('sigma'))),r['metric']):float(r['mean'])
                    for r in table if r['metric'] in ['S_gate','S_geo'] and r.get('suite','OVERALL')=='OVERALL'
                    and r.get('stress')!='axis_quantization'}
        if i!=2:
            x = np.array([[float(r[k]) for k in axes] for r in data])
            y = np.array([r['label']=='1' for r in data])
            rng = np.random.default_rng(202602 if i==1 else 4203)
        for sigma in sorted(set(k[0] for k in expected)):
            sim = []
            if i!=2:
                for _ in range(50):
                    a = (x + rng.normal(0,sigma,x.shape)).clip(0,1)
                    sim.append([auc(a.min(1),y),auc(np.exp(np.log(a+1e-6).mean(1)),y)])
            for j,key in enumerate(['S_gate','S_geo']):
                value = expected[sigma,key]
                replay = float(np.mean(sim,axis=0)[j]) if sim else ''
                yield (CODES[i],key,sigma,value,replay,abs(replay-value) if sim else '')


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['archive','score','sigma','archived_AUROC','replay_AUROC','difference_abs'])
    w.writerows(noise(sys.argv[1:]))
