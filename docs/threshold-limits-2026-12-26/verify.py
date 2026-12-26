"""Numerical checks for ENT-MI-2026-12-26. Python 3.10+ and NumPy.
Run python verify.py. Use --export to regenerate the machine-readable record.
No observations, network calls, quantum software, or fitted cutoffs are used.
"""
import argparse
import itertools as it
import json
import math as m
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CUTS = (0.6, 1.5, 1.8)


def require(ok, note):
    if not ok:
        raise AssertionError(note)


def close(x, y, tol=2e-10):
    require(m.isclose(x, y, abs_tol=tol, rel_tol=tol), (x, y))


def entropy(prob):
    return -m.fsum(x * m.log2(x) for x in prob if x > 0)


def pair(r):
    return 1 - entropy(((1-r)/2, (1+r)/2))


def tau(s, h):
    if h <= 0:
        raise ValueError("positive joint entropy required")
    return s/h-1


def mixed(n, p):
    # One selector per vector. Either all sites share one bit or all are iid.
    b = (1-p)*2.0**(-n)
    a = b + p/2
    h = entropy([a, a]) - ((1-p)-2*b)*m.log2(b) if b else 1.
    i = pair(p)
    s = n*(n-1)*i
    return h, i, s, tau(s, h)


def direct(bits, prob):
    """Independent enumeration, Kullback-Leibler form of the pair information."""
    close(m.fsum(prob), 1)
    require(min(prob) >= 0, "negative mass")
    n = bits.shape[1]
    acts = [np.stack([1-b, b]) for b in bits.T]
    infos = []
    for u, v in it.permutations(acts, 2):
        joint = (u*prob) @ v.T
        product = np.outer(u @ prob, v @ prob)
        keep = joint > 0
        infos.append(float(np.sum(joint[keep]*np.log2(joint[keep]/product[keep]))))
    h = entropy(prob)
    s = m.fsum(infos)
    i = s/(n*(n-1))
    require(h <= sum(entropy(u @ prob) for u in acts)-(n-1)*i+1e-10, "star bound")
    return h, i, s, tau(s, h)


def bisect(f, target, hi):
    lo = 0
    require(f(lo) < target < f(hi), "unbracketed root")
    for _ in range(55):
        x = (lo+hi)/2
        if f(x) >= target:
            hi = x
        else:
            lo = x
    close(f(hi), target, 2e-8)
    return hi


def curie(n):
    """Exact finite sum over magnetization classes, evaluated in floating point."""
    k = np.arange(n+1, dtype=float)
    energy = (2*k-n)**2/(2*n)
    log_choose = np.array([m.lgamma(n+1)-m.lgamma(j+1)-m.lgamma(n-j+1)
                           for j in range(n+1)])

    def evaluate(beta):
        w = log_choose + beta*energy
        top = w.max()
        v = np.exp(w-top)
        mean = float(np.dot(v, energy)/v.sum())
        h = float((top + m.log(v.sum()) - beta*mean)/m.log(2))
        r = (2*mean-1)/(n-1)
        return h, pair(r), n*(n-1)*pair(r), tau(n*(n-1)*pair(r), h)
    return evaluate


