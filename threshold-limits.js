// The curve plots the shared-bit law. All numbers are illustrative.
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const term = x => x === 0 ? 0 : -x * Math.log2(x);
  function measure(n, p) {
    const b = (1 - p) / (2 ** n);
    const h = 2 * term(p / 2 + b) + (2 ** n - 2) * term(b);
    const i = 1 - term((1 - p) / 2) - term((1 + p) / 2);
    const sum = n * (n - 1) * i;
    return {h, i, sum, tau: sum / h - 1};
  }

  function render() {
    const p = Number(byId('mix').value) / 100;
    const n = Number(byId('sites').value);
    const cutoff = Number(byId('level').value);
    const values = Array.from({length: 8}, (_, k) => measure(k + 3, p));
    const chosen = values[n - 3];
    byId('mix').setAttribute('aria-valuetext', p.toFixed(2));
    byId('mixValue').textContent = p.toFixed(2);
    byId('nValue').textContent = n;
    for (const key of ['h', 'i', 'sum', 'tau']) {
      byId('m-' + key).textContent = chosen[key].toFixed(4);
    }
    let low = 0, high = 1;
    for (let k = 0; k < 48; ++k) {
      const mid = (low + high) / 2;
      if (measure(n, mid).tau < cutoff) low = mid;
      else high = mid;
    }
    byId('root').textContent = high.toFixed(6);
    byId('ratio').textContent = (chosen.tau / cutoff).toFixed(4);

    // Use a linear y scale and label the reference even when it lies near the axis.
    const top = Math.max(2, Math.ceil(values[7].tau));
    const x = k => 48 + 66 * k;
    const y = t => 221 - 196 * (t + 1) / (top + 1);
    const svg = byId('curve');
    svg.replaceChildren();
    function draw(tag, attrs, label) {
      const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
      for (const [name, value] of Object.entries(attrs)) node.setAttribute(name, value);
      if (label !== undefined) node.textContent = label;
      svg.appendChild(node);
    }
    for (const tick of [-1, (top - 1) / 2, top]) {
      draw('line', {x1: 44, x2: 520, y1: y(tick), y2: y(tick), stroke: '#bdced4'});
      draw('text', {x: 38, y: y(tick) + 6, 'text-anchor': 'end'}, tick);
    }
    draw('line', {x1: 44, x2: 520, y1: y(cutoff), y2: y(cutoff),
                  stroke: '#a13c0c', 'stroke-width': 2.5, 'stroke-dasharray': '8 5'});
    draw('polyline', {points: values.map((v,k) => x(k) + ',' + y(v.tau)).join(' '),
                      fill: 'none', stroke: '#006563', 'stroke-width': 3.5});
    values.forEach((v,k) => {
      const selected = k + 3 === n;
      draw('circle', {cx: x(k), cy: y(v.tau), r: selected ? 8 : 4.5,
                      stroke: '#005f61', 'stroke-width': 3, fill: selected ? '#002344' : '#fff'});
      draw('text', {x: x(k), y: 251, 'text-anchor': 'middle',
                    'font-weight': selected ? 800 : 500}, k + 3);
    });
    byId('rule').textContent = cutoff.toFixed(1);
  }
  byId('experiment').addEventListener('input', render);
  render();
  byId('experiment').hidden = false;
})();
