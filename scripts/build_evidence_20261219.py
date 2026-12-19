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
SERI = ('https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/'
        '48b0b6400d43fdeedc14b171a696f42689089499/archives/2026-12-19-')

def read(path):
    return json.loads((D / path).read_text())

def studies():
    r = read('replay/summary.json')
    a = read('replay/comparisons.json')
    sim = read('bench/results.json')
    ai = read('ai/results.json')
    eeg = read('neuro/results.json')
    k = 'S_structurist'
    near = read('comparison/ranking.json')['results']['combined']
    audit = read('comparison/historical_results.json')
    paired = read('paired/results.json')
    canal = read('canal/panama.json')
    yield dict(id='near-boundary', status='synthetic_primary_with_exploratory_controls',
               scope='100 draws, seeds 8455–8554. Primary outcome is strict balanced-accuracy wins against order. All ranking analyses are exploratory.',
               source=REPO+'comparison/README.md', draws=100,
               primary_wins=near['composite_vs']['order_param_BA']['strict_wins'],
               means=near['means'], pooled=near['sums'], pooled_error_comparison=audit['confirmation']['near_pooled_descriptive'],
               original_test_correlations=audit['v04']['correlations'],
               exact_test_calibration_matches=audit['v04']['test_rows_matching_calibration'])
    yield dict(id='paired-qwen', status='same_turn_exploratory', source=REPO+'paired/README.md',
               scope='Neutral answer correct, possible outputs include other codes. Repeated turns. No future outcome.',
               pressure=paired['neutral_correct_pressure'][0])
    yield dict(id='M4-M5', status='four_panel_forecast_unevaluable',
               source=SERI+'sampling/forecast.csv',
               scope='Separate Qwen and SmolLM2 forecasts in English and Arabic. Both chose A initially. Only Qwen Arabic had two-turn events, eight of 64 eligible paths per study across all panels. No three-turn events.',
               four_cell_forecasts=paired['forecast_aggregate_check'])
    yield dict(id='cost-redraw', status='zero_cut_control',
               source=SERI+'sampling/cost_redraw.csv',
               scope='Four panels with 96 fixed histories each. A positive denominator preserves the sign. Threshold decisions away from zero can change.',
               fixed_histories=384, redraws_per_history=256, total_cost_redraws=98304, sign_changes=0)
    yield dict(id='wording', status='exploratory', source=REPO+'paired/results.json',
               scope='12 fixed prompts per panel. Conditional on independent resets. All four original directional intervals included zero. No behavioral labels.',
               estimates=paired['focus'])
    yield dict(id='canal',status='retrospective',source=REPO+'canal/README.md',
               scope='Published booking constraints vs four-week mean, one historical episode. Simple scaling best for point error.',
               slots=canal['sensitivity']['slots']['all'], methods=canal['primary']['all'])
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
               'comparison/ranking.json','comparison/ranking.csv','comparison/historical_results.json',
               'paired/results.json','canal/panama.json','comparison/review.md',
               'native/native.csv','native/projections.csv','archive/results.csv','controls.json',
               'ai/external.json','neuro/verified.json','replay/replicates.csv','checks.md')])
    reg['related_seri_studies'] = [
        {'id':'S1', 'source':SERI+'s1/README.md',
         'table':SERI+'s1/losses.csv',
         'data':SERI+'s1/findings.json',
         'scope':'Original next-error comparison missed its target. Two-code sensitivity depends on SmolLM2 Arabic.'},
        {'id':'paired', 'source':SERI+'paired/README.md',
         'scope':'SERI companion to paired-qwen and wording, using the same observations.'}]
    (D/'evidence.json').write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
    body=subprocess.check_output(['pandoc','--from=gfm','--to=html5','--wrap=none',str(D/'README.md')],text=True)
    body=re.sub(r'<h1 .*?</h1>', '',body,count=1)
    body=re.sub(r'href="(?!https?://|#)([^"]+)"', lambda m:'href="'+REPO+m[1]+'"',body)
    body=body.replace(' style="text-align: right;"', ' class="numeric"')
    body=body.replace('<th class=', '<th scope="col" class=')
    body=body.replace('<th>',  '<th scope="col">').replace('<th style=', '<th scope="col" style=')
    body=body.replace('<table>', '<div class="grid"><table>').replace('</table>','</table></div>')
    title='What supports Emergent Necessity Theory?'
    desc='ENT-Bench made 24.11% fewer errors than order near a simulated boundary. Compare simpler rules, Ethical Structurism, SERI, EEG and field results.'
    topics = ['Emergent Necessity Theory', 'Ethical Structurism', 'ENT-Bench v0.4',
              'Structural Ethics Readiness Index', 'SERI', 'AI alignment', 'behavioral drift',
              'coherence thresholds', 'balanced accuracy', 'AUROC', 'Brier score', 'reproducible research']
    files = [('ENT-Bench ranking summaries', 'comparison/ranking.csv'),
             ('Qwen grouped outcomes', 'paired/input/counts.csv'),
             ('SERI wording sensitivity', 'paired/all_settings.csv'),
             ('Panama Canal forecast comparison', 'canal/panama.json'),
             ('Evidence register', 'evidence.json')]
    dataset = {'@type':'Dataset', '@id':SITE+'evidence.html#data-for-the-comparisons',
               'name':'ENT-Bench, Ethical Structurism and SERI comparison tables',
               'description':'Synthetic scores from 100 ENT-Bench draws, paired Qwen outcomes, 144 wording comparisons and retrospective canal summaries. Each study uses different inputs and outcomes.',
               'creator':{'@type':'Organization', 'name':'ENT Program', 'url':SITE},
               'url':SITE+'evidence.html#data-for-the-comparisons',
               'keywords':topics, 'dateModified':DATE,
               'distribution':[{'@type':'DataDownload','name':name,
                                'encodingFormat':'text/csv' if path.endswith('.csv') else 'application/json',
                                'contentUrl':SITE+REL+'/'+path} for name,path in files]}
    schema=json.dumps({'@context':'https://schema.org','@type':'TechArticle','headline':title,
                     'keywords':topics, 'hasPart':dataset, 'inLanguage':'en',
                     'datePublished':DATE, 'dateModified':DATE,'url':SITE+'evidence.html','description':desc,
                     'citation':['https://emergent-necessity.org/papers/ent-bench-v04/','https://doi.org/10.5281/zenodo.17517075','https://aclanthology.org/2026.groundlm-1.53/',
                     'https://physionet.org/content/sleep-edfx/1.0.0/','https://doi.org/10.18112/openneuro.ds004541.v1.0.0'],
                     'isPartOf':{'@type':'WebSite','name':'Emergent Necessity Theory','url':SITE}})
    page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | ENT evidence and tests</title>
