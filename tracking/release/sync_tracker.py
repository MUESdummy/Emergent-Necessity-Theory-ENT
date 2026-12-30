"""Build a public SERI change set. No credentials or GitHub writes.
Run with Python 3.11+, curl and an empty output directory. See SYNC.md.
"""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import time

S = 'MUESdummy/SERI-ENT-Structural-Ethics'
E = 'MUESdummy/Emergent-Necessity-Theory-ENT'
I = 'MUESdummy/ihkam-lang'
REPOS = {'s':S, 'e':E, 'i':I}
WEB = 'https://emergent-necessity.org/'
FEED = 'seri-tracker-feed.json'
SOURCES = 'seri-tracker-sources.json'
EDITION = 'tracking/edition.json'
REG = 'seri-tracker-records.json'
PAIRS = 'seri-tracker-pairs.json'
PAGES = ['seri.html', 'seri-ar.html', 'seri-tracker.html', 'seri-tracker-ar.html']
SECTIONS = {'overview','evidence','arabic','topics','measures','method','validation','sources'}
WATCH = {
    "arGuide": "archive/languages/arabic/README.md",
    "tests": "CONTRIBUTING.md",
    "research": "README.md",
    "paired": "archives/2026-12-19-paired/README.md",
    "joint": "archives/2026-12-19-sampling/joint.json",
    "forecast": "archives/2026-12-19-sampling/forecast.csv",
    "errors": "archives/2026-12-19-paired/counts.csv",
    "s1": "archives/2026-12-19-s1/losses.csv",
    "sensitivity": "archives/2026-12-18-methods/findings.json",
    "excluded": "archives/2026-12-18-methods/EXCLUSIONS.md",
    "synthetic": "papers/ent-bench-v04/paper.md",
    "schema": "schema/seri_v0_1_log.schema.json",
    "code": "seri_harness.py"
}
ROOTS = {'CONTRIBUTING.md','README.md','CITATION.cff','REPRODUCE.md','RESEARCH_STATUS.md',
         'TRACKING.md','codemeta.json','llms.txt','requirements.txt','seri_harness.py','archives/README.md'}
GROUPS = {'archive/languages','extensions','papers','release','schema','scripts','examples','tests'}
DRAFT_FILES = {'README.md','README.ar.md','CITATION.cff','CONTRIBUTING.md','llms.txt',
               'metadata.jsonld','SHA256SUMS','reference/metadata.jsonld','reference/integrity.json',
               'reference/SHA256SUMS','tools/verify_publication.py','.github/workflows/publication.yml'}
DRAFT_GROUPS = {'spec','reference','reference/review','schema','examples','brand','research','research/reader-13','research/reader-18'}
KEYS = set(WATCH) | {'en','ar'} | {lang+'.'+x for lang in ('en','ar') for x in SECTIONS}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def unambiguous(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'duplicate JSON field')
    return obj


def parse(data):
    return json.loads(data, object_pairs_hook=unambiguous, parse_constant=lambda _: require(False, 'number'))


def encode(x):
    return (json.dumps(x, ensure_ascii=False, indent=2, allow_nan=False)+'\n').encode()


def digest(data):
    return sha256(data).hexdigest()


def git_id(data):
    return sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def oid(x):
    return type(x) is str and bool(re.fullmatch('[a-f0-9]{40}', x))


def instant(s):
    dt = datetime.fromisoformat(s.replace('Z', '+00:00'))
    require(dt.tzinfo and dt.isoformat(timespec='milliseconds').replace('+00:00','Z') == s and
            s.endswith('Z') and dt <= datetime.now(timezone.utc), 'invalid observation time')
    return dt


def validate(r):
    require(set(r)=={'version','revision','observed','fingerprints','changes'} and
            type(r['version']) is int and r['version']==1, 'feed schema')
    n, hashes, events = r['revision'], r['fingerprints'], r['changes']
    require(type(n) is int and 1 <= n <= 2**53-1 and type(events) is list and
            len(events)==min(60,n-1), 'revision sequence')
    require(set(hashes)==KEYS and all(re.fullmatch('[a-f0-9]{64}',v) for v in hashes.values()), 'fingerprints')
    instant(r['observed'])
    for i,item in enumerate(events):
        require(set(item)=={'revision','observed','keys'} and type(item['revision']) is int
                and item['revision']==n-i, 'event identity')
        instant(item['observed'])
        require(item['observed']==r['observed'] if i==0 else item['observed']<events[i-1]['observed'], 'clock')
        ks = item['keys']
        require(type(ks) is list and ks and len(set(ks))==len(ks) and set(ks)<=KEYS, 'event keys')


