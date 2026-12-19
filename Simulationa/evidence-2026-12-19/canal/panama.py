"""Recount public Panama observations. Python 3.10+, standard library.
Pass the local root of Necessity-App-v1.0-Tigris-Sun at commit
033c8392b8645d905f16db2f713d57119c6483c1. No importing project code.
"""
import base64
import datetime as dt
import gzip
import hashlib
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import mean, median

ROOT = Path(sys.argv[1])
STUDY = ROOT / 'examples/research/constraints-2026-12-12'
ISO = dt.date.fromisoformat
DAY = dt.timedelta(days=1)
METHODS = ('mean13', 'mean4', 'slots', 'persistent')


def require(ok, tag):
    if not ok:
        raise ValueError(tag)


def read(path, digest):
    b = path.read_bytes()
    require(hashlib.sha256(b).hexdigest() == digest, path)
    return json.loads(b)


traffic = read(ROOT / 'lib/server/shipping-publication.json',
               '276c51c2e0bc897516d6fb5eb3466cd15548188fd266ce88c6c0dada6ca8b3c3')
bulletins = read(STUDY / 'notices.json',
                 'aa9bef346359062efcf8d3a700634bddcdc6b1ade77332c61a6d136be47d738c')
report = read(STUDY / 'results.json',
              'd337f9ef34e66dc2b8bf93941cbc5faa1d5e2fa2bb0dfcf809f0155b62da592f')
changes = [(ISO(n['published']), ISO(c['start']), ISO(c['end']), c['daily'])
           for n in bulletins['notices'] for c in n['changes']]


def schedule(day, before):
    return next((v for t, a, b, v in reversed(changes) if t < before and a <= day <= b), None)


def passage_counts(route):
    item = traffic['routes'][route]
    raw = gzip.decompress(base64.b64decode(item['gzip'], validate=True))
    require(hashlib.sha256(raw).hexdigest() == item['sha256'], route)
    data = [f['attributes'] for f in json.loads(raw)['features']]
    days = {ISO(r['date']): r['n_total'] for r in data}
    require(len(data) == len(days) == 1820, route)
    return days


def forecasts(route, lag=7, late=0):
    days = passage_counts(route)
    rows = []
    for i in range(117):
        end = ISO('2022-06-12') + 14*i*DAY
        origin = end - 14*DAY
        cut = origin - lag*DAY
        observed = sum(days[end - j*DAY] for j in range(7))
        prev = [sum(days[cut - j*DAY] for j in range(7*k, 7*k+7)) for k in range(13)]
        simple = F(sum(prev[:4]), 4)
        before = origin - late*DAY
        old = [schedule(cut - j*DAY, before) for j in range(28)]
        new = [schedule(end - j*DAY, before) for j in range(7)]
        complete = None not in old + new
        slot = persistent = simple
        if complete:
            avg = F(sum(old), 28)
            ratio = F(sum(new), 7) / avg
            slot = simple * ratio
            same = sum((ratio-1)*(v-avg) > 0 for v in new)
            if same >= 4 and abs(slot-simple) > median(abs(v-simple) for v in prev[:4]):
                persistent = slot
        forecast = (F(sum(prev), 13), simple, slot, persistent)
        errors = [abs(y-observed) for y in forecast]
        past = [r for r in rows if r['end'] <= cut]
        intervals = []
        if len(past) >= 4:
            j = (4*len(past) + 3)//5  # ceil(.8*(n+1)) - 1
            for k, y in enumerate(forecast):
                radius = sorted(r['errors'][k] for r in past)[j]
                lo, hi = max(0, y-radius), y+radius
                score = hi-lo+10*max(0, lo-observed, observed-hi)
                intervals.append((score, int(lo <= observed <= hi)))
        rows.append(dict(end=end, complete=complete, forecast=forecast, errors=errors,
                         intervals=intervals, observed=observed))
    return rows


