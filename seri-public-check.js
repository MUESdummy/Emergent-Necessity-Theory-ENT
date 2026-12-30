/* Optional public Git object check. No tokens, user text or research payloads. */
(() => {
  'use strict';
  const box = document.querySelector('.ik-monitor');
  if (!box) return;
  const control = box.querySelector('input'), output = box.querySelector('output');
  const ar = document.documentElement.lang === 'ar';
  const t = (en, arabic) => ar ? arabic : en;
  const repositories = {s:'SERI-ENT-Structural-Ethics', e:'Emergent-Necessity-Theory-ENT', i:'ihkam-lang'};
  const hex = /^[a-f0-9]{40}$/;
  let last, active, timer, due = 0, optedIn = false;
  control.checked = false;
  const period = 300000;
  function stop() {
    clearTimeout(timer);
    if (active) active.abort();
    active = null;
  }
  async function check() {
    if (!optedIn || !control.checked || document.hidden || active) return;
    clearTimeout(timer);
    if (Date.now() < due) {
      timer = setTimeout(check, due - Date.now());
      return;
    }
    due = Date.now() + period;
    const request = active = new AbortController();
    const deadline = setTimeout(() => request.abort(), 20000);
    const read = async url => {
      const response = await fetch(url, {signal:request.signal,credentials:'omit',cache:'no-store',
        referrerPolicy:'no-referrer',redirect:'error'});
      if (!response.ok) throw Error('unavailable');
      return response.json();
    };
    output.textContent = t('Checking public Git objects…','جارٍ فحص معرّفات الملفات العامة…');
    try {
      const [index,feed] = await Promise.all(['seri-tracker-sources.json','seri-tracker-feed.json'].map(read));
      if (index.schema !== 1 || feed.version !== 1 || !Number.isSafeInteger(index.revision) ||
          index.revision < 1 || index.revision !== feed.revision) throw Error('mixed');
      const entries = Object.entries(index.index);
      const required = ['e/blob/seri.html','e/blob/seri-ar.html','e/blob/seri-reader-13.json',
        'e/blob/seri-tracker.html','e/blob/seri-tracker-ar.html','e/blob/seri-tracker-records.json',
        'e/blob/seri-tracker-pairs.json','s/tree/extensions','i/tree/reference','i/tree/research/reader-13',
        'i/tree/research/reader-18','e/blob/seri-reader-18.json','e/blob/seri-reader-18.css','e/blob/index.html','e/blob/ar.html'];
      if (entries.length < 71 || !required.every(k => Object.hasOwn(index.index,k))) throw Error('coverage');
      if (!entries.every(([key,id]) => /^[sie]\/(blob|tree)\/.+/.test(key) && hex.test(id))) throw Error('invalid');
      const checks = await Promise.all(Object.entries(repositories).map(async ([k,repo]) => {
        const selected = entries.filter(([key]) => key.startsWith(k + '/'));
        if (!selected.length || !hex.test(index.pins[k])) throw Error('incomplete');
        const data = await read('https://api.github.com/repos/MUESdummy/' + repo + '/git/trees/main?recursive=1');
        if (data.truncated !== false || !hex.test(data.sha) || !Array.isArray(data.tree) || !data.tree.length) throw Error('tree');
        const ids = new Map();
        for (const obj of data.tree) {
          const key = k + '/' + obj.type + '/' + obj.path;
          if (!obj.path || !hex.test(obj.sha) || ids.has(key)) throw Error('object');
          ids.set(key, obj.sha);
        }
        return {ids, revision:data.sha, differences:selected.filter(([key,id])=>ids.get(key)!==id).length};
      }));
      if (active !== request) return;
      const all = new Map(checks.flatMap(c => Array.from(c.ids)));
      function paired(keys) {
        const values = keys.map(key => all.get(key));
        if (!values.every(v => hex.test(v))) throw Error('missing study');
        return new Set(values).size === 1;
      }
      const copies = ['results.json','metadata.jsonld'].map(name => paired([
        'e/blob/ihkam-'+name,'s/blob/extensions/ihkam/review/'+name,'i/blob/reference/review/'+name]));
      copies.push(paired(['i/blob/research/reader-18/counts.json','s/blob/extensions/ihkam/research/reader-18/counts.json','e/blob/seri-reader-18.json']));
      copies.push(paired(['s/tree/extensions/ihkam/assurance','i/tree/assurance']));
      // Preserved copies agree even when a later publication corrects the count.
      const correction = all.get('i/blob/results.json') === '1d1f42e5b68ad42ce1c684dd5090a06c736a6f74' &&
        all.get('i/blob/TESTING.md') === 'f4f65bac45deee2acac91f171f25517cdee56e5c';
      const revisions = checks.map(c => c.revision).join('.');
      const changed = last && revisions !== last;
      last = revisions;
      const n = checks.reduce((a,c) => a + c.differences,0);
      const message = !correction
        ? t('The corrected counts or counting notes changed or are missing. Review needed.', 'تغيّرت الأعداد المصحّحة أو طريقة العدّ، أو تعذّر العثور عليهما. تلزم المراجعة.')
        : copies.includes(false)
        ? t('Public review copies or assurance folders disagree. Review needed.', 'تختلف نسخ المراجعة العامة أو مجلّدات التحقّق. تلزم المراجعة.')
        : n ? t('Tracked IDs missing or different · '+n+'. Review needed.', 'عدد المعرّفات المختلفة أو المفقودة '+n+'، وتلزم المراجعة.')
        : t('All '+entries.length+' tracked IDs match the website index.', 'تطابقت المعرّفات المتابَعة كلها وعددها '+entries.length+' مع فهرس الموقع.');
      output.textContent = new Date().toISOString().slice(0,16).replace('T',' ')+' UTC · '+message+
        (changed ? t(' Public revision changed since the previous check.',' تغيّر إصدار عام منذ الفحص السابق.') : '');
    } catch {
      request.abort();
      if (active === request) output.textContent = t('Could not verify every source. Scores retained.','تعذّر التحقّق من جميع المصادر. بقيت النتائج كما هي.');
    } finally {
      clearTimeout(deadline);
      if (active === request) {
        active = null;
        timer = setTimeout(check, Math.max(0,due-Date.now()));
      }
    }
  }
  control.addEventListener('change', () => {
    optedIn = control.checked;
    if (!optedIn) { stop(); output.textContent=''; last=undefined; }
    else { output.textContent=t('Waiting for the next available check.','بانتظار موعد الفحص المتاح.'); check(); }
  });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) check(); });
  window.addEventListener('pagehide',stop);
  window.addEventListener('pageshow', () => { control.checked = optedIn; check(); });
})();