def transition(base, candidate, measurements):
    for r in (base, candidate):
        validate(r)
    require(candidate['fingerprints']==measurements, 'collector differs from independent capture')
    if base == candidate:
        return
    gap = candidate['revision']-base['revision']
    require(0 < gap <= 60, 'same revision conflict or history gap')
    delta = {k for k in KEYS if measurements[k]!=base['fingerprints'][k]}
    events = candidate['changes']
    require(events[gap:] == base['changes'][:60-gap] and
            events[gap-1]['observed'] > base['observed'], 'history fork')
    named = set().union(*(e['keys'] for e in events[:gap]))
    require(named==delta if gap==1 else delta<=named, 'incorrect change set')


def sections(data, lang):
    def clean(x):
        return ' '.join(re.sub('<[^>]*>',' ',x).replace('&nbsp;',' ').replace('&amp;','&').split())
    main = data.decode().split('<main',1)[1].split('</main>',1)[0]
    result, rows = {}, []
    for key,raw in re.findall(r'<section\b[^>]*?\bid=["\x27]([\w-]+)["\x27][^>]*>(.*?)</section>',main,re.S):
        links = re.findall(r'href=["\x27]([^"\x27]+)["\x27]',raw)
        links = [re.sub(r'^([^:#]+)\.html(?=#|$)',lambda m:'/' if m[1]=='index' else '/'+m[1],u) for u in links]
        h = digest((clean(raw)+' '+' '.join(links)).encode())
        heading = clean(re.search('<h2[^>]*>(.*?)</h2>',raw,re.S)[1])
        rows.append(dict(id=key,heading=heading,hash=h))
        result[lang+'.'+key] = h
    require(len(rows)==8 and {row['id'] for row in rows}==SECTIONS, 'monitored sections')
    result[lang] = digest(json.dumps(rows, ensure_ascii=False, separators=(',',':')).encode())
    return result


def selected(repo, path, kind):
    # Allowlisted public documents and Git subtrees only. Never retrieve the
    # contents of new studies or use filenames as public natural-language claims.
    if repo=='s':
        if kind=='tree':
            return path in GROUPS or bool(re.fullmatch(r'archives/20\d\d-\d\d-\d\d-[a-z][a-z0-9-]{0,85}',path))
        return kind=='blob' and path in ROOTS
    if repo=='i':
        return (kind=='tree' and path in DRAFT_GROUPS) or (kind=='blob' and path in DRAFT_FILES)
    return repo=='e' and kind=='blob' and (path in (REG, PAIRS, 'seri-reader-13.json', 'seri-reader-18.json', 'seri-reader-18.css',
        'index.html','ar.html','seri-public-check.js','seri-window.js', *PAGES, 'seri-foundation-04.json',
        'seri-foundation-04.html','seri-foundation-04-ar.html','llms.txt') or
        bool(re.fullmatch(r'docs/wiki/SERI-[A-Za-z0-9-]+\.md',path)))


def inventory(tree_s, tree_e, tree_i):
    index = {}
    for repo, tree in (('s',tree_s),('e',tree_e),('i',tree_i)):
        for p,item in tree.items():
            kind = item['type']
            if not selected(repo,p,kind):
                continue
            modes = ('040000',) if kind=='tree' else ('100644','100755')
            require(oid(item['sha']) and item['mode'] in modes, 'invalid source')
            index[repo+'/'+kind+'/'+p]=item['sha']
    require(all('s/blob/'+p in index for p in ROOTS) and 's/tree/extensions' in index
            and 'e/blob/'+REG in index and any(k.startswith('s/tree/archives/') for k in index),'incomplete index')
    require({'i/blob/README.md','i/blob/README.ar.md','i/blob/metadata.jsonld',
             'i/tree/spec','i/tree/reference'} <= index.keys(), 'incomplete public draft')
    return dict(sorted(index.items()))


def check_index(obj):
    require(set(obj)=={'schema','revision','pins','index','recent'} and type(obj['schema']) is int
            and obj['schema']==1 and type(obj['revision']) is int and obj['revision']>0, 'index format')
    require(set(obj['pins']) in ({'s','e'},set(REPOS)) and all(oid(v) for v in obj['pins'].values()), 'index pins')
    for key,v in obj['index'].items():
        repo,kind,p = key.split('/',2)
        require(repo in obj['pins'] and selected(repo,p,kind) and oid(v),'index source')
    require(isinstance(obj['recent'],list) and len(obj['recent'])<=60,'index length')
    for change in obj['recent']:
        require(set(change)=={'key','ref','action','at'} and oid(change['ref']) and
                change['action'] in ('added','modified','removed'), 'index event')
        instant(change['at'])
        repo,kind,p = change['key'].split('/',2)
        require(repo in obj['pins'] and selected(repo,p,kind),'index destination')


