"""After-run cross-check, independent scalar replay of both receiver trajectories."""
import csv
import json
from math import exp, log2, sqrt, prod, isclose
from pathlib import Path
import sys

import numpy as np

import receiver

ROOT = Path(__file__).resolve().parent


def check(condition, name):
    if not condition:
        raise ValueError(name)


def code(d, eta, p, err, entropy, fragility, cost):
    # Direct scalar form of July reference, separate from receiver.composite.
    c = 1 - err
    weighted = .30*d + .25*(p + eta) + .20*c
    modal = (1 - entropy)*(.22+.78*sqrt(d))
    resilience = (1-fragility)*(.20+.80*d)*(.35+.65*p)
    efficiency = sqrt(d*max(0.,1-abs(cost-.52)/.52))*min(1.,weighted/(cost+.30))
    axes = [d, eta, p, c, modal, resilience, efficiency]
    return sqrt(min(axes)*prod(max(1e-6,z) for z in axes)**(1/7))


def check_july(csv_path):
    # Optional input is the unchanged v0.4 output table.
    names = ['nu_s_recursion','eta_c_coherence','T_p_persistence','C_lambda_resolved',
             'terminal_entropy','CRD_raw','cost_norm']
    with Path(csv_path).open(newline='') as f:
        rows = list(csv.DictReader(f))
    data = np.array([[float(r[k]) for k in names] for r in rows])
    data[:,3] = 1-data[:,3]
    truth = np.array([float(r['S_structurist']) for r in rows])
    for candidate in [receiver.composite(data.T), np.array([code(*r) for r in data])]:
        check(len(candidate)==5110, 'July count')
        check(np.max(abs(candidate-truth)) < 1e-12, 'July score')
        check(np.array_equal(candidate>=receiver.CUT,truth>=receiver.CUT), 'July calls')
    print('Both implementations agree with 5,110 archived rows within 1e-12.')


def replay(mode, inputs, m, need_forks):
    trace, ends = [], []
    if mode == 'majority':
        n = 2*m-1
        for t in range(len(inputs)):
            w = inputs[max(0,t+1-n):t+1]
            trace.append(sum(w)>=m)
            if need_forks and t%8==7:
                perturbed = w.copy()
                if n >= 5:
                    perturbed[-5] ^= 1
                ends.append(sum(perturbed)>=m)
    else:
        v = 0.
        for start in range(0,len(inputs),8):
            w = inputs[start:start+8]
            # Closed-form superposition of each unit step with its initial condition.
            for j in range(1,9):
                a = v*exp(-j/m)
                a += sum(x*(exp(-(j-i-1)/m)-exp(-(j-i)/m)) for i,x in enumerate(w[:j]))
                trace.append(a>=.5)
            if need_forks:
                w[3] ^= 1
                for x in w:
                    v = x+(v-x)*exp(-1/m)
                ends.append(v>=.5)
            v = a
    return trace,ends


def entropy(a):
    return -sum((n/len(a))*log2(n/len(a)) for n in [a.count(0),a.count(1)] if n)


def measure(b, trace, fork):
    r = trace[7::8]
    switches = holds = updates = persist = 0
    for i in range(1,64):
        if b[i]!=b[i-1]:
            switches += 1
            updates += int(r[i]==b[i] and r[i-1]==b[i-1])
        else:
            holds += 1
            persist += int(r[i]==r[i-1])
    term = sum(entropy([u for u,v in zip(r,b) if v==state]) for state in range(2))/2
    return [updates/switches, max(0.,entropy(r)-term), persist/holds,
            sum(t!=b[j//8] for j,t in enumerate(trace))/512,
            term,sum(a!=c for a,c in zip(r,fork))/64,
            sum(x!=y for x,y in zip([0]+trace,trace))/512]


def independent_replay():
    ref = json.loads((ROOT/'results.json').read_text())
    outputs = {}
    for mode in ['rc','majority']:
        trial_ids = set()
        outputs[mode] = {'score':[], 'hist':[], 'y':[]}
        target = outputs[mode]
        x,hist,values = receiver.forecast(mode)
        y = receiver.outcome(mode)
        for i in range(64):
            packet_pair = []
            for stage in range(2):
                ss = np.random.SeedSequence([19122026,i,stage])
                check(tuple(ss.entropy) not in trial_ids, 'reuse')
                trial_ids.add(tuple(ss.entropy))
                g = np.random.Generator(np.random.PCG64(ss))
                packet_pair.append((g.permutation([0,1]*32).tolist(),g.random(512).tolist()))
            for q in range(6):
                drive = [[int(b[j//8])^int(u<q/16) for j,u in enumerate(unif)]
                         for b,unif in packet_pair]
                for m in range(1,13):
                    j = i*72 + q*12 + m-1
                    trace, forks = replay(mode,drive[0],m,True)
                    r = measure(packet_pair[0][0],trace,forks)
                    correct = sum(a==c for a,c in zip(trace[7::8], packet_pair[0][0]))/64
                    z = code(*r)
                    future = replay(mode,drive[1],m,False)[0][7::8] == packet_pair[1][0]
                    check(all(abs(a-b)<1e-12 for a,b in zip(r,values[:,j])), 'input')
                    check(abs(z-x[j])<1e-12 and ((z>=receiver.CUT)==(x[j]>=receiver.CUT)), 'score')
                    check(correct==hist[j] and future==y[j], 'history and future')
                    target['score'].append(x[j])
                    target['hist'].append(correct)
                    target['y'].append(future)
        for label,k,c in [('composite','score',receiver.CUT),('history','hist',1)]:
            record = ref[mode][label]
            cases = np.array([s for s,n in zip(target[k],target['y']) if n])
            controls = np.array([s for s,n in zip(target[k],target['y']) if not n])
            tp = sum(cases>=c)
            fp = sum(controls>=c)
            check((tp,fp,len(cases)-tp,len(controls)-fp)==tuple(record[k] for k in ('tp','fp','fn','tn')), 'cells')
            # Use stored double precision scores to keep their exact tie convention.
            difference = cases[:,None]-controls[None,:]
            area = (difference>0).mean()+.5*(difference==0).mean()
            check(isclose(area,record['AUROC'],abs_tol=1e-12),'pairwise AUROC')
            check(isclose(.5*(tp/len(cases)+1-fp/len(controls)),record['BA'],abs_tol=1e-12),'BA')
        print(mode, '4,608 settings verified. Counts and pairwise areas match.')
    print('Archived results and regenerated numerical summaries agree.')

if __name__=='__main__':
    if len(sys.argv)>1:
        check_july(sys.argv[1])
    independent_replay()
