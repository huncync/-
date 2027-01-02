// node render_mg.js [--stills] — cwin_mg.html의 3장을 프레임마다 그려 ../cwin_mg_0N.mp4 (30fps · 무음) + 마지막 프레임 png
const {chromium} = require('playwright'); const {spawn} = require('child_process'); const path = require('path');
const stills = process.argv.includes('--stills'); const fps = 30;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  await p.goto('file://' + path.join(__dirname, 'cwin_mg.html')); await p.waitForFunction(() => window.READY);
  await p.evaluate(async () => { await Promise.all(['900 120px "Noto Serif KR"', '700 30px "Noto Sans KR"', '500 30px "Noto Sans KR"'].map(f => document.fonts.load(f, '가나다0123'))); await document.fonts.ready; });
  for (const s of [1, 2, 3]) {
    const T = await p.evaluate(s => T[s], s); const out = path.join(__dirname, '..', `cwin_mg_0${s}`);
    if (stills) { for (const t of [T * .3, T * .6, T - .01]) { await p.evaluate(([s, t]) => render(s, t), [s, t]); await p.screenshot({path: `${out}_t${t.toFixed(1)}.png`}); } continue; }
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out + '.mp4'], {stdio: ['pipe', 'inherit', 'inherit']});
    const n = Math.round(T * fps);
    for (let i = 0; i < n; i++) { await p.evaluate(([s, t]) => render(s, t), [s, i / fps]); const buf = await p.screenshot({type: 'jpeg', quality: 94}); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    await p.evaluate(([s, t]) => render(s, t), [s, T - .01]); await p.screenshot({path: out + '.png'});
    console.log('done', out + '.mp4', n);
  }
  await b.close();
})();