def advance(old, new_index, pins, revision, stamp):
    check_index(old)
    require(set(pins)==set(REPOS) and all(oid(v) for v in pins.values()), 'invalid pins')
    require(revision>=old['revision'], 'index rollback')
    events = []
    for key in sorted(set(old['index']) | set(new_index)):
        if old['index'].get(key)==new_index.get(key):
            continue
        # Introducing coverage is a baseline, not a claim about when a document appeared.
        if 'i' not in old['pins'] and key.startswith('i/'):
            continue
        action = 'removed' if key not in new_index else 'added' if key not in old['index'] else 'modified'
        ref = (old if action=='removed' else {'pins':pins})['pins'][key[0]]
        events.append(dict(key=key, ref=ref, action=action, at=stamp))
    if new_index==old['index'] and revision==old['revision']:
        return old
    obj = dict(schema=1,revision=revision,pins=pins,index=new_index,recent=(events+old['recent'])[:60])
    check_index(obj)
    return obj

def download(url):
    # No credential, no redirect and no configuration inherited from a curl profile.
    cmd = ['curl','-q','--proto','=https','-sS','--fail','--compressed','--connect-timeout','7',
           '--max-time','22','--max-filesize','5000000','-H','Cache-Control: no-cache',
           '-w','%{http_code}',url]
    for attempt in range(2):
        result = subprocess.run(cmd,capture_output=True)
        if result.returncode==0 and result.stdout[-3:]==b'200':
            return result.stdout[:-3]
        if not attempt:
            time.sleep(2)
    raise ValueError('public read failed at '+url.split('?')[0])


def api(repo,path):
    return parse(download('https://api.github.com/repos/'+repo+path))


def head(repo):
    r=api(repo,'/git/ref/heads/main')
    require(r['ref']=='refs/heads/main' and r['object']['type']=='commit' and oid(r['object']['sha']), 'main identity')
    return r['object']['sha']


def get_tree(repo, pin):
    key = next(k for k,r in REPOS.items() if r==repo)
    r=api(repo,'/git/trees/'+pin+'?recursive=1')
    require(not r['truncated'] and oid(r['sha']), 'incomplete Git tree')
    return {x['path']:x for x in r['tree'] if selected(key,x['path'],x['type']) or
            (repo==S and x['path'] in WATCH.values()) or
            (repo==E and x['path'] in (FEED,SOURCES,EDITION,'seri-tracker.js','seri-window.js'))}


def fetch_file(repo,pin,path,tree):
    expected=tree[path]
    require(expected['type']=='blob' and expected['mode'] in ('100644','100755') and oid(expected['sha']), 'source type')
    try:
        data=download('https://raw.githubusercontent.com/'+repo+'/'+pin+'/'+path)
    except ValueError:
        x=api(repo,'/git/blobs/'+expected['sha'])
        require(x['encoding']=='base64','blob encoding')
        data=base64.b64decode(x['content'])
    require(git_id(data)==expected['sha'],'GitHub blob mismatch '+path)
    return data


def capture(repo, sha, tree, paths):
    with ThreadPoolExecutor(5) as pool:
        return dict(zip(paths,pool.map(lambda p:fetch_file(repo,sha,p,tree),paths)))


def reviewed(reg, docs):
    require(reg['watchedPublicFiles']==WATCH and reg['languages']==['en','ar'], 'watch contract')
    rows=reg['records']
    require(rows and len({r['key'] for r in rows})==len(rows), 'duplicate record')
    for i,name in enumerate(PAGES[2:]):
        page=docs[name].decode()
        blocks=re.findall(r'<details class="record" (.*?)</details>',page,re.S)
        require(len(blocks)==len(rows),'register size '+name)
        for row,block in zip(rows,blocks):
            from html import unescape
            text=unescape(re.sub('<[^>]+>',' ',block))
            require(all(row[k][i] in text for k in ('title','method','detail','limit','decision'))
                    and 'id="record-'+row['key']+'"' in block and 'href="'+row['source']+'"' in block
                    and 'data-kind="'+row['type']+'"' in block and 'data-state="'+row['status']+'"' in block
                    and 'datetime="'+row['date']+'"' in block, 'record mismatch '+name)
        for key,path in WATCH.items():
            require('href="https://github.com/'+S+'/commits/main/'+path+'" data-file="'+key+'"' in page,
                    'history destination '+key)


def normalize(data):
    """Allow host rewriting of relative HTML links and attribute order only."""
    from html.parser import HTMLParser
    events=[]
    class Page(HTMLParser):
        def handle_starttag(self, tag, attrs):
            cooked=[]
            for name,value in attrs:
                if name=='href' and value:
                    value=re.sub(r'^([a-z0-9-]+)\.html(?=#|$)',r'/\1',value)
                cooked.append((name,value))
            events.append((tag,sorted(cooked)))
        def handle_endtag(self, tag):
            events.append(('/',tag))
        def handle_data(self, value):
            events.append(('text',value))
    p=Page()
    p.feed(data.decode())
    p.close()
    return events


