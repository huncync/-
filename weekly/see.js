// 페이지 검사: node weekly/see.js <html 파일> <그림 저장 폴더> [폭들 360,390,1100] [light|dark|both] [없어도 되는 파일 정규식]
// 폭마다 오류 · 없는 파일 · 옆 넘침 · 깨진 그림을 봐요. 탭이 있으면 탭을 모두 눌러 보고, 접힌 칸도 모두 펼쳐 봐요.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , file, out, ws = '360,390,1100', mode = 'both', skip = '^$'] = process.argv, SK = new RegExp(skip);
if (!file || !out) { console.log('node weekly/see.js <html 파일> <그림 저장 폴더> [폭들] [light|dark|both] [없어도 되는 파일]'); process.exit(1); }
const root = path.dirname(path.resolve(file)), name = path.basename(file), T = { html: 'text/html; charset=utf-8', js: 'text/javascript', json: 'application/json', css: 'text/css', jpg: 'image/jpeg', png: 'image/png', svg: 'image/svg+xml', mp4: 'video/mp4', webp: 'image/webp' };
fs.mkdirSync(out, { recursive: true });
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(root + path.sep) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[p.split('.').pop()] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
srv.listen(0, '127.0.0.1', async () => {
  const url = `http://127.0.0.1:${srv.address().port}/${encodeURIComponent(name)}`, b = await chromium.launch(); let bad = 0;
  const jobs = ws.split(',').map(Number).flatMap(w => (mode === 'both' ? ['light', 'dark'] : [mode]).map(c => [w, c]));
  const lines = await Promise.all(jobs.map(async ([w, c]) => {
    const phone = w < 600, cx = await b.newContext({ viewport: { width: w, height: 900 }, isMobile: phone, hasTouch: phone, colorScheme: c }), p = await cx.newPage(), er = [], no = new Set();
    p.on('pageerror', e => er.push(e.message.slice(0, 160))); p.on('console', m => m.type() === 'error' && !/404|ERR_/.test(m.text()) && er.push(m.text().slice(0, 160))); p.on('response', r => r.status() === 404 && !SK.test(r.url()) && no.add(r.url().split('/').slice(3).join('/')));
    await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort()); await p.goto(url); await p.waitForTimeout(900);
    const look = async open => p.evaluate(([open, skip]) => { if (open) document.querySelectorAll('details').forEach(d => { d.dataset.o = d.open ? 1 : 0; d.open = true; }); const over = document.documentElement.scrollWidth - innerWidth;
      const img = [...document.images].filter(i => i.offsetParent && i.complete && i.src && !i.naturalWidth).map(i => i.getAttribute('src').slice(0, 60)).filter(u => !new RegExp(skip).test(u)); if (open) document.querySelectorAll('details').forEach(d => { d.open = d.dataset.o === '1'; }); return { over, img }; }, [open, skip]);
    await p.screenshot({ path: path.join(out, `${name.replace(/\.html$/, '')}_${w}_${c}.png`), fullPage: true });
    const tabs = await p.locator('[role=tab]').count(), R = [];
    for (let i = 0; i < Math.max(1, tabs); i++) { let n = '전체'; if (tabs) { const t = p.locator('[role=tab]').nth(i); n = (await t.innerText()).trim().split('\n')[0]; await t.click(); await p.waitForTimeout(220); }
      const a = await look(false), d = await look(true); if (a.over > 0 || d.over > 0 || a.img.length) R.push(`${n}: 옆넘침 ${a.over} · 펼친 뒤 ${d.over} · 깨진 그림 ${a.img.slice(0, 4).join(', ') || 0}`); }
    if (er.length || R.length) bad++; await cx.close();
    return `${w} ${c} | 탭 ${tabs} | 오류 ${er.length ? er.slice(0, 3).join(' / ') : 0} | 없는 파일 ${no.size ? [...no].slice(0, 8).join(', ') : 0} | ${R.length ? R.join(' ; ') : '넘침 없음 · 그림 정상'}`;
  }));
  console.log(name + '\n' + lines.join('\n') + '\n' + (bad ? `❌ 볼 곳 ${bad}개` : '✅ 모두 통과')); await b.close(); srv.close();
});
