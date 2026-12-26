"""Render human-readable correction views from ent-claims.json and companion registers (standard library only).

Run from any directory. Generated files must be committed with the register.
This script changes documentation only; it does not fit or recalibrate ENT.
"""
from pathlib import Path
from site_languages import bilingual
import html
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'ent-claims.json').read_text())
SITE = 'https://emergent-necessity.org'
REPO = 'https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT'
DATE = DATA['assessment_date']
E = html.escape

# The dated source annotations are separate from the original scientific assessment.
WEB_UPDATE = DATA['reference_updates']['WEB-012']
CAMBRIDGE_NOTE = ('Reference update · 24 December 2026. The Cambridge link now points to the '
                  'original article of 23 March 2009. The archived assessment is unchanged.')
REPAIR = f'{REPO}/blob/a26b26ed41619ae184454f7fdb4daccd043944c9'
QUANTUM_NOTE = (
    '<p id="quantum-software"><strong>Software update · 24 December 2026.</strong> '
    'The description below concerns the archived source. The '
    f'<a href="{REPAIR}/Simulationa/Quantum_validation.py">repaired version</a> parses and distinguishes '
    'a threshold exceedance at time zero from no observed exceedance during the sampled interval. '
    f'The <a href="{REPAIR}/docs/python-repair-2026-12-24/branch-review.md">tests</a> used constructed inputs. '
    'No quantum hardware was tested. The quantum integrity pause remains in force.</p>'
)


INTRO = DATA['public_intro']
TABLE = DATA['public_summary_table']
NOTES = DATA.get('reading_notes')
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def long_date(iso):
    year, month, day = iso.split('-')
    return f'{int(day)} {MONTHS[int(month) - 1]} {year}'

def local(url):
    """Site URLs become relative links so the pages also work in a preview or a local copy."""
    return url[len(SITE) + 1:] if url.startswith(SITE + '/') else url

def notes_html():
    """Dated explanatory notes. They add wording and links. They change no entry."""
    if not NOTES:
        return ''
    later = NOTES['later_evidence']
    out = (f'<section id="reading-notes"><h2>Reading notes · {long_date(NOTES["added"])}</h2>'
           f'<p>{E(NOTES["text"])} {E(NOTES["scope"])}</p>'
           f'<p><a href="{E(local(NOTES["glossary_url"]))}">Glossary</a> · '
           f'<a href="{E(local(later["human_readable_url"]))}">Evidence review · {long_date(later["date"])}</a> · '
           f'<a href="{E(local(later["register_url"]))}">Evidence register in JSON</a></p><ul>')
    out += ''.join(f'<li><strong>{E(x["topic"])}.</strong> {E(x["note"])} <a href="{E(local(x["url"]))}">Glossary note</a></li>' for x in NOTES['items'])
    return out + '</ul></section>'

def notes_md():
    if not NOTES:
        return []
    later = NOTES['later_evidence']
    out = [f'## Reading notes · {long_date(NOTES["added"])}', '', f'{NOTES["text"]} {NOTES["scope"]}', '',
           f'[Glossary]({NOTES["glossary_url"]}) · [Evidence review · {long_date(later["date"])}]({later["human_readable_url"]}) · [Evidence register in JSON]({later["register_url"]})', '']
    out += [f'- **{x["topic"]}.** {x["note"]} [Glossary note]({x["url"]})' for x in NOTES['items']]
    return out + ['']


def paragraphs(items):
    return '\n'.join('<p>' + E(x) + '</p>' for x in items)

def table_html():
    return '<div class="table-wrap"><table><thead><tr><th scope="col">Claim</th><th scope="col">Historical statement</th><th scope="col">Current disposition</th></tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + E(x) + '</td>' for x in row) + '</tr>' for row in TABLE) + '</tbody></table></div>'

