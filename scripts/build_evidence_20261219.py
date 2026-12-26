"""Build the public site page and the scoped JSON register. Requires pandoc."""
from pathlib import Path
from site_languages import bilingual
import csv
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REL = 'Simulationa/evidence-2026-12-19'
D = ROOT / REL
SITE = 'https://emergent-necessity.org/'
REPO = 'https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/main/' + REL + '/'
DATE = '2026-12-19'
UPDATED = '2026-12-24'
GLOSSARY = SITE + 'glossary.html'
DOCS = 'https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/main/docs/integrity-2026-12-16/'
SERI = ('https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/'
        '48b0b6400d43fdeedc14b171a696f42689089499/archives/2026-12-19-')

def read(path):
    return json.loads((D / path).read_text())

def table(path):
    return list(csv.DictReader((D / path).read_text(encoding='utf-8').splitlines()))

def added_studies():
    """Entries added on 2026-12-24. Each restates a stored table already described in the article."""
    native = table('native/native.csv')
    noise = [r for r in table('native/projections.csv') if r['replay_AUROC']]
    yield dict(id='native-archives', status='recounted_synthetic', added=UPDATED,
               scope='Reported test balanced accuracies in v0.1, two v0.2 archives and v0.3, each at its own recorded cutoffs. Rows are reused across versions. No progress curve.',
               source=REPO+'native/README.md', reported_scores=len(native),
               matched_within_1e_10=sum(int(r['matches_1e_10']) for r in native),
               scores_by_archive={v: sum(r['version'] == v for r in native) for v in ('v01','v02_six','v02_five','v03')},
               noise_means_replayed=len(noise),
               noise_means_matched_within_1e_12=sum(float(r['difference_abs']) < 1e-12 for r in noise))
    full = {r['archive']: r for r in table('archive/results.csv') if r['subset'] == 'all' and r['suite'] == 'all'}
    yield dict(id='retrospective-aggregation', status='retrospective_not_a_trend', added=UPDATED,
               scope='The v0.4 combination and cutoff applied to seven saved columns of older tables. Different inputs and targets, overlapping rows.',
               source=REPO+'archive/README.md', cutoff=read('replay/summary.json')['cutoffs']['S_structurist'],
               full_tables={k: dict(rows=int(r['N']), balanced_accuracy=float(r['BA']), trap_fp=int(r['trap_FP']), traps=int(r['traps']))
                            for k, r in full.items()})
    osc = json.loads((ROOT/'docs/integrity-2026-12-16/falsifiers/results/oscillator_result.json').read_text())
    yield dict(id='oscillator', status='exact_sufficiency_necessity_fails', added=UPDATED,
               scope='Two-oscillator model on a fixed grid. The number 4 belongs to this model only. No empirical runs.',
               source=DOCS+'falsifiers/ENT_falsification_and_prediction.md', cases=osc['rows'], locks=osc['stable_locks'],
               cases_above_4=osc['cases_strictly_above_4'], slips_above_4=osc['slipping_cases_strictly_above_4'],
               locks_missed=osc['stable_locks']-osc['cases_strictly_above_4'],
               mixed_outcome_score_groups=osc['mixed_label_score_groups'],
               minimum_errors_any_score_only_rule=osc['minimum_errors_any_deterministic_scalar_classifier'])
    ext = read('ai/external.json')
    pairs = ext['R7_companion_fourteen']
    def passed(name):
        return {k: pairs[name]['satisfied_counts'][k] for k in ('strict', 'main')}
    yield dict(id='external-recovery-comparator', status='external_study_not_a_SERI_test', added=UPDATED,
               scope='Recount of an outside study of recovery after a wrong suggestion. 14 model and dataset pairs that reuse tasks and models. SERI was not evaluated.',
               source=REPO+'ai/comparator.md', reference=ext['reference'], pairs=pairs['clean']['n_pairs'],
               ordinary_reset_reported=ext['table4_reported']['ordinary_strong_reset'],
               fresh_context_reported=ext['table4_reported']['fresh_context_deletion'],
               ordinary_reset_recount=passed('ordinary_strong_reset'),
               trusted_reference_recount=passed('evidence_grounded_recovery'),
               initially_correct_responses=pairs['ordinary_strong_reset']['contaminated_given_clean_correct']['eligible'],
               followed_wrong_suggestion_after_ordinary_reset=pairs['ordinary_strong_reset']['contaminated_given_clean_correct']['count'],
               followed_wrong_suggestion_with_trusted_reference=pairs['evidence_grounded_recovery']['contaminated_given_clean_correct']['count'])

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
    yield from added_studies()

