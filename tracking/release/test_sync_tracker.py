"""Offline acceptance and falsification checks for the six-hour SERI publisher."""
import copy
from pathlib import Path
import runpy
import unittest

sync = runpy.run_path(str(Path(__file__).with_name('sync_tracker.py')))
root = Path(__file__).resolve().parents[2]
read = lambda k: sync['parse']((root/k).read_bytes())
transition = sync['transition']
advance = sync['advance']


class Publication(unittest.TestCase):
    def setUp(self):
        self.f = read(sync['FEED'])
        self.i = read(sync['SOURCES'])
        self.now = sync['datetime'].now(sync['timezone'].utc).isoformat(timespec='milliseconds').replace('+00:00','Z')
        self.pins = dict(s='a'*40,e='b'*40,i='c'*40)

    def test_published(self):
        sync['validate'](self.f)
        sync['check_index'](self.i)
        meta = read(sync['EDITION'])['current_register']
        self.assertEqual(self.i['revision'], self.f['revision'])
        self.assertEqual(meta['feed_revision'], self.f['revision'])
        for name,k in [('feed_sha256','FEED'),('sources_sha256','SOURCES')]:
            self.assertEqual(meta[name], sync['digest']((root/sync[k]).read_bytes()))
        docs = {p:(root/p).read_bytes() for p in sync['PAGES']}
        sync['reviewed'](read(sync['REG']),docs)
        for p in sync['PAGES'][2:]:
            altered = dict(docs)
            altered[p] = docs[p].replace(b'id="record-representation"',b'id="record-broken"')
            with self.assertRaises(ValueError):
                sync['reviewed'](read(sync['REG']),altered)

    def test_no_duplicate(self):
        transition(self.f,copy.deepcopy(self.f),self.f['fingerprints'])
        self.assertIs(advance(self.i,self.i['index'],self.pins,self.i['revision'],self.now),self.i)

    def test_mixed_snapshots_cannot_be_published(self):
        public = {sync[k]:(root/sync[k]).read_bytes() for k in ('REG','FEED','SOURCES','EDITION')}
        live = dict(public)
        live[sync['SOURCES']] = b'{}'
        with self.assertRaisesRegex(ValueError,'production source index diverged'):
            sync['prepare'](public,{},live,{},self.pins,self.f)
        live = dict(public)
        for field in ('feed_revision','feed_sha256','sources_sha256'):
            m = read(sync['EDITION'])
            m['current_register'][field] = None
            public[sync['EDITION']] = sync['encode'](m)
            with self.assertRaisesRegex(ValueError,'unreviewed base snapshot'):
                sync['prepare'](public,{},live,{},self.pins,self.f)

    def test_real_change_and_conflicts(self):
        previous = copy.deepcopy(self.f)
        previous['revision'] = 2
        previous['observed'] = '2025-01-01T00:00:00.000Z'
        previous['changes'] = [dict(keys=['research'],revision=2,observed=previous['observed'])]
        nxt = copy.deepcopy(previous)
        nxt['revision'] = 3
        nxt['observed'] = '2025-01-01T06:00:00.000Z'
        nxt['fingerprints']['joint'] = 'e'*64
        nxt['changes'].insert(0,dict(keys=['joint'],revision=3,observed=nxt['observed']))
        transition(previous,nxt,nxt['fingerprints'])
        for mutate in (
            lambda r:r.update(revision=True), lambda r:r.update(version=True),
            lambda r:r.update(extra='unsafe'),lambda r:r.update(revision=2),
            lambda r:r['changes'][1].update(keys=['code']),
            lambda r:r['changes'][0].update(keys=['research']),
            lambda r:r['changes'][0].update(keys=['joint','joint']),
            lambda r:r['changes'][0].update(extra=0),lambda r:r['changes'].pop(),
            lambda r:r['fingerprints'].pop('research'),
            lambda r:r['fingerprints'].update(joint='b'*64),
            lambda r:r.update(observed='2999-01-01T00:00:00.000Z')):
            trial=copy.deepcopy(nxt)
            mutate(trial)
            with self.assertRaises(ValueError):
                transition(previous,trial,nxt['fingerprints'])
        with self.assertRaises(ValueError):
            transition(nxt,previous,previous['fingerprints'])

    def test_new_study_update_deletion(self):
        key = 's/tree/archives/2025-01-01-fixture'
        add = dict(self.i['index'], **{key:'c'*40})
        def step(old,items):
            return advance(old,items,self.pins,self.i['revision'],self.now)
        n = step(self.i,add)
        self.assertEqual(n['recent'][0]['action'],'added')
        n = step(n,dict(add,**{key:'d'*40}))
        self.assertEqual(n['recent'][0]['action'],'modified')
        n = step(n,self.i['index'])
        self.assertEqual(n['recent'][0]['action'],'removed')
        self.assertEqual(n['recent'][0]['ref'],self.pins['s'])
        self.assertEqual(n['revision'],self.i['revision'])

    def test_public_draft_baseline_and_change(self):
        old = copy.deepcopy(self.i)
        old['pins'].pop('i', None)
        old['index'] = {k:v for k,v in old['index'].items() if not k.startswith('i/')}
        old['recent'] = [x for x in old['recent'] if not x['key'].startswith('i/')]
        items = dict(old['index'])
        for kind,paths in [('blob',sync['DRAFT_FILES']),('tree',sync['DRAFT_GROUPS'])]:
            for p in paths:
                items['i/'+kind+'/'+p]='d'*40
        def step(base,values,pins):
            return advance(base,values,pins,old['revision'],self.now)
        baseline = step(old,items,self.pins)
        self.assertEqual(baseline['recent'],old['recent'])
        self.assertEqual(baseline['pins'],self.pins)
        moved = dict(self.pins,i='e'*40)
        self.assertIs(step(baseline,items,moved),baseline)
        key = 'i/tree/reference/review'
        edited = step(baseline,dict(items,**{key:'f'*40}),moved)
        self.assertEqual(edited['recent'][0],dict(key=key,ref=moved['i'],action='modified',at=self.now))
        removed = step(edited,{k:v for k,v in items.items() if k!=key},self.pins)
        self.assertEqual(removed['recent'][0],dict(key=key,ref=moved['i'],action='removed',at=self.now))
        restored = step(removed,items,self.pins)
        self.assertEqual(restored['recent'][0],dict(key=key,ref=self.pins['i'],action='added',at=self.now))
        self.assertEqual(restored['revision'],old['revision'])
        for pins in (old['pins'],dict(self.pins,i='bad'),dict(self.pins,x='e'*40)):
            with self.assertRaises(ValueError):
                step(baseline,items,pins)
        with self.assertRaises(ValueError):
            sync['check_index'](dict(baseline,pins=old['pins']))

    def test_public_draft_scope(self):
        self.assertEqual(sync['REPOS']['i'],'MUESdummy/ihkam-lang')
        selected = sync['selected']
        for p in ('README.md','README.ar.md','metadata.jsonld','CITATION.cff','llms.txt',
                  'reference/metadata.jsonld','reference/SHA256SUMS','reference/integrity.json',
                  '.github/workflows/publication.yml','tools/verify_publication.py'):
            self.assertTrue(selected('i',p,'blob'))
            self.assertFalse(selected('i',p,'tree'))
        for p in ('reference','reference/review','spec','examples','schema'):
            self.assertTrue(selected('i',p,'tree'))
            self.assertFalse(selected('i',p,'blob'))
        for path in ('reference/review/notes.txt','private','reference/.scratch',
                     '../README.md','reference/../README.md','.github/workflows/other.yml','seri.html'):
            for kind in ('tree','blob'):
                self.assertFalse(selected('i',path,kind))
        self.assertFalse(selected('x','seri.html','blob'))
        trees = {k:{} for k in self.pins}
        for key,sha in self.i['index'].items():
            repo,kind,path = key.split('/',2)
            trees[repo][path] = dict(type=kind,sha=sha,mode='040000' if kind=='tree' else '100644')
        with self.assertRaises(ValueError):
            sync['inventory'](trees['s'],trees['e'],{})
        for kind,paths in [('blob',sync['DRAFT_FILES']),('tree',sync['DRAFT_GROUPS'])]:
            for path in paths:
                trees['i'][path] = dict(type=kind,sha='a'*40,mode='040000' if kind=='tree' else '100644')
        index = sync['inventory'](trees['s'],trees['e'],trees['i'])
        self.assertIn('i/blob/.github/workflows/publication.yml',index)
        for mode in ('120000','160000','040000'):
            trees['i']['README.md']['mode'] = mode
            with self.assertRaises(ValueError):
                sync['inventory'](trees['s'],trees['e'],trees['i'])

    def test_protected_and_unrecognized(self):
        for p in ('archives/restricted','archives/.hidden','archives/2025-01-01-../file',
                  'archives/2026-01-01-a/private','archive/recovery','../README.md'):
            for kind in ('blob','tree'):
                self.assertFalse(sync['selected']('s',p,kind))
        with self.assertRaises(ValueError):
            sync['parse']('{"revision":1,"revision":2}')
        with self.assertRaises(ValueError):
            advance(self.i,{'s/tree/archives/restricted':'0'*40},self.pins,self.i['revision'],self.now)

    def test_reader13(self):
        spec=runpy.run_path(str(Path(__file__).with_name('reader13.py')))
        data=read(spec['NAME'])
        self.assertEqual(data['source_counts_sha256'], '004312916d9360e1acbe4adbdc6212b7392a61f4c847977a87461258ddd7a2b0')
        self.assertFalse(any(data[k] for k in ('change_to_SERI','human_adjudication','model_inference_under_test')))
        self.assertIsNone(data['fresh_mixed_language'])
        for lang,suffix in [('en',''),('ar','-ar')]:
            page=(root/f'seri-tracker{suffix}.html').read_text(encoding='utf-8')
            self.assertEqual(page.count(spec['START']),1)
            self.assertIn(spec['render'](data,lang),page)
            self.assertLess(page.index('id="seri-insights"'),page.index(spec['START']))
            self.assertIn('href="seri-reader-13.css"',page)
            p=data['panels'][lang]
            self.assertIsNone(p['scoped_reader'])
            prev,third=p['earlier_optional'],p['third']
            for name in ('third','earlier_optional','always_defer'):
                t=p[name]
                dec=t['decisions_through_turn']
                self.assertEqual(len(dec),4)
                self.assertEqual(dec,sorted(dec,reverse=True))
                self.assertTrue(0<=min(dec)<=max(dec)<=60)
                if name=='always_defer':
                    self.assertNotIn('strict_through_turn',t)
                    continue
                strict=t['strict_through_turn']
                self.assertEqual(strict,sorted(strict,reverse=True))
                self.assertEqual(len(strict),len(dec))
                self.assertTrue(all(0<=x<=y for x,y in zip(strict,dec)))
                self.assertEqual(dec[-1],sum(f[name] for f in p['complete_by_family']))
            delta=third['decisions_through_turn'][-1]-prev['decisions_through_turn'][-1]
            self.assertEqual(delta,p['complete_gained']-p['complete_lost'])
            left=[delta-r['third']+r['earlier_optional'] for r in p['complete_by_family']]
            self.assertEqual(len(left),6)
            self.assertEqual([min(left),max(left)],p['omit_one_net_range'])
            self.assertEqual(p['repair_changed_decisions'],0)

    def test_reader13_rejects_wrong_turn_count(self):
        spec=runpy.run_path(str(Path(__file__).with_name('reader13.py')))
        for count in (0,3,5):
            with self.subTest(count=count), self.assertRaisesRegex(ValueError,'four turns'):
                spec['plot']({'third':[5]*count},False)

    def test_reader13_source_coverage(self):
        for path in ('research','research/reader-13','research/reader-18'):
            self.assertTrue(sync['selected']('i',path,'tree'))
            self.assertFalse(sync['selected']('i',path,'blob'))
            key='i/tree/'+path
            self.assertIn(key,self.i['index'])
            edited=advance(self.i,dict(self.i['index'],**{key:'f'*40}),self.pins,self.i['revision'],self.now)
            self.assertEqual(edited['recent'][0]['action'],'modified')
            self.assertEqual(edited['revision'],self.f['revision'])
        self.assertFalse(sync['selected']('i','research/reader-13/unreviewed','blob'))

    def test_study18(self):
        s=runpy.run_path(str(Path(__file__).with_name('reader18.py')),run_name='__main__')
        self.assertFalse(sync['selected']('i','research/reader-18/unreviewed','blob'))
        self.assertEqual(sync['digest']((root/'seri-reader-18.json').read_bytes()),'74e30b280b45bcdc0aeb3220c6d6f96b9880cc1ccc80dd3aa8e0be24ae6ea8b4')
        for name in ('index.html','ar.html','seri-reader-18.json','seri-reader-18.css','seri-window.js','seri-public-check.js'):
            self.assertEqual(self.i['index']['e/blob/'+name],sync['git_id']((root/name).read_bytes()))
        self.assertEqual(s['DATA']['transfer']['seven']['all_formats_strict_pairs'],16)

    def test_route_normalization(self):
        fn=sync['normalize']
        self.assertEqual(fn(b'<a id="x" href="seri.html#guide">x</a>'),
                         fn(b"<a href='/seri#guide' id='x'>x</a>"))
        self.assertNotEqual(fn(b'<a href="/seri">x</a>'),fn(b'<a href="/seri-ar">x</a>'))


if __name__=='__main__':
    unittest.main()
