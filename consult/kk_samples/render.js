// node render.js [b c t] → out/b_01.jpg … · 넘침 검사 포함
const { chromium } = require('playwright'); const OUT = process.env.OUT || 'out'; const path = require('path');
(async () => { const only = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.join(__dirname, 'samples.html'), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => { const o = []; for (const s of document.querySelectorAll('.s')) { const R = s.getBoundingClientRect(); const ft = s.querySelector('.ft').getBoundingClientRect().top - R.top; let mx = 0;
      for (const e of s.querySelectorAll(':scope > *:not(.ft):not(.doc):not(.ph):not(.st)')) mx = Math.max(mx, e.getBoundingClientRect().bottom - R.top);
      let fs = 99; for (const e of s.querySelectorAll('p,li,span,small,h4,h5,b,em,i,div')) { if (e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { const f = parseFloat(getComputedStyle(e).fontSize); if (f < fs) fs = f; const r = e.getBoundingClientRect(); if (!e.closest('.doc,.ph') && (r.right - R.left > 1080 - 60 || r.left - R.left < 60)) o.push(s.id + ' 옆 넘침 ' + e.textContent.slice(0, 20)); } }
      o.push(s.id + ' 아래 여유 ' + Math.round(ft - mx) + ' · 가장 작은 글씨 ' + fs); } return o; });
  console.log(bad.join('\n')); console.log('짝 검사:', (await p.title()) || '이상 없음');
  for (const el of await p.$$('.s')) { const id = await el.getAttribute('id'); if (only.length && !only.includes(id[0])) continue; await el.screenshot({ path: path.resolve(__dirname, OUT, id + '.jpg'), type: 'jpeg', quality: 92 }); }
  await b.close(); })();
