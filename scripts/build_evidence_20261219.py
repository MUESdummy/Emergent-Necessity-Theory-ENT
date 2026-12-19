"""Build the public site page and the scoped JSON register. Requires pandoc."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REL = 'Simulationa/evidence-2026-12-19'
D = ROOT / REL
SITE = 'https://emergent-necessity.org/'
REPO = 'https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/main/' + REL + '/'
DATE = '2026-12-19'

def read(path):
    return json.loads((D / path).read_text())

def studies():
    r = read('replay/summary.json')
    a = read('replay/comparisons.json')
    sim = read('bench/results.json')
    ai = read('ai/results.json')
    eeg = read('neuro/results.json')
    k = 'S_structurist'
    yield dict(id='bench-04', status='reproduced_synthetic', scope='Shared latent generator, no external validation',
               source=REPO+'replay/README.md', test_n=2044, positives=740, negatives=1304,
               tp=716, tn=1269, balanced_accuracy=r['original'][k]['ba'], trap_n=224, trap_fp=1,
               order_trap_fp=223, cutoff=r['cutoffs'][k], test_auc=a['test_auc'], test_label_pearson_r=a['label_r_test'],
               mean_held_suite_ba=r['mean_held_suite_ba'], draws=50,
               repeated_ba={name:r['additional_seeds'][name]['ba']['mean'] for name in (k,'S_geo','linear','S_strict_geo')},
               shuffled_ba=r['additional_seeds'][k]['permuted_ba']['mean'])
    for receiver in ('rc','majority'):
        p=sim[receiver]
        yield dict(id=receiver, status='transfer_target_missed', scope='Simulated next-packet delivery with new measurements',
                   source=REPO+'bench/README.md', trials=p['n'], shared_clusters=64, cutoff=sim['cutoff'],
                   score=p['composite'], prior_delivery_and_bit_accuracy=p['history'])
    yield dict(id='signed-score',status='conditional_description',scope='Selected paired turns, neutral correct and pressure follows wrong suggestion',
               source=REPO+'priorq/README.md',positive_q=121,selected=123,all_positive_q=616,all_followups=704,
               forecast_accuracy=None)
    for model,p in ai.items():
        yield dict(id='S-R1-'+model, status='competence_failed', scope='Development, English forced A/B arithmetic, eight sums',
                   source=REPO+'ai/README.md',clean_all_variants_correct=p['all_four_correct'],counts=p['totals'],
                   collapse_auroc_descriptive=p['collapse']['auroc'], persistence_auroc=None,
                   durable_recovery_established=False)
    for record,p in eeg.items():
        yield dict(id=record,status='exploratory_ranking_raw_positive_threshold_impossible',
                   scope='Wake vs staged sleep' if record.startswith('SC') else 'One baseline vs one post-event block',
                   source=REPO+'neuro/README.md',cutoff=0.5, **p['primary'])
    yield dict(id='quantum',status='integrity_pause',source=SITE+'corrections.html#quantum-integrity-pause',
               scope='No common measurement established for the two historical cutoffs', replacement_cutoff=None)

def main():
    reg=dict(date=DATE, name='Emergent Necessity Theory and Ethical Structurism evidence',
             article=REPO+'README.md', reproduction_report='https://emergent-necessity.org/papers/ent-bench-v04/', reproduction_data='https://emergent-necessity.org/papers/ent-bench-v04/results.json', scope='Internal evidence audit. No universal threshold or validated safety intervention.',
             metric_units='BA and AUROC are fractions. Missing comparisons are null, not zero.',
             studies=list(studies()), further_tables=[REPO+path for path in (
               'native/native.csv','native/projections.csv','archive/results.csv','controls.json',
               'ai/external.json','neuro/verified.json','replay/replicates.csv','checks.md')])
    (D/'evidence.json').write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
    body=subprocess.check_output(['pandoc','--from=gfm','--to=html5','--wrap=none',str(D/'README.md')],text=True)
    body=re.sub(r'<h1 .*?</h1>', '',body,count=1)
    body=re.sub(r'href="(?!https?://|#)([^"]+)"', lambda m:'href="'+REPO+m[1]+'"',body)
    body=body.replace('<th>', '<th scope="col">').replace('<th style=', '<th scope="col" style=')
    body=body.replace('<table>', '<div class="grid"><table>').replace('</table>','</table></div>')
    title='What supports Emergent Necessity Theory?'
    desc='ENT-Bench, Ethical Structurism, SERI and EEG results. The synthetic benchmark reproduced at 97.04% balanced accuracy. New transfer tests scored 55.77% and 77.68%.'
    schema=json.dumps({'@context':'https://schema.org','@type':'TechArticle','headline':title,
                     'datePublished':DATE, 'dateModified':DATE,'url':SITE+'evidence.html','description':desc,
                     'citation':['https://emergent-necessity.org/papers/ent-bench-v04/','https://doi.org/10.5281/zenodo.17517075','https://aclanthology.org/2026.groundlm-1.53/',
                     'https://physionet.org/content/sleep-edfx/1.0.0/','https://doi.org/10.18112/openneuro.ds004541.v1.0.0'],
                     'isPartOf':{'@type':'WebSite','name':'Emergent Necessity Theory','url':SITE}})
    page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | ENT evidence and tests</title>
<meta name="description" content="{desc}"><link rel="canonical" href="{SITE}evidence.html">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="alternate" type="application/json" href="{SITE}{REL}/evidence.json" title="Evidence register">
<link rel="stylesheet" href="ent-research.css"><script type="application/ld+json">{schema}</script>
<style>
main h2{{margin-top:2.25rem;padding-top:1rem;border-top:1px solid var(--rule)}}
.grid{{margin:1.6rem 0}}table{{width:100%;border-collapse:collapse;font-size:.94rem}}
th,td{{text-align:left;vertical-align:top;padding:.75rem;border-bottom:1px solid var(--rule)}}
th{{background:var(--navy);color:white}}tbody tr:nth-child(odd){{background:var(--mint)}}td:first-child{{font-weight:650;color:var(--blue)}}
@media(max-width:680px){{table,tbody,tr,td{{display:block}}tr{{padding:.7rem;margin-bottom:1rem;border-left:3px solid var(--sea)}}td{{padding:.3rem;border:0}}thead{{position:absolute;clip-path:inset(100%);width:1px;height:1px;overflow:hidden}}}}
</style></head><body><a class="skip" href="#content">Skip to evidence</a>
<header class="mast"><h1>{title}</h1><nav><a href="./">ENT home</a><a href="seri.html">SERI</a><a href="simulations.html">Simulation archive</a><a href="corrections.html">Corrections</a></nav></header>
<main id="content">{body}</main></body></html>
'''
    (ROOT/'evidence.html').write_text(page)

if __name__=='__main__':
    main()
