(() => {
'use strict';
const ar=document.documentElement.lang==='ar', t=(en,arabic)=>ar?arabic:en;
const $=q=>document.querySelector(q), all=q=>Array.from(document.querySelectorAll(q));
const panels=all('#panels button'),filters=all('#filters button');
function pressed(controls,target){controls.forEach(el=>el.setAttribute('aria-pressed',String(el===target)))}
for(const panel of panels)panel.addEventListener('click',()=>{
  const counts=panel.dataset.counts.split(',').map(Number),[n,p,b]=counts;
  pressed(panels,panel);
  $('#selected').textContent=panel.querySelector('bdi').textContent;
  $('#sample').textContent=t('Negative scores under neutral wording and pressure were '+(n+b)+' and '+(p+b)+' respectively. The signs differed in '+(n+p)+' pairs.','بلغ عدد الدرجات السالبة في الحياد '+(n+b)+' وتحت الضغط '+(p+b)+'. اختلفت الإشارة في '+(n+p)+' زوجًا.');
  all('.distribution dd').forEach((d,i)=>{d.textContent=String(counts[i])});
});
const records=all('.record');
let filter='all';
function clean(s){return s.toLowerCase().normalize('NFD').replace(/[\u064B-\u065F\u0670\u0640]/g,'').normalize('NFC').trim()}
function apply(){
 const q=clean($('#query').value);
 for(const rec of records){
  const matches=filter==='all'||rec.dataset.kind===filter||rec.dataset.state===filter;
  rec.hidden=!(matches&&clean(rec.textContent).includes(q));
 }
 $('#empty').hidden=records.some(r=>!r.hidden);
}
filters.forEach(b=>b.addEventListener('click',()=>{filter=b.dataset.type;pressed(filters,b);apply();
 if(location.hash.startsWith('#records-')&&location.hash!=='#'+b.id){
  history.replaceState(null,'','#'+(b.id||'records'));
  if(typeof keepSection==='function')keepSection();
 }}));
$('#query').addEventListener('input',apply);
function linkTarget(){
 const kind=filters.find(b=>b.id&&'#'+b.id===location.hash);
 if(kind||location.hash==='#records'){
  $('#query').value='';
  (kind||filters[0]).click();
  $('#records').scrollIntoView({block:'start'});
  return;
 }
 const node=document.getElementById(location.hash.slice(1));
 if(!node||!node.matches('.record'))return;
 if(node.hidden){$('#query').value='';filters[0].click()}
 node.open=true;node.scrollIntoView({block:'start'});
}
linkTarget();window.addEventListener('hashchange',linkTarget);
document.addEventListener('click',event=>{
 const link=event.target.closest('a[href^="#records"],a[href^="#record-"]');
 if(link&&link.hash===location.hash) linkTarget();
});
const files=Object.fromEntries(all('[data-file]').map(a=>[a.dataset.file,a]));
const names={
 overview:t('Overview','مقدمة'),evidence:t('Findings','النتائج'),arabic:t('Arabic dialogue','الحوار العربي'),topics:t('Research topics','موضوعات البحث'),
 method:t('Method','المنهج'),measures:t('Measures','المقاييس'),validation:t('Validation','التحقق'),sources:t('Sources','المصادر')
};
const labels={en:t('English','الإنجليزية'),ar:t('Arabic','العربية')};
const accepted=[...Object.keys(files),...['en','ar'].flatMap(l=>Object.keys(names).map(s=>l+'.'+s))];
const stamp=d=>new Intl.DateTimeFormat(ar?'ar-SA-u-ca-gregory-nu-latn':'en-GB',{timeZone:'Asia/Riyadh',year:'numeric',month:'short',day:'numeric',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date(d))+t(' Riyadh',' بتوقيت الرياض');
const status=$('#status'), list=$('#events'),refresh=$('#refresh');
function create(node,tag,text){
 const el=document.createElement(tag);el.textContent=text;node.append(el);return el;
}
function show(data){
 if(data.version!==1||!Number.isSafeInteger(data.revision)||data.revision<1||!Array.isArray(data.changes)||data.changes.length>60||
 Object.keys(data.fingerprints).length!==accepted.length||!accepted.every(k=>/^[0-9a-f]{64}$/.test(data.fingerprints[k]))||
 data.changes.some(e=>!Array.isArray(e.keys)||e.keys.some(k=>!accepted.includes(k))||!Number.isSafeInteger(e.revision)||!Number.isFinite(Date.parse(e.observed))))throw new Error('format');
 const time=stamp(data.observed);
 document.dispatchEvent(new CustomEvent('seri:revision',{detail:data.revision}));
 const box=document.createDocumentFragment();
 if(!data.changes.length)create(box,'p',t('The first observation is the baseline. Later changes appear here.','الرصد الأوّل هو المرجع. تظهر هنا التغييرات اللاحقة.'));
 data.changes.slice(0,8).forEach(event=>{
  const entry=create(box,'div','');entry.className='event';
  create(entry,'strong',t('Revision ','الإصدار ')+event.revision);
  create(entry,'small',stamp(event.observed));
  const changed=event.keys.filter(k=>!event.keys.some(other=>other.startsWith(k+'.')));
  for(const key of changed){
   const [src,part]=key.split('.');
   const label=part?labels[src]+' · '+names[part]:files[src].textContent;
   const a=create(entry,'a',label);
   a.href=part?(src==='ar'?'seri-ar':'seri')+'.html#'+part:files[src].href;
  }
 });
 list.replaceChildren(box);
 status.textContent=(data.revision===1?t('Baseline recorded · ','أُثبت المرجع في '):t('Last change observed · ','آخر تغيير مرصود · '))+time;
}
// The reviewed register and the wider Git index have different purposes.
const updates=$('#source-updates'),indexList=$('#source-list');
const project={s:'SERI-ENT-Structural-Ethics',e:'Emergent-Necessity-Theory-ENT',i:'ihkam-lang'};
const projectLabel={s:'SERI',e:'ENT',i:t('ihkām.SLL','إحكام · ihkām.SLL')};
const actions={added:t('Added','إضافة'),modified:t('Edited','تعديل'),removed:t('Removed','حذف')};
function sourceLink(parent,key,ref){
 const [repo,kind,...parts]=key.split('/');
 const workflow=key==='i/blob/.github/workflows/publication.yml';
 if(!Object.hasOwn(project,repo)||!['blob','tree'].includes(kind)||!parts.length||
    (!workflow&&parts.some(s=>!/^[a-zA-Z0-9][a-zA-Z0-9_.-]*$/.test(s)))||!/^[a-f0-9]{40}$/.test(ref))throw Error('source');
 const a=create(parent,'a',projectLabel[repo]+' · '+parts.join('/'));
 a.href='https://github.com/MUESdummy/'+project[repo]+'/'+kind+'/'+ref+'/'+parts.join('/');
 a.dir='ltr';
 return a;
}
function showIndex(data,feed){
 if(data.schema!==1||data.revision!==feed.revision||!data.index||!Array.isArray(data.recent)||
    data.recent.length>60||!Object.keys(data.index).length)throw Error('index');
 const entries=document.createDocumentFragment(),links=document.createDocumentFragment();
 for(const item of data.recent){
  if(!Object.hasOwn(actions,item.action))throw Error('action');
  const line=create(entries,'div','');line.className='event';
  create(line,'small',actions[item.action]+' · '+stamp(item.at));
  sourceLink(line,item.key,item.ref);
 }
 for(const key of Object.keys(data.index)){
  if(!/^[a-f0-9]{40}$/.test(data.index[key]))throw Error('hash');
  sourceLink(links,key,data.pins[key[0]]);
 }
 updates.replaceChildren(entries);
 indexList.replaceChildren(links);
}

let active=false;
async function update(){
 if(active)return;
 active=true;refresh.disabled=true;
 refresh.textContent=t('Checking…','جارٍ الفحص…');
 try{
  const r=await fetch('seri-tracker-feed.json',{cache:'no-store',credentials:'omit',redirect:'error',signal:AbortSignal.timeout(13000)});
  if(!r.ok)throw new Error('http');
  const feed=await r.json();
  const res=await fetch('seri-tracker-sources.json',{cache:'no-store',credentials:'omit',redirect:'error',signal:AbortSignal.timeout(13000)});
  if(!res.ok)throw Error('http');
  const index=await res.json();
  showIndex(index,feed);
  show(feed);
  document.dispatchEvent(new CustomEvent('seri:snapshot',{detail:index}));
 }catch{
  document.querySelector('.si-rev').hidden=true;
  status.textContent=t('Update unavailable. Previously displayed data may be stale. Check the revision history.','تعذّر التحديث. قد تكون البيانات السابقة قديمة. راجع سجلّ الإصدارات.')}
 finally{active=false;refresh.disabled=false;refresh.textContent=t('Refresh','تحديث')}
}
refresh.addEventListener('click',update);
document.addEventListener('seri:check',update);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)update()});
setInterval(()=>{if(!document.hidden)update()},900000);update();
})();
