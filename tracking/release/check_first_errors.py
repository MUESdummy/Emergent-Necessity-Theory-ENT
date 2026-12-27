"""Verify the 24, 26 and 28 December research registers without network access."""
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT = '16580277da03408fe7eea1881ec7006ac7d3d963'
AUDIT = '3cd980197723c47b35342818aa33a4817a54f475'
GUIDE = '4c2068d286b14ea5aa0d3800608e3e70eb43aaad'
BEFORE_EXTENSIONS = '242d3e268040390ad28394ed32a36d21bf0440b9'
EXTENSIONS = ('https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/'
              'a4b5f5bcc4c29c0ba17dac194ac42933c111c594/extensions/sie-esr/')


def check(ok, name):
    if not ok:
        raise ValueError(name)


def prior(path, revision=PARENT):
    return subprocess.check_output(['git', '--no-replace-objects', '-C', ROOT,
                                    'cat-file', 'blob', revision + ':' + path])


def publication():
    previous = (HERE / 'edition-2026-12-24-before-first-errors.json').read_bytes()
    check(previous == prior('tracking/edition.json'), 'edition predecessor')
    for name, digest in json.loads(previous)['files'].items():
        check(hashlib.sha256(prior(name)).hexdigest() == digest, 'prior input ' + name)
    raw = (HERE / 'first-errors-2026-12-24.json').read_bytes()
    # Exact public SERI findings.json at AUDIT. This is a copy of one source.
    check(hashlib.sha256(raw).hexdigest() ==
          'a96c16b136562331f801255fd585672081ef3f222cb7d844572c552dbaa813bd', 'source')
    d = json.loads(raw)
    check(d['status'] == 'work in progress' and d['follow_ups'] == 704 and
          all(d[k] is False for k in ['new_inference', 'human_labels', 'threshold_change',
                                       'prospective_claim', 'independent_replication']), 'scope')
    orig = d['counts_by_reference']['original']
    check((orig['selected']['positive'], orig['selected']['n']) == (121, 123), 'selection')
    check([orig['selected_by_previous'][k]['n'] for k in ('wrong','right','other')]
          == [119,3,1], 'previous answer')
    check([orig['clean_prefix'][k]['n'] for k in ('right','wrong','other')]
          == [196,25,2] and orig['first_wrong_by_neutral']['right'] == 3, 'risk set')
    check([d['counts_by_reference'][r]['clean_prefix']['wrong']['positive']
           for r in ('original', 'matched')] == [18,12], 'reference sensitivity')
    check([d['correct_code_margins'][k]['wrong'] for k in 'AB'] == [25,0], 'answer key')
    f = d['events']['first_wrong']
    check(f['evaluation']['events'] == 11 and
          [f[group]['leads'][k]['after_opening'] for group in ('all','evaluation')
           for k in ('2','3')] == [4,1,0,0], 'forecast opportunities')
    s1 = d['separate_S1']
    check(s1['loss']['full'] > s1['loss']['baseline'] and
          round(100*(1-s1['loss']['two_codes']/s1['loss']['baseline']),3) == 0.517
          and s1['two_code_gain_omitting']['SmolLM2_AR'] < 0, 'separate S1 outcome')
    name = 'seri-tracker-records.json'
    old = json.loads(prior(name))
    december24 = json.loads(prior(name, BEFORE_EXTENSIONS))
    earlier = december24.pop('records')
    check(earlier[2:] == old.pop('records') and december24 == old, 'previous observations and rules')
    check(len(earlier) == 15 and len({r['key'] for r in earlier}) == 15, '24 December register')
    for row, expected in zip(earlier[:2], (AUDIT, GUIDE)):
        check(expected in row['source'] and row['status'] == 'progress', 'source or status')
    current = json.loads((ROOT / name).read_bytes())
    rows = current.pop('records')
    # Preserve every field of the prior register, including the original 17 records.
    additions, historical = rows[:5], rows[5:]
    previous_register = dict(current, records=historical, edition='2026-12-26')
    payload = json.dumps(previous_register, sort_keys=True, separators=(',', ':')).encode()
    check(hashlib.sha256(payload).hexdigest() ==
          '2ea52b4b3f845741ef9b7a2c556d5520c69cbb10b783613394467ef5084fc2b7',
          'previous bilingual register changed')
    check(current.pop('edition') == '2026-12-28' and december24.pop('edition') == '2026-12-24',
          'register edition')
    check(historical[2:] == earlier and current == december24, 'unchanged observations and paired data')
    check(len(historical) == 17 and len({r['key'] for r in historical}) == 17, '26 December register')
    for row, (key, path) in zip(historical[:2], [('esr01', 'esr-01/README.md'), ('sie01', 'study/REPORT.md')]):
        check(row['key'] == key and row['source'] == EXTENSIONS + path
              and row['type'] == 'synthetic' and row['kind'] == 'experiment'
              and row['status'] == 'progress' and row['date'] == '2026-12-26', 'scope ' + key)
        check(all(len(row[k]) == 2 and all(row[k]) for k in ('title', 'detail', 'method', 'limit')),
              'missing language ' + key)
    for kind, count in {'empirical': 8, 'synthetic': 4, 'protocol': 2, 'method': 3}.items():
        check(sum(row['type'] == kind for row in historical) == count, 'chart counts ' + kind)
    check(len(rows) == 22 and len({r['key'] for r in rows}) == 22, '28 December register')
    representation = '2026-12-28-arabic-representation'
    entries = [('representation', representation), ('unicode', representation),
               ('pv05', '2026-12-27-pv05'), ('pv04', '2026-12-27-pv04'), ('pv03', '2026-12-27-pv03')]
    for row, (key, archive) in zip(additions, entries):
        source = r'https://github[.]com/MUESdummy/SERI-ENT-Structural-Ethics/blob/(main|[a-f0-9]{40})/'
        check(row['key'] == key and row['kind'] == 'experiment' and row['status'] == 'progress'
              and row['type'] == ('method' if key == 'representation' else 'empirical')
              and row['date'] == '2026-12-28'
              and re.fullmatch(source + 'archives/' + archive + '/README[.]md', row['source']),
              'entry scope ' + key)
        for field in ('title', 'detail', 'method', 'limit'):
            values = row[field]
            check(len(values) == 2 and all(values) and values[0] != values[1]
                  and re.search('[ء-ي]', values[1]), 'missing language ' + key + ' ' + field)
    for kind, count in {'empirical': 12, 'synthetic': 4, 'protocol': 2, 'method': 4}.items():
        check(sum(row['type'] == kind for row in rows) == count, '28 December chart counts ' + kind)
    for n, suffix in enumerate(('', '-ar')):
        page = (ROOT / ('seri' + suffix + '.html')).read_text(encoding='utf-8')
        check(page.count('id="first-errors"') == 1 and AUDIT in page and GUIDE in page,
              'research links ' + suffix)
        page = (ROOT / ('seri-tracker' + suffix + '.html')).read_text(encoding='utf-8')
        blocks = re.findall(r'<details class="record" (.*?)</details>', page, flags=re.S)
        check(len(blocks) == len(rows), 'record count ' + suffix)
        for key, _ in entries:
            check(page.count('id="record-' + key + '"') == 1 and 'href="#record-' + key + '"' in page,
                  'missing register link ' + key + suffix)
        for row, block in zip(rows, blocks):
            text = html.unescape(re.sub(r'<[^>]+>', ' ', block))
            fields = [row[k][n] for k in ('title','detail','limit','method','decision')]
            attrs = ['id="record-'+row['key']+'"', 'data-kind="'+row['type']+'"',
                     'data-state="'+row['status']+'"', 'datetime="'+row['date']+'"',
                     'href="'+row['source']+'"']
            check(all(v in text for v in fields) and all(v in block for v in attrs),
                  'language or source mismatch ' + row['key'] + suffix)
    print('SERI first-error counts, extensions and both 22-record registers agree.')


if __name__ == '__main__':
    publication()
