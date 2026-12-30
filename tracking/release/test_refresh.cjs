// Offline tracker refresh tests. Uses a small DOM stub and the actual shipped JS.
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=process.argv[2]??path.resolve(__dirname,'../..');
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const feed=JSON.parse(read('seri-tracker-feed.json')),index=JSON.parse(read('seri-tracker-sources.json'));
const tracker=read('seri-tracker.js');
class El{
 constructor(){this.children=[];this.textContent='';this.writes=0;this.hidden=false;}
 append(x){this.children.push(x)}
 replaceChildren(x){this.children=x.children;this.writes++}
 addEventListener(){}
}
async function check(lang){
 const page=read('seri-tracker'+(lang==='ar'?'-ar':'')+'.html');
 const files=[...page.matchAll(/data-file="(\w+)"/g)].map(([,file])=>({dataset:{file},textContent:file,href:'https://example.invalid/'+file}));
 assert.equal(files.length,15);
 const table={},get=q=>table[q]??=new El(),pending=[],events=[],handlers={};
 function queue(m){const f=structuredClone(feed),i=structuredClone(index);m(f,i);pending.push(f,i)}
 const document={documentElement:{lang},querySelector:get,querySelectorAll:q=>q==='[data-file]'?files:[],
 createElement:()=>new El(),createDocumentFragment:()=>new El(),getElementById:()=>null,
 addEventListener:(k,f)=>{handlers[k]=f},dispatchEvent:e=>{events.push(e.type);if(e.type==='seri:revision')get('.si-rev').hidden=false}};
 const env={document,location:{hash:'#changes'},window:{addEventListener(){}},setInterval(){},AbortSignal,
 CustomEvent:class{constructor(type,{detail}){this.type=type;this.detail=detail}},
 fetch:async(url,options)=>{assert.equal(options.credentials,'omit');assert.equal(options.redirect,'error');
 const data=pending.shift();return {ok:!!data,json:async()=>data}}};
 queue(()=>{});vm.runInNewContext(tracker,env,{timeout:1000});await new Promise(resolve=>setImmediate(resolve));
 assert.equal(get('#source-list').children.length,Object.keys(index.index).length);
 assert.deepEqual(events,['seri:revision','seri:snapshot']);
 const view=()=>JSON.stringify([get('#events'),get('#source-list'),get('#source-updates'),events]);
 function advanceOne(f,i){
  f.revision++;i.revision++;
  f.observed=new Date(Date.parse(f.observed)+1000).toISOString();
  f.fingerprints.research=(f.fingerprints.research[0]==='f'?'e':'f')+f.fingerprints.research.slice(1);
  f.changes.unshift({revision:f.revision,observed:f.observed,keys:['research']});f.changes.length=Math.min(60,f.changes.length);
 }
 const tests={
 wrongDelta:(f,i)=>{advanceOne(f,i);f.changes[0].keys=['code']},
 extraDelta:(f,i)=>{advanceOne(f,i);f.changes[0].keys.push('code')},
 droppedHarness:(f,i)=>delete i.index['s/blob/seri_harness.py'],
 droppedHome:(f,i)=>delete i.index['e/blob/index.html'],
 droppedExtension:(f,i)=>delete i.index['s/tree/extensions'],
 droppedStudy:(f,i)=>delete i.index['i/tree/research/reader-18'],
 badFingerprint:(f,i)=>{f.fingerprints.ar='invalid';i.pins.e='1'.repeat(40)},
 missingFingerprint:f=>delete f.fingerprints.en,
 mixedRevision:(f,i)=>i.revision++,
 missingEvent:f=>f.changes.shift(), emptyKeys:f=>f.changes[0].keys=[],
 duplicateKey:f=>f.changes[0].keys.push(f.changes[0].keys[0]),
 movedClock:f=>f.changes[0].observed=f.changes[1].observed,
 badNumber:f=>f.changes[0].revision--,
 unknownField:f=>f.changes[0].keys=['unlisted'],
 extraRepo:(f,i)=>i.pins.x=i.pins.e, unknownRepo:(f,i)=>i.index['x/blob/x']=i.pins.e,
 invalidObject:(f,i)=>i.index[Object.keys(i.index)[0]]='x',
 missingGroup:(f,i)=>{for(const k of Object.keys(i.index))if(k.startsWith('i/'))delete i.index[k]},
 badPath:(f,i)=>i.index['s/blob/../oops']=i.pins.s, badAction:(f,i)=>i.recent[0].action='other',
 badPin:(f,i)=>i.pins.i='xxx', stale:(f,i)=>{f.revision--;i.revision--;f.changes.shift();f.observed=f.changes[0].observed},
 fork:f=>f.fingerprints.en='a'.repeat(64)
 };
 const failed=[];
 for(const [name,m] of Object.entries(tests)){
  get('.si-rev').hidden=false;get('#status').textContent='';
  const before=view();queue(m);await handlers['seri:check']();
  if(before!==view()||!get('.si-rev').hidden||!get('#status').textContent.match(/unavailable|تعذّر/))failed.push(name);
  assert.equal(get('#refresh').disabled,false);assert.equal(pending.length,0)
 }
 const count=events.length;queue(()=>{});await handlers['seri:check']();
 assert.equal(events.length,count+2);assert.equal(get('.si-rev').hidden,false);assert.match(get('#status').textContent,/observed|مرصود/);
 queue((f,i)=>{i.pins.e='2'.repeat(40);i.index['e/blob/index.html']='3'.repeat(40)});
 await handlers['seri:check']();assert.equal(events.length,count+4);
 assert.ok(get('#source-list').children.some(a=>a.href.includes('2'.repeat(40)+'/index.html')));
 queue(advanceOne);await handlers['seri:check']();assert.equal(events.length,count+6);
 assert.ok(get('#events').children[0].children[0].textContent.endsWith(String(feed.revision+1)));
 queue((f,i)=>{for(let n=0;n<62;n++)advanceOne(f,i)});
 await handlers['seri:check']();assert.equal(events.length,count+8);
 console.log(lang,Object.keys(tests).length,'altered inputs. Failures:',failed.join(',')||'none');
 return failed.length;
}
(async()=>{for(const lang of ['en','ar'])if(await check(lang))process.exitCode=1})().catch(e=>{console.error(e);process.exitCode=1});