def page(title, name, body):
    description = 'ENT K84 v4.8, its provisional axioms, source-specific corrections and quantum integrity pause. Universal thresholds and predictive gain remain unestablished.'
    companion = {'simulations.html': 'Simulationa/results.json', 'archive-guide.html': 'archive-links.json'}.get(name)
    if name == 'simulations.html':
        description = 'Checked simulation results, reproducible arithmetic and limits on empirical claims for Emergent Necessity Theory.'
    if name == 'archive-guide.html':
        description = 'PhilArchive and PhilPapers records linked to source-specific ENT corrections and the project reading copy on Zenodo.'
    alternate = f'<link rel="alternate" type="application/json" href="{SITE}/{companion}" title="{E(title)}">' if companion else ''
    schema = {'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': title,
              'datePublished': '2026-12-16' if companion else '2026-12-13', 'dateModified': DATE, 'url': SITE + '/' + name,
              'isPartOf': {'@type': 'WebSite', 'name': 'Emergent Necessity Theory', 'url': SITE + '/'},
              'description': description, 'about': {'@type':'ScholarlyArticle', 'identifier': K['doi'], 'url': K['url'], 'version': K['version']}, 'citation': [C['details'], Q['review_url']]}
    if name == 'simulations.html':
        schema['dateModified'] = '2026-12-19'
    if NOTES:
        schema['dateModified'] = NOTES['added']
    if name == 'paper-status.html':
        schema['dateModified'] = WEB_UPDATE['date']
    schema_text = json.dumps(schema, ensure_ascii=False).replace('</', '<\\/')
    view = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(description)}">
{alternate}<link rel="canonical" href="{SITE}/{name}"><meta property="og:url" content="{SITE}/{name}"><link rel="alternate" type="application/json" href="{SITE}/ent-claims.json" title="ENT claim-status register">
<script type="application/ld+json">{schema_text}</script>
<style>
body{{font:17px/1.65 system-ui,sans-serif;color:#1e293b;background:#fff;margin:0}}header{{background:#102b46;color:#fff;padding:1.5rem max(1rem,calc((100vw - 1080px)/2))}}header a{{color:#d5f3ff}}nav{{display:flex;gap:1.25rem;flex-wrap:wrap}}main{{max-width:1080px;margin:auto;padding:1.5rem}}h1{{line-height:1.2}}h2,h3{{line-height:1.3}}a{{color:#005b94;overflow-wrap:anywhere}}a:focus-visible{{outline:3px solid #d88b00;outline-offset:3px}}.notice{{border-left:5px solid #b86b00;background:#fff8eb;padding:1rem}}.claim,.paper{{border-top:1px solid #cbd5e1;padding-top:1rem;margin-top:2rem;scroll-margin-top:1rem}}.badge{{font-size:.9rem;background:#eef2f6;padding:.2rem .5rem}}.table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.94rem}}th,td{{border:1px solid #cbd5e1;padding:.65rem;vertical-align:top;text-align:left}}th{{background:#eef4f8}}code{{white-space:normal;overflow-wrap:anywhere}}footer{{padding:1.5rem;background:#f1f5f9}}small{{font-size:.88rem}}dt{{font-weight:650;margin-top:.75rem}}dd{{margin-left:0}}blockquote{{margin-left:0;padding-left:1rem;border-left:3px solid #cbd5e1}}li{{margin:.35rem 0}}
</style></head><body><header><h1>{E(title)}</h1><nav><a href="./">ENT home</a><a href="corrections.html">Current corrections</a><a href="paper-status.html">Every paper and finding</a><a href="simulations.html">Simulation results</a><a href="archive-guide.html">Archive guide</a><a href="glossary.html">Glossary</a><a href="ent-claims.json">Machine-readable register</a></nav></header><main>{body}</main><footer>Assessment: {DATE}, Asia/Riyadh. Historical sources and current status are separate. <a href="{REPO}">Repository and revision history</a>.</footer></body></html>'''
    return bilingual(view, name)

def locations_html(f):
    locations = []
    by_id = {p['paper_id']: p for p in DATA['papers']}
    for l in f['locations']:
        if 'paper_id' in l:
            p = by_id[l['paper_id']]
            locations.append(f'<a href="{E(p["source_urls"][0], quote=True)}">{E(p["paths"][0])}</a>: {E(l["location"])}')
        else:
            locations.append(E(l['source']) + ': ' + E(l['location']))
            if l.get('source_urls'):
                locations.append('Source links: ' + ' · '.join(f'<a href="{E(u, quote=True)}">{E(u)}</a>' for u in l['source_urls']))
    return '<br>'.join(locations)

M = DATA['mathematical_review']
RATIO_NOTE = next(row['result'] for row in M['items'] if row['id'] == 'ENT-MATH-07')
RATIO_TITLE = 'Correction to the comparison criterion · 16 December 2026'

def math_html():
    body = '<section id="mathematical-review"><h2>Mathematical review · 16 December 2026</h2>'
    body += f'<p><a href="{E(M["related_review"])}">Source equations and proofs</a> · <a href="{E(M["proof_code"])}">Reproduce the calculations</a></p>'
    for item in M['items']:
        refs = ' · '.join(f'<a href="paper-status.html#{key}">{key}</a>' for key in item['finding_ids'])
        body += f'<p id="{item["id"]}"><strong>{E(item["topic"])}.</strong> {E(item["result"])} {refs}</p>'
    return body + '</section>'

def finding_html(f):
    body = f'<article class="claim" id="{f["finding_id"]}"><h3>{E(f["finding_id"] + " — " + f["title"])}</h3><p class="badge">{E(f["classification"])} · {f["status_date"]}</p><p>{locations_html(f)}</p><dl>'
    if f['finding_id'] == 'FORMAL-UNITY-01':
        body += f'<dt>{RATIO_TITLE}</dt><dd>{E(RATIO_NOTE)} The earlier basis is retained below.</dd>'
    for label, key in [('Historical source statement', 'historical_statement_or_source_evidence'), ('Reason for correction or qualification', 'basis'), ('Current annotation', 'current_annotation'), ('Possible future update', 'future_update_rule')]:
        body += '<dt>' + E(label) + '</dt><dd>' + E(f[key]) + '</dd>'
    body += '</dl>'
    if f['finding_id'] == 'FORMAL-ROADMAP-02':
        body += ('<p><strong>Reading note · 24 December 2026.</strong> For τ_max &gt; 0 and β &gt; 0, '
                 'the diffusion factor βτ(1−τ/τ_max) is nonnegative exactly when 0 ≤ τ ≤ τ_max. '
                 'At β = 0 the factor vanishes for every finite real τ, so nonnegativity alone '
                 'places no restriction on τ in that case.</p>')
    if f['external_primary_sources']:
        body += '<p>Primary reference records: ' + ' · '.join(f'<a href="{E(u, quote=True)}">{E(u)}</a>' for u in f['external_primary_sources']) + '</p>'
    if f['finding_id'] == 'WEB-012':
        body += f'<p>{CAMBRIDGE_NOTE}</p>'
        body += f'<p><strong>Source notes · {long_date(WEB_UPDATE["date"])}</strong></p><ul>'
        for item in WEB_UPDATE['annotations']:
            body += f'<li><a href="{E(item["source"])}">{E(item["label"])}</a>. {E(item["note"])}</li>'
        body += '</ul>'
    return body + '</article>'

def numerical_html():
    out = '<h2 id="numerical-register">Numerical provenance and instrument distinctions</h2>'
    sources = {s['id']: s for s in DATA['numerical_claims']['sources']}
    for c in DATA['numerical_claims']['claims']:
        out += f'<article class="claim" id="{c["claim_id"]}"><h3>{E(c["claim_id"] + " — " + c["quantity"])}</h3>'
        if c['claim_id'] == 'ENT-Q-005':
            out += QUANTUM_NOTE
        out += '<dl>'
        fields = [('Historical value or expression', 'source_reported_values'), ('Units', 'units'), ('Source role', 'source_role'), ('Definition, where explicitly attributed', 'definition'), ('Definition scope caveat', 'source_definition_caveat'), ('Current status', 'current_status'), ('Current disposition', 'current_action'), ('Limitations', 'limitations'), ('Reproduced or derived value', 'audit_derived_value'), ('Derived replacement value', 'derived_replacement_value')]
        for label, key in fields:
            if key in c:
                value = c[key] if isinstance(c[key], str) else json.dumps(c[key], ensure_ascii=False)
                out += '<dt>' + E(label) + '</dt><dd>' + E(value) + '</dd>'
        displayed = {key for _, key in fields} | {'claim_id', 'quantity', 'sources', 'audit_assessment'}
        for key, value in c.items():
            if key not in displayed:
                value = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
                out += '<dt>' + E(key.replace('_', ' ').capitalize()) + '</dt><dd>' + E(value) + '</dd>'
        out += '</dl><p>Sources: ' + ' · '.join(f'<a href="{E(sources[k]["url"], quote=True)}">{E(k + ": " + sources[k]["title"])}</a>' for k in c['sources']) + '</p></article>'
    return out

K = DATA['current_manuscript']
Q = DATA['quantum_integrity_pause']
C = DATA['axiom_continuity']
A = DATA['review_2026_12_16']
ARCHIVE_HTML = ' · '.join(f'<del><a href="{v["url"]}">Unity {v["version"]}</a></del>' for v in reversed(K['earlier_reading']))
ARCHIVE_MD = ' · '.join(f'~~[Unity {v["version"]}]({v["url"]})~~' for v in reversed(K['earlier_reading']))
READ = f'<a href="{K["url"]}">K84 v{K["version"]} on Zenodo</a>'
NOTICE = f'''Earlier reading · {ARCHIVE_MD}  
**[Current manuscript · K84 v{K["version"]} on Zenodo]({K["url"]})**

[Simulation results]({SITE}/simulations.html) · [Archive guide]({SITE}/archive-guide.html) · [Machine-readable results]({SITE}/Simulationa/results.json)

**Quantum integrity pause · {Q["effective_from"]}.** {Q["scope"]} No replacement threshold has been assigned. [Analysis and reopening conditions]({Q["review_url"]}).

K84 treats its axioms as provisional hypotheses. The methodology tests domain-specific predictions. A confirmed failure applies to every proposition that entails the failed claim. The original thresholds and falsifiers stay on record. [Compare the axioms]({C["details"]}) · [Decisions and tests]({A["decision_record"]}) · [Previous register]({DATA["previous_release"]["url"]}).
'''

def axiom_views():
    md = ['# ENT axioms and their testable consequences', '', '16 December 2026 · AI-assisted source comparison', '', NOTICE, C['reference_scope'], '', C['rationale_scope'], '', f'[Native K84]({C["source_native"]}) · [Wiki axioms]({C["source_wiki"]}) · [Wiki foundations]({C["source_foundations"]}) · [Proofs and limits](axiom_tests.md)', '', 'Paragraph numbers follow the [native manuscript convention](falsifiers/ENT_falsification_and_prediction.md).', '']
    body = f'''<section id="axiom-continuity"><h2>How to read the axioms across versions</h2>
<p>K84 presents its axioms as provisional hypotheses. ENT proposes tests for forecasting emergence and phase transitions. A universal mechanism and additional forecasting skill each require independent evidence. No historical threshold has been changed.</p>
<p>{E(C['eligibility_rule'])}</p>
<p><a href="{C['details']}">Source comparison</a> · <a href="{C['details'].replace('axioms.md','axiom_tests.md')}">Proofs and limits of normalization</a> · <a href="{A['decision_record']}">All decisions and replication files</a></p>
<details><summary>Compare K84 A1–A4 with the historical wiki</summary><p>{E(C['rationale_scope'])}</p>'''
    for row in C['axioms']:
        heading = row['id'] + ' · ' + row['source']
        md += ['## ' + heading, '']
        body += '<h3>' + E(heading) + '</h3>'
        for label, key in [('Proposition','proposition'),('Reason to test','reason_to_test'),('Adverse evidence or limit','adverse_evidence_or_limit'),('Version difference','comparison_with_wiki')]:
            md += ['**' + label + '**', '', row[key], '']
            body += '<p><strong>' + label + '</strong> · ' + E(row[key]) + '</p>'
    md += ['## Original failure rules', '']
    for item in C['source_commitments']:
        md += ['**' + item['location'] + '**', '', item['constraint'], '']
        body += '<p><strong>' + E(item['location']) + '</strong> · ' + E(item['constraint']) + '</p>'
    md += [C['eligibility_rule'], '', C['scientific_status'], '', '[When can ENT claims be unified?](axiom_tests.md) · [Falsification matrix](falsifiers/falsifier_matrix.json)', '']
    (ROOT/'docs/integrity-2026-12-16/axioms.md').write_text('\n'.join(md))
    return body + '</details></section>'

def record_note(s):
    """Optional dated note under a record. The interpretation above it stays verbatim."""
    n = s.get('reading_note')
    if not n:
        return ''
    return (f'<p><strong>Reading note · {long_date(n["added"])}.</strong> {E(n["text"])} '
            f'<a href="{E(local(n["later_evidence_url"]))}">{E(n["later_evidence_label"])}</a> · '
            f'<a href="{E(local(n["glossary_url"]))}">Glossary note</a></p>')

def simulation_views():
    sim = json.loads((ROOT/'Simulationa/results.json').read_text())
    arc = json.loads((ROOT/'archive-links.json').read_text())
    intro = (f'<p>Earlier reading · {ARCHIVE_HTML}<br><strong>Project reading copy · {READ}</strong></p>'
             '<p>Apply corrections only where the claim, definition and inputs match. '
             '<a href="corrections.html#mathematical-review">Mathematical review</a> · '
             '<a href="corrections.html#quantum-integrity-pause">Quantum integrity pause</a> · '
             '<a href="corrections.html#axiom-continuity">Axioms and tests</a></p>')
    body = ('<section class="notice"><h2>New evidence · 19 December 2026</h2>'
            '<p>ENT-Bench v0.4 reproduced at 97.04% balanced accuracy in its synthetic test. '
            'Among 30,110 difficult synthetic cases, the composite made 1,778 fewer errors than order. '
            'A geometric mean made 801 fewer errors than the composite. '
            '<a href="evidence.html#where-combining-signals-helped">Compare all methods</a>. '
            'Two receiver simulations scored 55.77% and 77.68%, below the history baseline. '
            'Separate SERI and real EEG pilots examine pressure and waking state.</p>'
            '<p><a href="evidence.html">Read the evidence</a> · <a href="https://emergent-necessity.org/papers/ent-bench-v04/">ENT-Bench paper and 5,110 synthetic rows</a> · '
            '<a href="Simulationa/evidence-2026-12-19/evidence.json">Evidence JSON</a> · '
            f'<a href="{REPO}/tree/main/Simulationa/evidence-2026-12-19">Run the studies</a></p></section>')
    body += intro + ('<section class="notice"><h2>What the checks establish</h2><p>' + E(sim['scope']) + '</p>'
             '<p>The protein run had zero crossings. The IIT pairs were generated with a built-in relationship. '
             'The neural score has a sign constraint. The archived quantum script had a syntax error. '
             '<a href="#quantum">A later revision fixed it</a>. '
             'The original thresholds remain visible. No replacement quantum threshold or physical energy has been established.</p>'
             '<p><a href="Simulationa/results.json">Results and source hashes in JSON</a> · '
             f'<a href="{REPO}/tree/main/Simulationa">Source directory</a> · '
             '<a href="#reproduction">Reproduce the checks</a></p></section>')
    top = sim.get('reading_notes')
    if top:
        body += (f'<p id="reading-notes"><strong>Reading notes · {long_date(top["added"])}.</strong> {E(top["text"])} {E(top["scope"])} '
                 f'<a href="{E(local(top["glossary_url"]))}">Glossary</a> · '
                 f'<a href="{E(local(top["later_evidence_register"]))}">Evidence register · 19 December 2026</a></p>')
    for label, group in [('The eight archived files', sim['records']), ('Related calculations and papers', sim['related'])]:
        body += f'<h2>{label}</h2><p>' + ' · '.join(f'<a href="#{s["id"]}">{E(s["title"])}</a>' for s in group) + '</p>'
        for s in group:
            software_update = QUANTUM_NOTE if s['id'] == 'quantum' else ''
            body += (f'<section class="paper" id="{s["id"]}"><h3>{E(s["title"])}</h3>{software_update}'
                     f'<p>{E(s["interpretation"])}</p>' + record_note(s) + '<p>Review · ' +
                     ' · '.join(f'<a href="{E(u)}">{E(u.split("#")[1])}</a>' for u in s['review_urls']) +
                     '</p><p>Original sources · ' +
                     ' · '.join(f'<a href="{E(v["source_url"])}">{E(v["path"])}</a>' for v in s['sources']) + '</p></section>')
    body += ('<section id="reproduction"><h2>Reproduce the numerical checks</h2>'
             f'<p>From the <a href="{REPO}">repository</a> root, run <code>python Simulationa/check_results.py</code> with Python 3.12 and NumPy 2.3.5. '
             'The checker verifies source hashes, review links and selected arithmetic. It does not run the archived scripts against hardware or substitute synthetic observations for missing data.</p>'
             '<p>In these results a missing event time is written as <code>null</code>. A measured zero would mean an event at the initial sample.</p></section>')
    (ROOT/'simulations.html').write_text(page('ENT simulation results and corrections', 'simulations.html', body))
    version = arc['version_check']
    body = intro + (f'<section id="version-check"><h2>Identify the manuscript before quoting it</h2>'
             f'<p>{E(version["rule"])}</p><p>K84 v{E(version["version"])} · <a href="{version["reading_copy_url"]}">{E(version["reading_copy_doi"])}</a> · '
             f'<a href="{version["paper_status_url"]}">K84 annotations</a></p>'
             f'<p>SHA-256 of the project PDF · <code>{version["sha256"]}</code></p></section>'
             '<section class="notice"><h2>How to read the archive</h2>'
             f'<p>{E(arc["scope"])}</p><p>The earlier unified manuscript, <a href="#ALSENT-6">ALSENT-6</a>, differs from the '
             '<a href="paper-status.html#P-33a74b1de7">repository White Paper</a>. '
             'A later reading choice does not supply missing data or change an earlier prediction.</p>'
             '<p><a href="archive-links.json">Download the archive links in JSON</a> · '
             '<a href="paper-status.html">All 35 distinct repository PDFs and their reviews</a></p></section>'
             '<h2>PhilArchive and PhilPapers</h2><p>' +
             ' · '.join(f'<a href="#{s["id"]}">{s["id"]}</a>' for s in arc['entries']) + '</p>')
    for s in arc['entries']:
        body += (f'<section class="paper" id="{s["id"]}"><h3>{s["id"]} · {E(s["title"])}</h3>'
                 f'<p><a href="{E(s["archive_url"])}">Original {E(s["title_basis"])}</a> · '
                 f'<a href="{E(s["correction_url"])}">Related review or companion source</a></p>')
        if s.get('archive_text_url'):
            body += f'<p>PDF heading · <a href="{E(s["archive_text_url"])}">{E(s["archive_text_title"])}</a></p>'
        body += f'<p>{E(s["note"])}</p>'
        if s['related_paper_ids']:
            body += '<p>Related repository reviews · ' + ' · '.join(
                f'<a href="paper-status.html#{p}">{p}</a>' for p in s['related_paper_ids']) + '</p>'
        body += '</section>'
    (ROOT/'archive-guide.html').write_text(page('ENT archive guide and paper corrections', 'archive-guide.html', body))


def main():
    simulation_views()
    (ROOT / 'docs').mkdir(exist_ok=True)
    intro_html = f'''<p>Earlier reading · {ARCHIVE_HTML}<br><strong>Current manuscript · {READ}</strong> · 1 November 2025</p>
<section class="notice" id="quantum-integrity-pause"><h2>Quantum integrity pause · {Q['effective_from']}</h2>
<p>{E(Q['scope'])} No replacement threshold has been assigned.</p>
<p><a href="{Q['review_url']}">Quantum calculations and controls</a> · <a href="{A['evidence_recovery']}">Stage-1, DKT and STSR review</a> · <a href="{DATA['previous_release']['url']}">Previous register</a></p>
<details><summary>What would reopen a claim?</summary><p>{E(Q['review_policy'])}</p><ol>''' + ''.join('<li>'+E(x)+'</li>' for x in Q['reopening_requirements']) + '</ol></details></section>' + axiom_views()
    intro_html += f'<p class="notice"><strong>Current documentary status — {DATE}.</strong> Source-specific corrections apply alongside the preserved papers. Null physical predictions in the JSON mean not established, never zero.</p>' + paragraphs(INTRO) + notes_html()
    intro_html += math_html()
    body = intro_html + '<h2 id="current-values">What to use now</h2>' + table_html()
    body += '<h2 id="method">What a defensible new value requires</h2><ol>' + ''.join('<li>' + E(x) + '</li>' for x in DATA['future_revision_requirements']) + '</ol>'
    body += '<p><a href="paper-status.html">Read the complete per-paper and website finding register</a>, including the source location, exact correction, reasoning and future update rule. <a href="' + REPO + '/blob/main/docs/ENT_Correction_Method_2026-12-13.md">Review method and verification checkpoints</a>.</p>'
    body += numerical_html()
    (ROOT / 'corrections.html').write_text(page('ENT corrections and numerical claim status — 16 December 2026', 'corrections.html', body))

    paper_body = intro_html + '<h2>Coverage and paper index</h2><p>The original PDFs are preserved. Each link below has a companion status. Finding counts are documentary review entries; they are not counts of independently falsified principles.</p><div class="table-wrap"><table><thead><tr><th scope="col">Historical paper</th><th scope="col">Pages</th><th scope="col">Companion status</th></tr></thead><tbody>'
    md = ['# ENT paper and claim status — 13 December 2026 · updated 16 December 2026', '', NOTICE, *[x + '\n' for x in INTRO], *notes_md(), '## Every repository paper', '']
    for p in DATA['papers']:
        links = '<br>'.join(f'<a href="{E(u, quote=True)}">{E(n)}</a>' for n,u in zip(p['paths'], p['source_urls']))
        paper_body += f'<tr><td>{links}</td><td>{p["physical_pages"]}</td><td><a href="#{p["paper_id"]}">Current annotations</a></td></tr>'
        md.append('- ' + ' / '.join(f'[{n}]({u})' for n,u in zip(p['paths'], p['source_urls'])) + f' — {p["physical_pages"]} physical pages. [Dated status]({SITE}/paper-status.html#{p["paper_id"]}).')
    paper_body += '</tbody></table></div>'
    for p in DATA['papers']:
        paper_body += f'<section class="paper" id="{p["paper_id"]}"><h2>{E(p["paths"][0])}</h2><p>{E(p["current_status"])}</p><p>Baseline review recorded all {p["physical_pages"]} physical pages. SHA256: <code>{p["sha256"]}</code>. Git blob: <code>{p["git_blob"]}</code>.</p><p>Findings: '
        paper_body += ' · '.join(f'<a href="#{x}">{x}</a>' for x in p['finding_ids']) or 'No separate finding recorded; this is not a validity certificate.'
        paper_body += '</p>'
        for title, urls in [('Simulation results', p['related_result_urls']), ('Related archive records', p['related_archive_guide_urls'])]:
            if urls:
                paper_body += f'<p>{title} · ' + ' · '.join(f'<a href="{E(u)}">{E(u.split("#")[-1])}</a>' for u in urls) + '</p>'
        if p['numerical_claim_ids']:
            paper_body += '<p>Related numerical entries: ' + ' · '.join(f'<a href="corrections.html#{x}">{x}</a>' for x in p['numerical_claim_ids']) + '</p>'
        paper_body += '</section>'
    paper_body += '<h2 id="external-versions">External versions and access limits</h2>'
    md += ['', '## External versions and limits', '']
    for item in DATA['external_versions']:
        if item.get('is_current_manuscript') is False:
            paper_body += f'<p>Archive · <del><a href="{item["url"]}">{E(item["source_id"])}</a></del> · {E(item["review_status"])}<br>Current manuscript · {READ}</p>'
            md.append(f'- Archive · ~~[{item["source_id"]}]({item["url"]})~~ · {item["review_status"]}  \n  Current manuscript · [K84 v4.8]({K["url"]})')
            continue
        paper_body += f'<p><a href="{E(item["url"], quote=True)}">{E(item["source_id"])}</a>: {E(item["review_status"])}</p>'
        md.append(f'- [{item["source_id"]}]({item["url"]}): {item["review_status"]}')
    paper_body += '<h2 id="findings">Source-specific findings</h2>'
    md += ['', '## Source-specific findings', '']
    for f in DATA['findings']:
        paper_body += finding_html(f)
        md += [f'### {f["finding_id"]} — {f["title"]}', '']
        if f['finding_id'] == 'FORMAL-UNITY-01':
            md += [f'> **{RATIO_TITLE}.** {RATIO_NOTE} The earlier FORMAL-UNITY-01 basis is retained below.', '']
        md += [f'**Status:** {f["classification"]}. **Assessment:** {f["status_date"]}.', '', '**Locations:** ' + json.dumps(f['locations'], ensure_ascii=False), '', '**Historical source:** ' + f['historical_statement_or_source_evidence'], '', '**Basis:** ' + f['basis'], '', '**Current annotation:** ' + f['current_annotation'], '', '**Possible future update:** ' + f['future_update_rule'], '']
        if f['external_primary_sources']:
            md += ['**Primary reference records:** ' + ' · '.join(f'[{u}]({u})' for u in f['external_primary_sources']), '']
        if f['finding_id'] == 'WEB-012':
            md += [CAMBRIDGE_NOTE, '']
            md += [f'**Source notes · {long_date(WEB_UPDATE["date"])}**', '']
            for item in WEB_UPDATE['annotations']:
                md.append(f'- [{item["label"]}]({item["source"]}). {item["note"]}')
            md.append('')
    (ROOT / 'paper-status.html').write_text(page('ENT paper-by-paper corrections and evidence status', 'paper-status.html', paper_body))
    (ROOT / 'docs/ENT_Paper_Status_2026-12-13.md').write_text('\n'.join(md) + '\n')
    overview = ['# ENT public corrections — 13 December 2026 · updated 16 December 2026', '', NOTICE, *[x + '\n' for x in INTRO], *notes_md(), '## Current numerical disposition', '', '| Claim | Historical statement | Current disposition |', '|---|---|---|']
    overview += ['| ' + ' | '.join(row) + ' |' for row in TABLE]
    overview += ['', '## Mathematical review · 16 December 2026', '', f'[Source equations and proofs]({M["related_review"]}) · [Reproduce the calculations]({M["proof_code"]})', '']
    overview += [f'- **{item["topic"]}.** {item["result"]}' for item in M['items']]
    overview += ['', '## Evidence and exact source locations', '', f'- [Complete paper and claim register]({SITE}/paper-status.html)', f'- [Numerical provenance by claim]({SITE}/corrections.html#numerical-register)', f'- [Machine-readable record](../ent-claims.json)', '- [Method and verification checkpoints](ENT_Correction_Method_2026-12-13.md)', '', '## Future numerical revisions', '']
    overview += [f'{i}. {x}' for i,x in enumerate(DATA['future_revision_requirements'],1)]
    overview += ['', '## Preservation and interpretation', '', DATA['history_policy'], '', DATA['scientific_boundary'], '', 'A possible future repair is explicitly prospective. It is not evidence that the historical computation used that repair. A correction must not be described as independent empirical validation.', '']
    (ROOT / 'docs/ENT_Public_Corrections_2026-12-13.md').write_text('\n'.join(overview))

if __name__ == '__main__':
    main()