def checks():
    # Values in the submitted table, including displayed precision.
    rows = [(0., 3., 0., 0., -1., -1.67),
            (.4, 2.7060, .1187, .7123, -.7368, -1.23),
            (.7, 2.1258, .3902, 2.3410, .1012, .17),
            (.8, 1.8476, .5310, 3.1860, .7244, 1.21),
            (.9, 1.5032, .7136, 4.2816, 1.8484, 3.08)]
    table = []
    for p, *targets in rows:
        h, i, s, t = mixed(3, p)
        for got, want, places in zip([h,i,s,t,t/.6], targets, [4,4,4,4,2]):
            require(round(got, places) == want, (p, got, want))
        table.append(dict(p=p, H=h, pair_bits=i, sum_bits=s, tau=t, kappa_demo=t/.6))
    try:
        tau(1, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero denominator")
    samples = 0
    for n in range(2, 11):
        x = np.array(list(it.product((0, 1), repeat=n)))
        k = x.sum(axis=1)
        old = -2.
        for p in np.linspace(0, 1, 41):
            law = np.full(len(x), (1-p)/len(x))
            law[[0,-1]] += p/2
            got = direct(x, law)
            for a,b in zip(got, mixed(n, float(p))):
                close(a, b)
            require(got[-1] > old, "monotonicity")
            old = got[-1]
            samples += 1
            q = (1-m.sqrt(p))/2
            alt = (q**k*(1-q)**(n-k) + q**(n-k)*(1-q)**k)/2
            if n <= 3:
                np.testing.assert_allclose(alt, law, atol=1e-14, rtol=0)
            if n == 10 and abs(p-.7) < 1e-12:
                alt_h, alt_i, _, alt_t = direct(x, alt)
                close(alt_i, pair(.7))
                require(abs(alt_t-got[-1]) > .7, "alternative law")
        cw = curie(n)
        for beta in [0, .6, 1, 1.15, 2.0]:
            w = np.exp(beta*(2*k-n)**2/(2*n))
            for a, b in zip(direct(x, w/w.sum()), cw(beta)):
                close(a,b)
    # A parity constraint invisible to every pair.
    three = np.array(list(it.product((0,1),repeat=3)))
    close(direct(three, (three.sum(axis=1)%2==0)/4)[-1], -1)
    # Same joint law, different lag correlations.
    pi = np.full(8, .2/8)
    pi[[0,-1]] += .4
    u = three[:,0]-.5
    for e in [1., .01]:
        kernel = (1-e)*np.eye(8) + e*pi
        np.testing.assert_allclose(pi @ kernel, pi)
        for lag in [1, 2, 10]:
            close((pi*u) @ np.linalg.matrix_power(kernel, lag) @ u / .25, (1-e)**lag)
    grid = []
    for n in [3,4,5,6,7,8,9,10,16,32,64,128]:
        h, i, s, t = mixed(n,.7)
        grid.append(dict(N=n,H=h,sum_bits=s,tau=t,
                         crossing_p=[bisect(lambda p: mixed(n,p)[-1], c, 1) for c in CUTS]))
    lower = 90*pair(.7)/(10-9*pair(.7))-1
    require(min(alt_t, grid[7]['tau']) >= lower > 1.8, "ten-bit bound")
    # One-dimensional zero-field open Ising chain. For r<=0.8,
    # the omitted sum of pair informations is <= .8**402/(1-.8**2).
    chain = []
    for r in (.6, .7, .8):
        h = 1-pair(r)
        limit = tau(2*m.fsum(pair(r**k) for k in range(1,201)), h)
        chain.append(dict(r=r, K=m.atanh(r), tau_limit=limit))
        for n in [3, 5, 9]:
            bits = np.array(list(it.product((0,1),repeat=n)))
            signs = 2*bits-1
            u = np.exp(m.atanh(r)*(signs[:,1:]*signs[:,:-1]).sum(axis=1))
            hh, _, ss, _ = direct(bits, u/u.sum())
            close(hh, 1+(n-1)*h)
            close(ss, 2*sum((n-k)*pair(r**k) for k in range(1,n)))
    require(chain[0]["tau_limit"] < .6 < chain[-1]["tau_limit"], "Ising crossing")
    cases = []
    for n in [16,64,256,1024,4096]:
        f = curie(n)
        betas = [bisect(lambda b: f(b)[-1], c, 2) for c in CUTS]
        cases.append(dict(N=n,tau_at_beta_1=f(1)[-1],crossing_beta=betas))
    critical = 6*(m.gamma(.75)/m.gamma(.25))**2/m.log(2)-1
    for j in range(3):
        require(all(1 < b['crossing_beta'][j] < a['crossing_beta'][j]
                    for a,b in zip(cases,cases[1:])), "listed CW roots")
    # Dirac interval example, L=d=1. Leading cutoff expression of Eq. 63.
    mi = m.log(4/3)/3
    uv = [dict(epsilon=10.**(-k), tau=tau(2*mi,2*k*m.log(10)/3-mi))
          for k in [2,4,8,16]]
    require(all(-1 < b['tau'] < a['tau'] for a,b in zip(uv,uv[1:])), "cutoff direction")
    # Verify Gaussian sign probabilities using angular sectors, at all tabulated p.
    for p, *_ in rows:
        r = m.sin(m.pi*p/2)
        close(1-2*m.acos(r)/m.pi, p)
        for s in it.product((-1,1), repeat=3):
            close((1+p*sum(a*b for a,b in it.combinations(s,2)))/8,
                  (1-p)/8+(p/2 if len(set(s))==1 else 0))
    u = m.erfc(.4/m.sqrt(2))/2
    tail = m.fsum(m.comb(100, j)*u**j*(1-u)**(100-j) for j in range(19))
    close(tail, .0002144424)
    # Reproduce only lines 14 to 19 of the pinned generator, using a local RNG.
    rng = np.random.RandomState(42)
    a = np.abs(rng.normal(1., .3, 10000))
    d = np.abs(rng.normal(.5, .2, 10000))
    chosen = a/np.sqrt(d) >= 1.8
    impossible = a*a < 4*d
    counts = [int(v.sum()) for v in (chosen,impossible,chosen & impossible)]
    require(counts == [2642,8210,852], counts)
    for diag in [[1,3,3],[-1,-1,9]]:
        close(sum(diag)/m.sqrt(m.prod(diag)),7/3)
    return {
        "id": "ENT-MI-2026-12-26", "date": "2026-12-26",
        "subject": "Emergent Necessity Theory | Mutual information, size, phase transitions and QFT",
        "basis_commit": "972dc4a46be62d6a4adc1cbc54f3381a511c1e4b",
        "related_findings": ["FORMAL-UNIVERSAL-01","EMP-030","FORMAL-LATEX-01","FORMAL-K84-07"],
        "status": "Analytic examples and numerical checks. No measured transitions or new calibration.",
        "empirical_validation": False, "quantum_validation_paused": True,
        "score": "ordered i!=j, Shannon bits, H>0, sum(I)/H - 1",
        "law": "one shared fair bit with probability p, otherwise N independent fair bits",
        "cutoffs_in_array_order_for_illustration_only": list(CUTS),
        "three_bit_table": table, "size_at_p_0.70": grid,
        "N10_same_mean_MI_lower_bound": lower,
        "N10_noisy_common_bit_at_p_0.70": {"H":alt_h,"tau":alt_t},
        "open_Ising_chain": chain, "enumerated_chain_cases": 9,
        "zero_field_Curie_Weiss": cases, "critical_limit_tau": critical,
        "Dirac_two_intervals_L_equals_gap_equals_1": uv,
        "earlier_normal_iid_conditional_check": {"selection_probability":u,"probability_at_most_18_in_100":tail},
        "K84_seed42": {"draws":10000,"selected":counts[0],
                       "conditional_2x2_discriminant_failures":counts[1],
                       "selected_failing_conditional_test":counts[2]},
        "enumerated_mixture_cases": samples, "enumerated_Curie_Weiss_cases": 45,
        "limitations": ["No unique extrapolation from three nodes", "No inference of dynamics from a snapshot",
                        "No chosen cutoff follows from the Curie-Weiss limit",
                        "No cosmological vacuum lifetime or physical cutoff derived"]
    }


def rounded(v):
    if isinstance(v, dict):
        return {k:rounded(x) for k,x in v.items()}
    if isinstance(v, list):
        return [rounded(x) for x in v]
    return round(v, 10) if isinstance(v, float) and abs(v) > 1e-9 else v


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true")
    output = HERE/"results.json"
    result = rounded(checks())
    if parser.parse_args().export:
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+"\n",
                          encoding="utf-8")
    require(json.loads(output.read_text(encoding="utf-8")) == result, "record mismatch")
    print("PASS: 5 rows, 369 mixture and 45 Curie-Weiss enumerations, 9 chains, controls and results.json")
