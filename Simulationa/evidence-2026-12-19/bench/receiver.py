"""Frozen transfer experiment. Python 3.10+ and NumPy. No network access."""
import csv
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
CUT = 0.29867192887087274
TARGET = 0.9703635383850108
N = 64
GRID = 6 * 12
M = np.tile(np.arange(1, 13), N * 6)
P = np.tile(np.repeat(np.arange(6), 12), N) / 16
IDS = np.repeat(np.arange(N), GRID)


def packets(stage):
    targets, uniforms = [], []
    for i in range(N):
        rng = np.random.Generator(np.random.PCG64([19122026, i, stage]))
        targets.append(rng.permutation(np.arange(64) % 2))
        uniforms.append(rng.random(512))
    target = np.array(targets, dtype=bool)[IDS]
    drive = np.repeat(target, 8, axis=1) ^ (np.array(uniforms)[IDS] < P[:, None])
    return target, drive


def receive(mode, drive, m):
    """Compute trace and counterfactual symbol ends with one flipped tick per fork."""
    out = np.empty_like(drive)
    forks = np.empty_like(drive[:, 7::8])
    if mode == 'rc':
        a = np.exp(-1.0 / m)
        v = np.zeros(len(m))
        for t, u in enumerate(drive.T):
            v = a*v + (1-a)*u
            out[:, t] = v >= .5
            if t % 8 == 7:
                delta = 1 - 2 * drive[:, t-4].astype(int)
                forks[:, t//8] = (v + delta*(1-a)*a**4) >= .5
    elif mode == 'majority':
        acc = np.cumsum(drive, axis=1, dtype=np.int32)
        for j in np.unique(m):
            rows = m == j
            width = 2*j - 1
            c = acc[rows].copy()
            c[:, width:] -= acc[rows, :-width]
            out[rows] = c >= j
            delta = (1 - 2*drive[rows, 3::8].astype(int)) * (width >= 5)
            forks[rows] = (c[:, 7::8]+delta) >= j
    else:
        raise ValueError(mode)
    return out, forks


def h(x):
    def term(t):
        return -t*np.log2(np.where(t > 0, t, 1.))
    return term(x)+term(1-x)


def inputs(target, out, forks):
    r = out[:, 7::8]
    if not np.all(target.sum(axis=1)==32):
        raise ValueError('balance')
    edge = target[:, 1:] != target[:, :-1]
    changed = r[:, 1:] != r[:, :-1]
    if not (np.all(edge.any(axis=1)) and np.all((~edge).any(axis=1))):
        raise ValueError('unobservable preamble')
    dynamic = (edge & changed & (r[:, 1:]==target[:, 1:])).sum(1)/edge.sum(1)
    persistence = (~edge & ~changed).sum(1)/(~edge).sum(1)
    terminal = (h((r & target).sum(1)/32) + h((r & ~target).sum(1)/32))/2
    coherence = np.clip(h(r.mean(1))-terminal, 0, 1)
    contradiction = (out != np.repeat(target, 8, axis=1)).mean(1)
    crd = (r != forks).mean(1)
    cost = ((out[:, 1:] != out[:, :-1]).sum(1) + out[:, 0])/512
    return np.stack([dynamic, coherence, persistence, contradiction, terminal, crd, cost])


def composite(values):
    """July v0.4 reference generator transformations using observed bounded inputs."""
    if not np.all((values >= 0) & (values <= 1)):
        raise ValueError('measurement range')
    d, eta, p, contradiction, terminal, crd, cost = values
    resolved = 1-contradiction
    modal = (1-terminal)*(.22+.78*np.sqrt(d))
    resilience = (1-crd)*(.20+.80*d)*(.35+.65*p)
    viability = np.clip(1-abs(cost-.52)/.52, 0, 1)
    support = np.clip(.30*d+.25*p+.25*eta+.20*resolved, 0, 1)
    efficiency = np.sqrt(d)*np.sqrt(viability)*np.clip(support/(.30+cost), 0, 1)
    axes = np.array([d, eta, p, resolved, modal, resilience, efficiency])
    geo = np.exp(np.log(axes.clip(1e-6, 1)).mean(axis=0))
    return np.sqrt(axes.min(axis=0)*geo)


def forecast(mode):
    target, drive = packets(0)
    out, forks = receive(mode, drive, M)
    history = (out[:, 7::8]==target).mean(1)
    values = inputs(target, out, forks)
    score = composite(values)
    return score, history, values


def outcome(mode):
    target, drive = packets(1)
    out, _ = receive(mode, drive, M)
    return np.all(target==out[:, 7::8], axis=1)


def auc(x, y):
    neg = np.sort(x[~y])
    lower = np.searchsorted(neg, x[y], side='left')
    upper = np.searchsorted(neg, x[y], side='right')
    return float((lower + upper).mean()/(2*len(neg)))


def counts(flag, y):
    cells = np.array([flag & y, flag & ~y, ~flag & y, ~flag & ~y])
    return cells.reshape(4, N, GRID).sum(2).T


def ba(c):
    tp, fp, fn, tn = c.T
    return (tp/(tp+fn)+tn/(tn+fp))/2


def summary(x, f, y):
    c = counts(f, y).sum(axis=0)
    tp, fp, fn, tn = c
    return dict(zip(['tp','fp','fn','tn'], map(int,c)), sensitivity=float(tp/(tp+fn)),
                specificity=float(tn/(tn+fp)), BA=float(ba(c)), AUROC=auc(x, y))


def bands(x, b, y):
    rng = np.random.Generator(np.random.PCG64(19122027))
    draws = rng.integers(0, N, (4000, N))
    c, d = [counts(v, y)[draws].sum(1) for v in (x, b)]
    keep = ((c[:,0]+c[:,2]) > 0) & ((c[:,1]+c[:,3]) > 0)
    a, h0 = ba(c[keep]), ba(d[keep])
    def pct(t):
        return np.quantile(t, [.00625, .99375]).tolist() if len(t) else None
    return dict(degenerate=int((~keep).sum()), BA=pct(a), advantage=pct(a-h0))


def evaluate(mode, dst):
    x, hist, vals = forecast(mode)
    flag, base = x>=CUT, hist==1
    y = outcome(mode)
    if y.all() or (~y).all():
        raise ValueError('one class')
    if dst:
        with (dst/f'{mode}.csv').open('w', newline='') as file:
            write = csv.writer(file, lineterminator='\n').writerow
            write('id,m,p,dynamic,coherence,persistence,contradiction,terminal,crd,cost,composite,history,future'.split(','))
            for row in zip(IDS, M, P, *vals, x, hist, y.astype(int)):
                write(row)
    candidate = summary(x,flag,y)
    history = summary(hist,base,y)
    pos = np.ones_like(y)
    return dict(n=len(y), positives=int(y.sum()), composite=candidate, history=history,
                constant=summary(pos.astype(float),pos,y), intervals=bands(flag,base,y),
                advantage=candidate['BA']-history['BA'],
                target_met=candidate['BA']>=TARGET and candidate['BA']>history['BA'])


def main():
    for line in (ROOT/'preflight.sha256').read_text().splitlines():
        digest, name = line.split()
        if sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('local protocol or executable changed')
    dst = Path(sys.argv[1]) if len(sys.argv)>1 else None
    if dst:
        dst.mkdir(exist_ok=False)
    data = {s:evaluate(s,dst) for s in ['rc','majority']}
    data['transfer_target_met'] = all(d['target_met'] for d in data.values())
    data['cutoff'] = CUT
    data['historical_BA'] = TARGET
    data['scope'] = 'Two new simulated receivers. No calibration, field observations or universal claim.'
    result = json.dumps(data, indent=2, allow_nan=False)+'\n'
    if dst:
        (dst/'results.json').write_text(result)
    print(result, end='')


if __name__ == '__main__':
    main()
