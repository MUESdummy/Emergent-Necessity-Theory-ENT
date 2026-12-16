"""Reproduce the arithmetic in the ENT mathematical addendum. Run with Python 3.12
and NumPy 2.3.5 from any directory. The checks are offline. No empirical inferences.
Source image labels require visual review. File hashes identify the inspected editions.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json
import math
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
register = json.loads((ROOT / "ent-claims.json").read_text())
review = register["mathematical_review"]
assert review["changed_thresholds"] == [] and not review["empirical_confirmation"]
assert len(review["items"]) == 8
ids = {row["finding_id"] for row in register["findings"]}
assert all(set(row["finding_ids"]) <= ids for row in review["items"])
for name, expected in review["source_sha256"].items():
    assert sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def check_source_math():
    # One-based direct body paragraphs, including blanks and excluding table cells.
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    m = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"

    def text(node):
        return "".join(el.text or "" for el in node.iter() if el.tag in (w+"t", m+"t"))

    with ZipFile(ROOT / "Manuscript ENT _final (5)84. .docx") as doc:
        paragraphs = ET.fromstring(doc.read("word/document.xml")).find(w+"body").findall(w+"p")
    for i in (124, 125, 239, 241):
        assert "dimensionless" in text(paragraphs[i-1])
    p = paragraphs[267]
    powers = {(text(el.find(m+"e")), text(el.find(m+"sup"))) for el in p.iter(m+"sSup")}
    assert {("10", "-19"), ("m", "2")} <= powers
    assert "χ<1.13×10-19m2" in text(p)
    assert "0.5" in text(paragraphs[151]) and "0.8" in text(paragraphs[151])


def profile():
    # Use the coordinates and grid in the archived script. No detector input.
    x = np.linspace(0, 10, 1000)
    dx = x[1] - x[0]
    tau = 2 * np.exp(-0.5 * ((x-5)/1.5)**2)
    curvature = np.gradient(np.gradient(tau, dx), dx)
    peak = np.abs(curvature).max()
    stencil = (tau[502] - 2*tau[500] + tau[498]) / (4*dx**2)
    assert abs(peak - abs(stencil)) < 1e-10
    assert abs(peak - 0.8888344614417917) < 1e-10
    assert round(1 / peak, 2) == 1.13
    assert F(2) / F("1.5")**2 == F(8, 9)
    # Dimension exponents (length, mass). The second comparison sets G=c=1.
    u, v = (2, 0), (1, F(-1, 2))
    assert u != v and sum(u) != sum(v)
    return float(1e-19 / peak)


def quadrature(fun, limit, n=8192):
    # Composite Simpson rule for smooth integrands with even n.
    h = limit / n
    return h/3 * math.fsum((1 if j in (0, n) else (4 if j % 2 else 2)) * fun(j*h)
                            for j in range(n+1))


def vacuum():
    rng = np.random.RandomState(42)
    x = np.abs(rng.normal(1, .3, 10000))
    y = np.abs(rng.normal(.5, .2, 10000))
    t = x/np.sqrt(y)
    c = 1.8
    mask = t >= c
    score = math.exp(c - float(np.median(t[~mask])))
    assert mask.sum() == 2642 and abs(score-1.719832528507609) < 1e-12
    assert abs(t.mean()-1.5757735924677574) < 1e-12
    assert abs(t.std()-1.0390926875770037) < 1e-12

    skew = np.mean(((t-t.mean())/t.std())**3)
    assert abs(float(skew) - 9.22302040811604) < 1e-11
    lognormal_tail = .5 * math.erfc((math.log(c)-.35)/(.25*math.sqrt(2)))
    assert abs(lognormal_tail - .17076496572736) < 1e-12

    def density(x, mu, sd):
        return (math.exp(-.5*((x-mu)/sd)**2) + math.exp(-.5*((x+mu)/sd)**2)) / (sd*math.sqrt(2*math.pi))

    def sf(x, mu, sd):
        return .5*(math.erfc((x-mu)/(sd*math.sqrt(2))) + math.erfc((x+mu)/(sd*math.sqrt(2))))

    # Independent conditionings on X and sqrt(Y). Omitted tail probabilities are
    # at most P(X>5) and P(Y>4), each under 1e-38. This is numerical quadrature.
    assert max(sf(5, 1, .3), sf(4, .5, .2)) < 1e-38
    p_x = quadrature(lambda x: density(x, 1, .3) * (1-sf((x/c)**2, .5, .2)), 5)
    p_u = quadrature(lambda u: 2*u*density(u*u, .5, .2)*sf(c*u, 1, .3), 2)
    assert abs(p_x - p_u) < 1e-12 and abs(p_x - .2636790165568) < 1e-12
    assert abs(math.sqrt(p_x*(1-p_x)/len(t))-.00440627271948) < 1e-12
    ex = quadrature(lambda x: x*density(x, 1, .3), 5)
    mean = ex*quadrature(lambda u: 2*density(u*u, .5, .2), 2)
    assert abs(mean-1.58564517893472) < 1e-11
    assert abs(1.09*density(0, .5, .2)-.1910584753798971) < 1e-12
    return dict(selected=int(mask.sum()), exponential=score, energy_TeV=None,
                population_fraction=p_x, population_mean=mean, population_variance="infinite")


def stsr():
    # Tuple fields are recursion rate, efficiency, persistence, printed result.
    rows = [(10, ".20", "1", ".02"), (25, ".35", "2", ".18"), (40, ".40", "3", ".48"),
            (100, ".60", "4", "2.40"), (400, ".85", "10", "34.0"),
            (800, ".10", ".01", ".08"), (500, ".90", "3", "4.05")]
    scores = [F(v, 100)*F(e)*F(t) for v,e,t,_ in rows]
    assert [round(x, len(r[3].split(".")[1])) == F(r[3])
            for x,r in zip(scores, rows)] == [True]*5 + [False]*2
    assert scores[-2:] == [F(1,125), F(27,2)]
    # Favor reconciliation by allowing ±50 Hz and all other half-last-place errors.
    # Even then the admissible reference products are disjoint.
    max_gpt = 850*F(".105")*F(".015")/F(".075")
    min_mues = 450*F(".895")*F("2.5")/F("4.055")
    assert max_gpt == F("17.85") < 100 < F("248.30") < min_mues
    return list(map(float, scores))


def scores(rows):
    # Each marginal used here is uniform over a power of two outcomes.
    def entropy(keys):
        counts = Counter(keys)
        h = len(counts).bit_length()-1
        assert len(set(counts.values())) == 1 and 2**h == len(counts)
        return h

    h = entropy(rows)
    m = [entropy(col) for col in zip(*rows)]
    pairs = {(i,j):m[i]+m[j]-entropy((r[i],r[j]) for r in rows)
             for i,j in product(range(len(m)), repeat=2)}
    return (F(sum(v for (i,j),v in pairs.items() if i!=j),h)-1,
            F(sum(pairs.values()),h)-1)


def ratios():
    a = scores([(a,a,a,b,b,c,d) for a,b,c,d in product((0,1), repeat=4)])
    b = scores([(a,a,b,b,c,c,a^b) for a,b,c in product((0,1), repeat=3)])
    assert F(1,2) == F(2,4) and 1*4 == 2*2
    assert a == (1,F(11,4)) and b == (1,F(10,3))
    for s,d,e,a,b in product(range(1,8), repeat=5):
        gap = F(a*s, b*d+e) - F(a*s, b*(d+e))
        assert gap == F(a*s*(b-1)*e, b*(d+e)*(b*d+e))
        assert F(a*s,b*d+b*e) == F(a,b)*F(s,d+e)
    # Rank reversal with fixed epsilon, in exact arithmetic.
    assert F(4,2) >= 2 > F(59,30) and F(8,3) < F(59,20)
    # Printed negative KL sign, k0 = 1 for this numerical example only.
    assert abs(-.75*math.log(1.5)-.25*math.log(.5)+.13081203594114) < 1e-13
    for n in (2, 4, 50):
        for rho in (0, .25, .8, 1):
            r = (1-rho)*np.eye(n)+rho*np.ones((n,n))
            p = np.abs(r).mean(axis=0)
            assert np.all(p >= 1/n) and -sum(p*np.log(n*p)) <= 0
    for last in range(-50,51):
        if last:
            assert F(last,last) == 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    check_source_math()
    ratios()
    print(json.dumps(dict(gravity_numerical_quotient=profile(), detector_bound=None,
                          vacuum=vacuum(), stsr_finite_rows=stsr(),
                          scope="Mathematical checks only. No empirical confirmation."), indent=2))
