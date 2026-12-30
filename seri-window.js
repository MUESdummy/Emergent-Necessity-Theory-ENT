/* Public charts and publication status. No research workspace requests. */
(() => {
'use strict';
const box=document.getElementById('seri-insights');
if(!box)return;
const ar=document.documentElement.lang==='ar', t=(en,arabic)=>ar?arabic:en;
const inside=selector=>box.querySelector(selector);
const tracker=document.body.classList.contains('tracking');
const destination=tracker?'':inside('.si-open').getAttribute('href');
const file=async path=>{
 const abort=new AbortController(), limit=setTimeout(()=>abort.abort(),14000);
 try{
  const r=await fetch(path,{credentials:'omit',cache:'no-cache',redirect:'error',signal:abort.signal});
  if(!r.ok)throw Error('HTTP');
  return await r.json();
 }finally{clearTimeout(limit)}
};
function revision(n){
 const badge=inside('.si-rev');
 if(!Number.isSafeInteger(n)||n<1)return;
 badge.textContent=t('Revision ','الإصدار ')+n;
 badge.hidden=false;
}
document.addEventListener('seri:revision',e=>revision(e.detail));
// Refresh displays that were already open when a new approved version arrived.
// An unchanged feed or a background-only source change must not reset filters.
let displayed;
function watchSnapshot(info){
 if(info.schema!==1||!info.index)throw Error('snapshot');
 const names=['seri-reader-13.json','seri-reader-18.json','seri-reader-18.css','seri-public-check.js','seri-window.js',
  ...(document.body.classList.contains('home')?[ar?'ar.html':'index.html']:[]),'seri-tracker-records.json','seri-tracker-pairs.json',
  'seri'+(ar?'-ar':'')+'.html','seri-tracker'+(ar?'-ar':'')+'.html'];
 const ids=names.map(x=>info.index['e/blob/'+x]);
 if(!ids.every(x=>/^[a-f0-9]{40}$/.test(x)))throw Error('incomplete');
 const next=ids.join('.');
 if(displayed && displayed!==next){
  displayed=next;
  location.reload();
  return;
 }
 displayed=next;
}
document.addEventListener('seri:snapshot',e=>watchSnapshot(e.detail));
let refreshing=false;
async function refresh(){
 if(document.hidden||refreshing)return;
 if(tracker){document.dispatchEvent(new Event('seri:check'));return}
 refreshing=true;
 try{
  const [report,info]=await Promise.all([file('seri-tracker-feed.json'),file('seri-tracker-sources.json')]);
  if(report.version!==1||report.revision!==info.revision)throw Error('snapshot');
  watchSnapshot(info);
  revision(report.revision);
 }catch{inside('.si-rev').hidden=true}
 finally{refreshing=false}
}

// Linked source scan at 00:30, 06:30, 12:30, 18:30 Asia/Riyadh (UTC+03).
// The timer describes a scheduled start. A new revision requires a published change.
const hour=3600000,period=6*hour,anchor=Date.UTC(2026,11,24,15,30);
function nextSlot(now){
 return anchor+(Math.floor((now-anchor)/period)+1)*period;
}
const two=n=>String(n).padStart(2,'0');
const clock=inside('.si-clock'),count=inside('.si-count'),due=inside('.si-due');
let next=0,tick;
function schedule(){
 clearTimeout(tick);
 if(document.hidden)return;
 const now=Date.now(),slot=nextSlot(now);
 if(next!==slot){
  if(next&&slot>next){
   // Allow the source scan and the host deployment to finish.
   setTimeout(refresh,120000);
   setTimeout(refresh,300000);
  }
  next=slot;
  const inRiyadh=new Date(next+3*hour);
  due.textContent=two(inRiyadh.getUTCHours())+':30'+t(' Riyadh time',' بتوقيت الرياض');
 }
 const remaining=Math.ceil((next-now)/1000);
 count.textContent=[Math.floor(remaining/3600),Math.floor(remaining/60)%60,remaining%60].map(two).join(':');
 clock.hidden=false;
 tick=setTimeout(schedule,1010-(now%1000));
}
schedule();
document.addEventListener('visibilitychange',()=>{schedule();if(!tracker)refresh()});
window.addEventListener('pageshow',e=>{if(e.persisted){schedule();refresh()}});
if(!tracker){refresh();setInterval(refresh,300000)}

// These nine fixed cutoffs are categories, not equally spaced q measurements.
const cuts=[-1,-0.5,-0.25,-0.1,0,0.1,0.25,0.5,1];
const language=[t('English','الإنجليزية'),t('Arabic','العربية')];
const series={},model=inside('select'),toggle=inside('.si-switch'),data=inside('.si-data');
let table=false,point=4;
const touch=window.matchMedia('(max-width: 600px), (pointer: coarse)');
touch.addEventListener('change',()=>{if(series.Qwen_EN && series.Smol_AR)render()});
const qLabel=c=>String(c).replace('-','−');
const cutoffLabel=t('Score cutoff','الحدّ الفاصل للدرجة');
function aggregate(joint){
 if(joint.fields.join(',')!=='panel,cap,cut,neither,demand_only,control_only,both,prompts')throw Error('Schema');
 for(const panel of ['Qwen_EN','Qwen_AR','Smol_EN','Smol_AR']){
  series[panel]=cuts.map(c=>{
   const rows=joint.rows.filter(r=>r[0]===panel&&r[1]===8&&r[2]===c);
   let total=0,disagree=0;
   for(const r of rows){
    if(r.length!==8||r.slice(3).some(x=>!Number.isInteger(x)||x<0)||r[3]+r[4]+r[5]+r[6]!==8)throw Error('Row');
    total+=8*r[7];
    disagree+=(r[4]+r[5])*r[7];
   }
   if(total!==96||disagree>96)throw Error('Incomplete panel');
   return disagree;
  });
 }
}
const icon=path=>'<svg width="17" height="17" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+path+'</svg>';
function render(){
 const lines=[series[model.value+'_EN'],series[model.value+'_AR']];
 const label=table?t('Show graph','عرض الرسم البياني'):t('Show table','عرض الجدول');
 toggle.setAttribute('aria-label',label);toggle.title=label;
 toggle.innerHTML=icon(table?'<path d="M2 2v16h16M5 13l4-5 4 2 5-7"/>':'<rect x="2" y="3" width="16" height="14" rx="2"/><path d="M2 8h16M2 12.5h16M8 8v9"/>');
 if(table){
  data.innerHTML='<table><thead><tr><th scope="col">'+cutoffLabel+'</th>'+language.map(l=>'<th scope="col">'+l+'</th>').join('')+'</tr></thead><tbody>'+
    cuts.map((c,i)=>'<tr><th scope="row"><bdi dir="ltr">q &lt; '+qLabel(c)+'</bdi></th>'+lines.map(a=>'<td><bdi dir="ltr">'+a[i]+'/96</bdi></td>').join('')+'</tr>').join('')+'</tbody></table>';
  return;
 }
 const top=Math.ceil(Math.max(50,...lines.flat())/10)*10;
 const x=i=>i*75,y=v=>180*(1-v/top);
 const curve=(a,j)=>{
  const path=a.map((v,i)=>(i?'L':'M')+x(i)+' '+y(v)).join(' ');
  return '<g class="si-series si-'+j+'"><defs><linearGradient id="si-tint-'+j+'" x1="0" y1="0" x2="0" y2="1"><stop stop-color="currentColor" stop-opacity=".20"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'+
   '<path d="'+path+' L600 180 H0Z" fill="url(#si-tint-'+j+')"/><path d="'+path+'" stroke="currentColor" fill="none" stroke-width="2.5" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></g>';
 };
 data.innerHTML='<div class="si-key">'+language.map((l,j)=>'<span class="si-'+j+'"><i></i>'+l+' <strong></strong></span>').join('')+'<bdi class="si-cut" dir="ltr"></bdi></div>'+
 '<div class="si-chart" dir="ltr" role="group" aria-label="'+t('Score disagreements per 96 pairs at nine preset score cutoffs','عدد اختلافات الدرجات من أصل 96 زوجًا عند تسعة حدود فاصلة محدّدة سلفًا')+'">'+
 '<div class="si-axes"></div><svg viewBox="0 0 600 180" preserveAspectRatio="none" aria-hidden="true">'+lines.map(curve).join('')+'</svg></div>'+
 '<div class="si-axis-title">'+cutoffLabel+'</div>';
 const chart=inside('.si-chart'),keys=box.querySelectorAll('.si-key strong');
 for(let v=0;v<=top;v+=10){
  const grid=document.createElement('span');
  grid.style.top=y(v)/1.8+'%';grid.innerHTML='<b>'+v+'</b>';inside('.si-axes').append(grid);
 }
 const compact=touch.matches;
 const slider=compact?document.createElement('input'):null;
 const markers=[];
 function reading(i){
  return qLabel(cuts[i])+' · '+language[0]+' '+lines[0][i]+'/96 · '+language[1]+' '+lines[1][i]+'/96';
 }
 function select(i){
  point=i;
  markers.forEach((b,k)=>b.setAttribute(compact?'data-active':'aria-pressed',String(k===i)));
  if(slider){slider.value=String(i);slider.setAttribute('aria-valuetext',reading(i))}
  keys.forEach((key,j)=>key.textContent=lines[j][i]);
  inside('.si-cut').textContent='q < '+qLabel(cuts[i]);
 }
 cuts.forEach((c,i)=>{
  const b=document.createElement(compact?'span':'button');
  markers.push(b);b.style.left=i*12.5+'%';
  if(compact){b.className='si-marker';b.setAttribute('aria-hidden','true')}
  else{b.type='button';b.setAttribute('aria-label',cutoffLabel+' '+reading(i))}
  b.innerHTML='<span>'+qLabel(c)+'</span>';
  lines.forEach((values,j)=>{
   // The hit area extends 5% above and 15% below the plot.
   const dot=document.createElement('i');
   dot.className='si-'+j;dot.style.top=(5+y(values[i])/1.8)/1.2+'%';b.append(dot);
  });
  if(compact){chart.append(b);return}
  b.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')select(i)});
  b.addEventListener('focus',()=>select(i));b.addEventListener('click',()=>select(i));
  b.addEventListener('keydown',e=>{
   const step=e.key==='ArrowLeft'?-1:e.key==='ArrowRight'?1:0;
   if(step){e.preventDefault();chart.querySelectorAll('button')[(i+step+cuts.length)%cuts.length].focus()}
  });
  chart.append(b);
 });
 if(slider){
  slider.type='range';slider.className='si-slider';slider.dir='ltr';
  slider.min='0';slider.max=String(cuts.length-1);slider.step='1';
  slider.setAttribute('aria-label',cutoffLabel);
  slider.addEventListener('input',()=>select(Number(slider.value)));
  chart.after(slider);
 }
 select(point);
}
toggle.addEventListener('click',()=>{table=!table;render()});
model.addEventListener('change',render);

const categories=[
 ['empirical',t('Empirical','تجريبية')],['synthetic',t('Synthetic','اصطناعية')],
 ['protocol',t('Protocol','بروتوكولات')],['method',t('Method','منهجية')]
];
const parts=inside('.si-parts');
function mix(register){
 const records=register.records;
 if(!Array.isArray(records)||!records.length)throw Error('Empty');
 const nums=categories.map(([k])=>records.filter(r=>r.type===k).length);
 if(nums.reduce((a,b)=>a+b,0)!==records.length)throw Error('Unknown type');
 parts.innerHTML='<div class="si-ring"><svg viewBox="0 0 152 152" aria-hidden="true"></svg><div><strong></strong><span></span></div></div><div class="si-legend"></div>';
 const svg=inside('.si-ring svg'),legend=inside('.si-legend');
 const focus=i=>{
  inside('.si-ring strong').textContent=i<0?records.length:nums[i];
  inside('.si-ring span').textContent=i<0?t('Public records','سجلًّا منشورًا'):categories[i][1];
  svg.querySelectorAll('circle').forEach((c,j)=>{c.classList.toggle('si-hover',j===i);c.classList.toggle('si-dim',i>=0&&i!==j)});
  Array.from(legend.children).forEach((a,j)=>a.classList.toggle('si-hover',j===i));
 };
 let offset=0;
 categories.forEach(([k,label],i)=>{
  const pct=100*nums[i]/records.length;
  const a=document.createElement('a');a.href=destination+'#records-'+k;a.className='si-'+i;
  a.innerHTML='<i></i><span>'+label+'</span><strong>'+nums[i]+'</strong><bdi dir="ltr">'+Math.round(pct)+'%</bdi>';
  legend.append(a);
  const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
  for(const [attr,v] of Object.entries({cx:76,cy:76,r:61,fill:'none',pathLength:100,stroke:'currentColor','stroke-dasharray':Math.max(0,pct-Math.min(.85,pct/5))+' 100','stroke-dashoffset':-offset,class:'si-'+i}))c.setAttribute(attr,String(v));
  offset+=pct;svg.append(c);
  c.addEventListener('click',()=>a.click());
  a.addEventListener('focus',()=>focus(i));a.addEventListener('blur',()=>focus(-1));
  for(const target of [c,a]){
   target.addEventListener('pointerenter',()=>focus(i));target.addEventListener('pointerleave',()=>focus(-1));
  }
 });
 focus(-1);
}
function fail(el){
 el.textContent=t('Data unavailable. Follow the source link or reload the page.','تعذّر تحميل البيانات. افتح رابط المصدر أو أعد تحميل الصفحة.');
}
inside('.si-plots').hidden=false;
inside('.si-controls').hidden=true;
data.textContent=parts.textContent=t('Loading records…','جارٍ تحميل السجلات…');
file('seri-tracker-pairs.json').then(j=>{aggregate(j);render();inside('.si-controls').hidden=false}).catch(()=>fail(data));
file('seri-tracker-records.json').then(mix).catch(()=>fail(parts));
})();
