// node render2.js → sample2/rx_intro_01~10.png (1080×1350)
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const D = __dirname + '/sample2/';
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + D + 'feed.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const els = await p.$$('section.s');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: D + 'rx_intro_' + String(i + 1).padStart(2, '0') + '.png' });
  await b.close(); console.log(els.length); })();
