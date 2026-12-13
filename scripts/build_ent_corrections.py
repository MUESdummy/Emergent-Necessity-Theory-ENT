"""Render human-readable correction views from ent-claims.json (standard library only).

Run from any directory. Generated files must be committed with the register.
This script changes documentation only; it does not fit or recalibrate ENT.
"""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'ent-claims.json').read_text())
SITE = 'https://emergent-necessity.org'
REPO = 'https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT'
DATE = DATA['assessment_date']
E = html.escape

INTRO = DATA['public_intro']
TABLE = DATA['public_summary_table']


def paragraphs(items):
    return '\n'.join('<p>' + E(x) + '</p>' for x in items)

def table_html():
    return '<div class="table-wrap"><table><thead><tr><th scope="col">Claim</th><th scope="col">Historical statement</th><th scope="col">Current disposition</th></tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + E(x) + '</td>' for x in row) + '</tr>' for row in TABLE) + '</tbody></table></div>'

def page(title, name, body):
    description = 'Dated, source-specific ENT corrections with preserved papers, numerical provenance, evidence status and limits.'
    schema = {'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': title,
              'datePublished': DATE, 'dateModified': DATE, 'url': SITE + '/' + name,
              'isPartOf': {'@type': 'WebSite', 'name': 'Emergent Necessity Theory', 'url': SITE + '/'},
              'description': description}
    schema_text = json.dumps(schema, ensure_ascii=False).replace('</', '<\\/')
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(description)}">
<link rel="canonical" href="{SITE}/{name}"><link rel="alternate" type="application/json" href="{SITE}/ent-claims.json" title="ENT claim-status register">
<script type="application/ld+json">{schema_text}</script>
<style>
body{{font:17px/1.65 system-ui,sans-serif;color:#1e293b;background:#fff;margin:0}}header{{background:#102b46;color:#fff;padding:1.5rem max(1rem,calc((100vw - 1080px)/2))}}header a{{color:#d5f3ff}}nav{{display:flex;gap:1.25rem;flex-wrap:wrap}}main{{max-width:1080px;margin:auto;padding:1.5rem}}h1{{line-height:1.2}}h2,h3{{line-height:1.3}}a{{color:#005b94;overflow-wrap:anywhere}}a:focus-visible{{outline:3px solid #d88b00;outline-offset:3px}}.notice{{border-left:5px solid #b86b00;background:#fff8eb;padding:1rem}}.claim,.paper{{border-top:1px solid #cbd5e1;padding-top:1rem;margin-top:2rem;scroll-margin-top:1rem}}.badge{{font-size:.9rem;background:#eef2f6;padding:.2rem .5rem}}.table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.94rem}}th,td{{border:1px solid #cbd5e1;padding:.65rem;vertical-align:top;text-align:left}}th{{background:#eef4f8}}code{{white-space:normal;overflow-wrap:anywhere}}footer{{padding:1.5rem;background:#f1f5f9}}small{{font-size:.88rem}}dt{{font-weight:650;margin-top:.75rem}}dd{{margin-left:0}}blockquote{{margin-left:0;padding-left:1rem;border-left:3px solid #cbd5e1}}li{{margin:.35rem 0}}
</style></head><body><header><h1>{E(title)}</h1><nav><a href="./">ENT home</a><a href="corrections.html">Current corrections</a><a href="paper-status.html">Every paper and finding</a><a href="ent-claims.json">Machine-readable register</a></nav></header><main>{body}</main><footer>Assessment: {DATE}, Asia/Riyadh. Historical sources and current status are separate. <a href="{REPO}">Repository and revision history</a>.</footer></body></html>'''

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

def finding_html(f):
    body = f'<article class="claim" id="{f["finding_id"]}"><h3>{E(f["finding_id"] + " — " + f["title"])}</h3><p class="badge">{E(f["classification"])} · {DATE}</p><p>{locations_html(f)}</p><dl>'
    for label, key in [('Historical source statement', 'historical_statement_or_source_evidence'), ('Reason for correction or qualification', 'basis'), ('Current annotation', 'current_annotation'), ('Possible future update', 'future_update_rule')]:
        body += '<dt>' + E(label) + '</dt><dd>' + E(f[key]) + '</dd>'
    body += '</dl>'
    if f['external_primary_sources']:
        body += '<p>Primary reference records: ' + ' · '.join(f'<a href="{E(u, quote=True)}">{E(u)}</a>' for u in f['external_primary_sources']) + '</p>'
    return body + '</article>'

def numerical_html():
    out = '<h2 id="numerical-register">Numerical provenance and instrument distinctions</h2>'
    sources = {s['id']: s for s in DATA['numerical_claims']['sources']}
    for c in DATA['numerical_claims']['claims']:
        out += f'<article class="claim" id="{c["claim_id"]}"><h3>{E(c["claim_id"] + " — " + c["quantity"])}</h3><dl>'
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

def main():
    (ROOT / 'docs').mkdir(exist_ok=True)
    intro_html = f'<p class="notice"><strong>Current documentary status — {DATE}.</strong> Source-specific corrections apply alongside the preserved papers. Null physical predictions in the JSON mean not established, never zero.</p>' + paragraphs(INTRO)
    body = intro_html + '<h2 id="current-values">What to use now</h2>' + table_html()
    body += '<h2 id="method">What a defensible new value requires</h2><ol>' + ''.join('<li>' + E(x) + '</li>' for x in DATA['future_revision_requirements']) + '</ol>'
    body += '<p><a href="paper-status.html">Read the complete per-paper and website finding register</a>, including the source location, exact correction, reasoning and future update rule. <a href="' + REPO + '/blob/main/docs/ENT_Correction_Method_2026-12-13.md">Review method and verification checkpoints</a>.</p>'
    body += numerical_html()
    (ROOT / 'corrections.html').write_text(page('ENT corrections and numerical claim status — 13 December 2026', 'corrections.html', body))

    paper_body = intro_html + '<h2>Coverage and paper index</h2><p>The original PDFs are preserved. Each link below has a companion status. Finding counts are documentary review entries; they are not counts of independently falsified principles.</p><div class="table-wrap"><table><thead><tr><th scope="col">Historical paper</th><th scope="col">Pages</th><th scope="col">Companion status</th></tr></thead><tbody>'
    md = ['# ENT paper and claim status — 13 December 2026', '', *[x + '\n' for x in INTRO], '## Every repository paper', '']
    for p in DATA['papers']:
        links = '<br>'.join(f'<a href="{E(u, quote=True)}">{E(n)}</a>' for n,u in zip(p['paths'], p['source_urls']))
        paper_body += f'<tr><td>{links}</td><td>{p["physical_pages"]}</td><td><a href="#{p["paper_id"]}">Current annotations</a></td></tr>'
        md.append('- ' + ' / '.join(f'[{n}]({u})' for n,u in zip(p['paths'], p['source_urls'])) + f' — {p["physical_pages"]} physical pages. [Dated status]({SITE}/paper-status.html#{p["paper_id"]}).')
    paper_body += '</tbody></table></div>'
    for p in DATA['papers']:
        paper_body += f'<section class="paper" id="{p["paper_id"]}"><h2>{E(p["paths"][0])}</h2><p>{E(p["current_status"])}</p><p>All {p["physical_pages"]} physical pages read. SHA256: <code>{p["sha256"]}</code>. Git blob: <code>{p["git_blob"]}</code>.</p><p>Findings: '
        paper_body += ' · '.join(f'<a href="#{x}">{x}</a>' for x in p['finding_ids']) or 'No separate finding recorded; this is not a validity certificate.'
        paper_body += '</p>'
        if p['numerical_claim_ids']:
            paper_body += '<p>Related numerical entries: ' + ' · '.join(f'<a href="corrections.html#{x}">{x}</a>' for x in p['numerical_claim_ids']) + '</p>'
        paper_body += '</section>'
    paper_body += '<h2 id="external-versions">External versions and access limits</h2>'
    md += ['', '## External versions and limits', '']
    for item in DATA['external_versions']:
        paper_body += f'<p><a href="{E(item["url"], quote=True)}">{E(item["source_id"])}</a>: {E(item["review_status"])}</p>'
        md.append(f'- [{item["source_id"]}]({item["url"]}): {item["review_status"]}')
    paper_body += '<h2 id="findings">Source-specific findings</h2>'
    md += ['', '## Source-specific findings', '']
    for f in DATA['findings']:
        paper_body += finding_html(f)
        md += [f'### {f["finding_id"]} — {f["title"]}', '', f'**Status:** {f["classification"]}. **Assessment:** {DATE}.', '', '**Locations:** ' + json.dumps(f['locations'], ensure_ascii=False), '', '**Historical source:** ' + f['historical_statement_or_source_evidence'], '', '**Basis:** ' + f['basis'], '', '**Current annotation:** ' + f['current_annotation'], '', '**Possible future update:** ' + f['future_update_rule'], '']
        if f['external_primary_sources']:
            md += ['**Primary reference records:** ' + ' · '.join(f'[{u}]({u})' for u in f['external_primary_sources']), '']
    (ROOT / 'paper-status.html').write_text(page('ENT paper-by-paper corrections and evidence status', 'paper-status.html', paper_body))
    (ROOT / 'docs/ENT_Paper_Status_2026-12-13.md').write_text('\n'.join(md) + '\n')
    overview = ['# ENT public corrections — 13 December 2026', '', *[x + '\n' for x in INTRO], '## Current numerical disposition', '', '| Claim | Historical statement | Current disposition |', '|---|---|---|']
    overview += ['| ' + ' | '.join(row) + ' |' for row in TABLE]
    overview += ['', '## Evidence and exact source locations', '', f'- [Complete paper and claim register]({SITE}/paper-status.html)', f'- [Numerical provenance by claim]({SITE}/corrections.html#numerical-register)', f'- [Machine-readable record](../ent-claims.json)', '- [Method and verification checkpoints](ENT_Correction_Method_2026-12-13.md)', '', '## Future numerical revisions', '']
    overview += [f'{i}. {x}' for i,x in enumerate(DATA['future_revision_requirements'],1)]
    overview += ['', '## Preservation and interpretation', '', DATA['history_policy'], '', DATA['scientific_boundary'], '', 'A possible future repair is explicitly prospective. It is not evidence that the historical computation used that repair. A correction must not be described as independent empirical validation.', '']
    (ROOT / 'docs/ENT_Public_Corrections_2026-12-13.md').write_text('\n'.join(overview))

if __name__ == '__main__':
    main()