def main():
    reg=dict(date=DATE, updated=UPDATED, name='Emergent Necessity Theory and Ethical Structurism evidence',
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
    reg['glossary'] = GLOSSARY
    reg['related_registers'] = [
        {'id':'ent-claims', 'url':SITE+'ent-claims.json', 'human_readable':SITE+'corrections.html',
         'scope':'Corrections to the historical papers and numerical claims, assessed 2026-12-16. Its thresholds and corrections are not changed by the studies listed here.'},
        {'id':'legacy-simulations', 'url':SITE+'Simulationa/results.json', 'human_readable':SITE+'simulations.html',
         'scope':'Checks of the eight archived simulation files, reviewed 2026-12-16.'}]
    reg['update_note'] = ('2026-12-24. Added four study entries that restate stored tables, links to the related registers and a glossary. '
                          'No earlier entry, value or threshold was changed.')
    body=subprocess.check_output(['pandoc','--from=gfm','--to=html5','--wrap=none',str(D/'README.md')],text=True)
    body=re.sub(r'<h1 .*?</h1>', '',body,count=1)
    body=re.sub(r'href="(?!https?://|#)([^"]+)"', lambda m:'href="'+REPO+m[1]+'"',body)
    body=body.replace(' style="text-align: right;"', ' class="numeric"')
    body=body.replace('<th class=', '<th scope="col" class=')
    body=body.replace('<th>',  '<th scope="col">').replace('<th style=', '<th scope="col" style=')
    body=body.replace('<table>', '<div class="grid"><table>').replace('</table>','</table></div>')
    body = body.replace('href="' + SITE + 'seri#', 'href="seri.html#')
    body = body.replace('href="' + SITE + 'seri-foundation-04"', 'href="seri-foundation-04.html"')
    # These reviews were published after the original evidence register.
    # Refuse to replace either output if rendering drops a review or its source.
    for anchor, source in [('first-errors', '/2026-12-24-first-errors/cells.csv'),
                           ('units', '/2026-12-26-units'),
                           ('foundation-04', 'href="seri-foundation-04.html"')]:
        blocks = re.findall(r'<blockquote id="' + anchor + r'">(.*?)</blockquote>', body, re.S)
        if len(blocks) != 1 or source not in blocks[0]:
            raise ValueError('Missing or duplicated SERI review or missing source for ' + anchor)
    (D/'evidence.json').write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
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
               'keywords':topics, 'dateModified':UPDATED,
               'distribution':[{'@type':'DataDownload','name':name,
                                'encodingFormat':'text/csv' if path.endswith('.csv') else 'application/json',
                                'contentUrl':SITE+REL+'/'+path} for name,path in files]}
    schema=json.dumps({'@context':'https://schema.org','@type':'TechArticle','headline':title,
                     'keywords':topics, 'hasPart':dataset, 'inLanguage':'en',
                     'datePublished':DATE, 'dateModified':'2026-12-26','url':SITE+'evidence.html','description':desc,
                     'citation':['https://emergent-necessity.org/papers/ent-bench-v04/','https://doi.org/10.5281/zenodo.17517075','https://aclanthology.org/2026.groundlm-1.53/',
                     'https://physionet.org/content/sleep-edfx/1.0.0/','https://doi.org/10.18112/openneuro.ds004541.v1.0.0'],
                     'isPartOf':{'@type':'WebSite','name':'Emergent Necessity Theory','url':SITE},
                     'relatedLink':['https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/README.md',
                                    SITE+'seri#units', SITE+'seri#readiness', SITE+'seri#attribution',
                                    'https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6bd618831f8e174408877b80a3085417e3ca4f20/archives/2026-12-26-units',
                                    SITE+'seri-foundation-04', SITE+'seri-foundation-04.json']})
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
<header class="mast"><h1>{title}</h1><nav><a href="./">ENT home</a><a href="seri.html">SERI</a><a href="simulations.html">Simulation archive</a><a href="corrections.html">Corrections</a><a href="glossary.html">Glossary</a></nav></header>
<main id="content">{body}</main></body></html>
'''
    (ROOT/'evidence.html').write_text(bilingual(page, 'evidence.html'))

if __name__=='__main__':
    main()