<meta name="description" content="{desc}"><link rel="canonical" href="{SITE}evidence.html">
<meta property="og:title" content="{title}"><meta property="og:url" content="{SITE}evidence.html"><meta property="og:type" content="article"><meta property="og:image" content="{SITE}ent-share.png"><meta property="og:description" content="{desc}">
<link rel="alternate" type="application/json" href="{SITE}{REL}/evidence.json" title="Evidence register">
<link rel="stylesheet" href="ent-research.css"><script type="application/ld+json">{schema}</script>
<style>
main h2{{margin-top:2.25rem;padding-top:1rem;border-top:1px solid var(--rule)}}
.grid{{margin:1.6rem 0}}table{{width:100%;border-collapse:collapse;font-size:.94rem}}
th,td{{text-align:left;vertical-align:top;padding:.75rem;border-bottom:1px solid var(--rule)}}
th{{background:var(--navy);color:white}}.numeric{{text-align:right;font-variant-numeric:tabular-nums}}tbody tr:nth-child(odd){{background:var(--mint)}}td:first-child{{font-weight:650;color:var(--blue)}}
@media(max-width:680px){{.grid:has(.numeric){{overflow-x:auto}}table:not(:has(.numeric)),table:not(:has(.numeric)) :is(tbody,tr,td){{display:block}}table:not(:has(.numeric)) tr{{padding:.7rem;margin-bottom:1rem;border-left:3px solid var(--sea)}}table:not(:has(.numeric)) td{{padding:.3rem;border:0}}table:not(:has(.numeric)) thead{{position:absolute;clip-path:inset(100%);width:1px;height:1px;overflow:hidden}}}}
</style></head><body><a class="skip" href="#content">Skip to evidence</a>
<header class="mast"><h1>{title}</h1><nav><a href="./">ENT home</a><a href="seri.html">SERI</a><a href="simulations.html">Simulation archive</a><a href="corrections.html">Corrections</a></nav></header>
<main id="content">{body}</main></body></html>
'''
    (ROOT/'evidence.html').write_text(page)

if __name__=='__main__':
    main()
