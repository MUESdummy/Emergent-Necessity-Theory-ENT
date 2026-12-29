"""Check the independently pinned public supplement and both language routes offline."""
from hashlib import sha256
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
BASE = 'https://github.com/MUESdummy/ihkam-lang/blob/main/reference/'
DIGESTS = {'results.json':'294cf207e07e78367e8925c0cc1c3cf72e1d287b5435f139450472082e3bf2d8', 'metadata.jsonld':'6055dd3712cc388959ba7d1c4cb4b3fe5ce7e87bc82b900f1a9d2fbefbbdf7ff'}


def check(ok, label):
    if not ok:
        raise ValueError('Review required for ' + label)


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def verify():
    edition = json.loads(read('tracking/edition.json'))
    site = edition['project'] == 'ENT'
    check(site or edition['project'] == 'SERI', 'project')
    where = 'ihkam-' if site else 'extensions/ihkam/review/'
    for name, digest in DIGESTS.items():
        check(sha256((ROOT / (where+name)).read_bytes()).hexdigest() == digest, name)
    data = json.loads(read(where+'results.json'))
    check(data['protected_comparisons'] == {'held':8, 'adjudicated':0} and
          data['return_check']['measured_accuracy'] is None and not data['seri_scoring_changed'],
          'scope')
    status = edition['ihkam_notice']
    check(status['public_testing_target'] == 'SERI / PV-05' and
          not any(status[k] for k in ('deployment_ready', 'external_testing_open',
                                     'seri_scoring_changed', 'prototype_public')), 'status')
    if not site:
        extension = json.loads(read('extensions/ihkam/status.json'))
        check(extension['current_public_exercise']['id'] == 'PV-05' and
              not any(extension[k] for k in ('validated','prototype_public','changes_seri_scoring',
                                            'external_testing_open','deployment_ready')), 'SERI scope')
        check(extension['review']['publication'] == status['publication'], 'study identity')
    for lang, suffix in [('en',''),('ar','-ar')]:
        urls = [BASE + key + '.' + lang + '.md' for key in
                ('nazm','extrapolations','review/sources','review/results')]
        pages = [read('llms.txt')]
        if site:
            page = read('seri'+suffix+'.html')
            article = page.split('<article id="ihkam"',1)[1].split('</article>',1)[0]
            check(page.index('pv05/TRY.md') < page.index('<article id="ihkam"'), 'public testing order')
            meta = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',page,re.S)[1])
            web = next(x for x in meta['@graph'] if x['@type']=='WebPage')
            check(web['inLanguage']==lang and web['hasPart']['inLanguage']==lang, 'language')
            pages += [article,json.dumps(web['hasPart']['subjectOf'])]
            tracker = read('seri-tracker'+suffix+'.html')
            check(BASE+'review/results.'+lang+'.md' in tracker and 'PV-05' in tracker, 'tracker links')
        else:
            pages += [read('README.md'),read('extensions/ihkam/README.md'),
                      read('codemeta.json'),read('extensions/ihkam/status.json')]
        for page in pages:
            check(all(url in page for url in urls), 'bilingual links '+lang)
        for page in pages[:2]:
            check(all(x in page for x in ('26/28','27/50','800/17,932','400','PV-05')), 'counts '+lang)
    print('Public research scope, aggregate digests and language destinations agree.')


if __name__ == '__main__':
    verify()