def compare(rows, ref):
    require(len(rows) == ref['weeks'], 'count')
    out = {}
    for k, name in enumerate(METHODS):
        ix = [r['intervals'][k] for r in rows if r['intervals']]
        stats = dict(mae=float(mean(r['errors'][k] for r in rows)),
                     coverage=float(mean(v[1] for v in ix)),
                     intervalScore=float(mean(v[0] for v in ix)))
        require(len(ix) == ref['intervals'], 'interval length')
        require(all(round(v, 6) == ref[name][key] for key, v in stats.items()), name)
        out[name] = stats
    return out


def summarize(rows, k):
    control = [r['errors'][1] for r in rows]
    gains = [r['errors'][1] - r['errors'][k] for r in rows]
    a, b = sorted(range(len(rows)), key=gains.__getitem__, reverse=True)[:2]
    # Remove scored targets only. Observations still inform later forecasts.
    changes = [100*(sum(gains)-gains[i]-gains[j])/(sum(control)-control[i]-control[j])
               for i, j in itertools.combinations(range(len(rows)), 2)]
    return dict(n=len(rows), wins=sum(x > 0 for x in gains), losses=sum(x < 0 for x in gains),
                ties=gains.count(0), relative_MAE_reduction_pct=float(100*sum(gains)/sum(control)),
                most_gain=[rows[i]['end'].isoformat() for i in (a, b)],
                share_of_net_gain_pct=float(100*(gains[a]+gains[b])/sum(gains)),
                removing_most_gain_pct=float(100*(sum(gains)-gains[a]-gains[b])/
                                              (sum(control)-control[a]-control[b])),
                all_pairs=len(changes), pairs_positive=sum(x > 0 for x in changes),
                min_pct=float(min(changes)), max_pct=float(max(changes)))


out = {'scope': 'Historical PortWatch archive and transcribed advisories. No prospective claim.'}
for key, lag, late in [('primary', 7, 0), ('noTrafficLag', 0, 0), ('delayedNotices', 7, 7)]:
    rows = forecasts('panama', lag, late)
    covered = [r for r in rows if r['complete']]
    s = report[key]
    out[key] = {'all': compare(rows, s['panama']), 'covered': compare(covered, s['covered'])}
    for r, old in zip(covered, s['coveredRows'], strict=True):
        require([r['end'].isoformat(), r['observed']] == old[2:4] and
                [round(float(v), 6) for v in r['forecast']] == old[5:], 'dated target')
    if key == 'primary':
        out['sensitivity'] = {METHODS[k]: {'all': summarize(rows, k), 'covered': summarize(covered, k)}
                              for k in (2, 3)}
        out['misapplied_schedules'] = {route: compare([r for r in forecasts(route) if r['complete']], ref)
                                        for route, ref in s['falseTransfers'].items()}

        out['direction'] = {}
        for flag, label in [(-1,'lower'),(0,'unchanged'),(1,'higher')]:
            group = [r for r in covered if
                     (r['forecast'][2] > r['forecast'][1]) - (r['forecast'][2] < r['forecast'][1]) == flag]
            out['direction'][label] = dict(n=len(group),
                mae={m: float(mean(r['errors'][k] for r in group)) for k,m in enumerate(METHODS)},
                wins=sum(r['errors'][2] < r['errors'][1] for r in group),
                losses=sum(r['errors'][2] > r['errors'][1] for r in group))
        out['other_history_windows'] = {}
        counts = passage_counts('panama')
        for window in range(1, 14):
            errors = [abs(F(sum(counts[r['end']-(21+j)*DAY] for j in range(7*window)), window)
                          - r['observed']) for r in rows]
            out['other_history_windows'][window] = {
                'all_mae': float(mean(errors)),
                'covered_mae': float(mean(v for r,v in zip(rows, errors) if r['complete']))}
print(json.dumps(out, indent=2, allow_nan=False))