def prepare(public, seri, live, index, pins, candidate):
    prior=parse(public[FEED])
    meta=parse(public[EDITION])
    reg=parse(public[REG])
    prev=parse(public[SOURCES])
    validate(prior)
    require(parse(live[FEED])==prior, 'production feed diverged')
    require(public[SOURCES]==live[SOURCES], 'production source index diverged')
    details=meta['current_register']
    require(details['feed_revision']==prior['revision']==prev['revision'] and
            details['feed_sha256']==digest(public[FEED]) and
            details['sources_sha256']==digest(public[SOURCES]), 'unreviewed base snapshot')
    for k in (REG,PAIRS,'seri-tracker.js','seri-window.js'):
        require(public[k]==live[k], 'production asset diverged '+k)
    for k in (*PAGES,REG,PAIRS,'seri-window.js','seri-tracker.js'):
        require(meta['files'][k]==digest(public[k]), 'unreviewed published file '+k)
    reviewed(reg,public)
    reviewed(reg,live)
    for k in PAGES[2:]:
        require(normalize(public[k])==normalize(live[k]), 'tracker differs from GitHub '+k)
    values={k:digest(seri[p]) for k,p in WATCH.items()}
    for lang,page in zip(('en','ar'),PAGES):
        a=sections(public[page],lang)
        require(a==sections(live[page],lang),'production section mismatch '+lang)
        values.update(a)
    transition(prior,candidate,values)
    require(len(reg['records'])==meta['current_register']['records'],'record metadata')
    changed={}
    if candidate!=prior:
        changed[FEED]=encode(candidate)
    index_now=advance(prev,index,pins,candidate['revision'],datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z'))
    if index_now!=prev:
        changed[SOURCES]=encode(index_now)
    wanted={'feed_revision':candidate['revision'],'feed_sha256':digest(changed.get(FEED,public[FEED])),
            'sources_sha256':digest(changed.get(SOURCES,public[SOURCES]))}
    if any(details.get(k)!=v for k,v in wanted.items()):
        details.update(wanted)
        changed[EDITION]=encode(meta)
    return changed


def run(report, out, cache=None):
    # In restricted runners, a verified GitHub connector can supply the same
    # public object IDs and files. The caller rechecks all three branches externally.
    if cache is None:
        pins={k:head(repo) for k,repo in REPOS.items()}
        trees={k:get_tree(repo,pins[k]) for k,repo in REPOS.items()}
    else:
        pins=parse((cache/'pins.json').read_bytes())
        trees={k:parse((cache/(k+'.json')).read_bytes()) for k in REPOS}
    require(set(pins)==set(REPOS) and all(oid(v) for v in pins.values()),'invalid pins')
    index=inventory(trees['s'],trees['e'],trees['i'])
    def inputs(repo,k,paths):
        if cache is None:
            return capture(repo,pins[k],trees[k],paths)
        files={p:(cache/k/p).read_bytes() for p in paths}
        for p,b in files.items():
            item=trees[k][p]
            require(item['type']=='blob' and item['mode'] in ('100644','100755') and
                    git_id(b)==item['sha'],'cached blob mismatch '+p)
        return files
    web=[FEED,SOURCES,REG,PAIRS,'seri-window.js','seri-tracker.js',*PAGES]
    public=inputs(E,'e',web+[EDITION])
    seri=inputs(S,'s',list(WATCH.values()))
    with ThreadPoolExecutor(5) as pool:
        live=dict(zip(web,pool.map(lambda p:download(WEB+p.removesuffix('.html')),web)))
    candidate=parse(report.read_bytes()) if report else parse(public[FEED])
    changes=prepare(public,seri,live,index,pins,candidate)
    if cache is None:
        require(pins=={k:head(repo) for k,repo in REPOS.items()},'branch moved, discard and repeat')
    if not report:
        require(not changes,'pending changes')
    if changes:
        require(out is not None and report is not None,'choose a new output directory')
        out.mkdir(exist_ok=False)
        for p,b in changes.items():
            (out/p).parent.mkdir(parents=True,exist_ok=True)
            (out/p).write_bytes(b)
    print(json.dumps(dict(pins=pins,revision=candidate['revision'],fingerprints=len(KEYS),
          watched=len(index),records=len(parse(public[REG])['records']),
          changes={p:git_id(b) for p,b in changes.items()})))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--report',type=Path,help='verified public collector POST and GET result')
    cli.add_argument('--out',type=Path,help='new folder for candidate output files')
    cli.add_argument('--cache',type=Path,help='optional verified connector snapshot')
    a=cli.parse_args()
    run(a.report,a.out,a.cache)
