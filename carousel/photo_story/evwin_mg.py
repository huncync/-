# 3만 이벤트 당첨자 발표 · 모션그래픽판 (12/7 지훈님 요청: 사진 대신 모션그래픽 · 표지는 "팔로워 3만 감사 이벤트"만 · 1등은 표지에 공개 X)
# 3장 모두 영상(1080x1350): ① 30,000 카운터 + 제목 ② 정답 → 5등부터 1등까지 차례로 공개 ③ 정한 기준 + 고마워요
# 렌더 결과(cwin_mg.html · cwin_mg_*.mp4)엔 정답이 들어가서 저장소에 안 올려요
# python3 evwin_mg.py → node render_mg.js → ../cwin_mg_01~03.mp4 (+ 마지막 프레임 .png)
import os, re, json
from evwin import W, FIVE, KEY, CSS
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
FOURTH = 'goc***_'

css = CSS.replace('</style>', '''
body { background:#000; margin:0; } .slide { margin:0; display:none; }
.slide.on { display:block; }
.mgbg { position:absolute; inset:0; background:radial-gradient(120% 80% at 50% 38%, #1d1a14 0%, #0f0e0c 55%, #090807 100%); }
.lines { position:absolute; inset:-200px; opacity:.10; background:repeating-linear-gradient(135deg, var(--gold) 0 2px, transparent 2px 46px); }
.glow { position:absolute; left:50%; top:40%; width:1100px; height:1100px; margin:-550px 0 0 -550px; border-radius:50%; background:radial-gradient(circle, rgba(217,177,102,.28), rgba(217,177,102,0) 62%); }
canvas.cf { position:absolute; inset:0; }
.fl { position:absolute; background:var(--gold); opacity:.55; }
.cnt { position:absolute; left:0; right:0; top:300px; text-align:center; font-family:var(--serif); font-weight:900; font-size:210px; color:var(--gold); letter-spacing:-.01em; font-variant-numeric:tabular-nums; }
.cntl { position:absolute; left:0; right:0; top:560px; text-align:center; font-size:30px; font-weight:700; letter-spacing:.5em; color:var(--muted); }
.ttl { position:absolute; left:0; right:0; text-align:center; font-family:var(--serif); font-weight:900; color:var(--ivory); line-height:1.15; }
.ttl span { display:inline-block; }
.cue { position:absolute; left:0; right:0; bottom:118px; text-align:center; font-size:38px; font-weight:700; color:var(--gold); }
.cue small { display:block; font-size:26px; color:var(--muted); font-weight:500; margin-top:10px; letter-spacing:.06em; }
.w2 .in { top:120px; bottom:120px; gap:22px; }
.key { font-family:var(--serif); font-size:64px; font-weight:900; color:var(--gold); letter-spacing:.04em; line-height:1.1; }
.key i { font-style:normal; display:inline-block; }
.w2 .sm { font-size:28px; display:block; }
.w2 .rank { gap:12px; } .w2 .rk { grid-template-columns:76px 1fr; gap:22px; padding:16px 26px; border-radius:16px; }
.w2 .medal { width:68px; height:68px; font-size:36px; } .w2 .wid { font-size:42px; } .w2 .pz { font-size:25px; }
.w2 .five { grid-template-columns:repeat(3,1fr); gap:10px; } .w2 .five div { font-size:30px; padding:14px 6px; border-radius:12px; }
.w2 .lab { font-size:28px; font-weight:700; color:var(--muted); margin-bottom:-8px; }
.rk.top { border-color:var(--gold); }
.end3 { position:absolute; left:92px; right:92px; top:250px; display:grid; gap:10px; }
.end3 .rules p { font-size:36px; line-height:1.5; padding:22px 0; border-bottom:1.5px dashed var(--line); }
.thx { position:absolute; left:0; right:0; top:820px; text-align:center; font-family:var(--serif); font-weight:900; font-size:92px; line-height:1.2; color:var(--gold); }
.thx2 { position:absolute; left:0; right:0; top:1060px; text-align:center; font-size:30px; color:var(--muted); }
</style>''', 1)

def frame(n, hd=True):
    return (('<div class="frame"></div>' if hd else '') + f'<div class="num">{n} / 3</div>'
            + ('<div class="hd">팔로워 3만 감사 이벤트 · 당첨자 발표</div>' if hd else '')
            + '<div class="ft"><span>@mszexc</span><span>남자어 번역 퀴즈 10</span></div>')
BG = '<div class="mgbg"></div><div class="lines"></div><div class="glow"></div>'

s1 = (f'<section class="slide" id="s1">{BG}<div class="fl" id="fl1"></div><div class="fl" id="fl2"></div><div class="fl" id="fl3"></div><div class="fl" id="fl4"></div>'
      '<div class="cnt" id="cnt">0</div><div class="cntl" id="cntl">FOLLOWERS</div>'
      '<div class="ttl" id="t1" style="top:700px;font-size:120px"><span>팔로워 3만</span></div>'
      '<div class="ttl" id="t2" style="top:850px;font-size:120px"><span>감사 이벤트</span></div>'
      '<div class="cue" id="cue">1등은 누구일까요? <b id="arw">→</b></div>'
      '<canvas class="cf" id="cf1" width="1080" height="1350"></canvas>' + frame(1, False) + '</section>')

digits = ''.join(f'<i data-k="{i}">{k}</i>' + ('<i data-k="-">-</i>' if i < 9 else '') for i, k in enumerate(KEY))
cards = ''.join(f'<div class="rk{" top" if n == "1" else ""}" data-r="{n}"><div class="medal m{n}">{n}</div><div><div class="wid">{w} 님</div><div class="pz">{n}등 · {p}</div></div></div>' for m, n, p, w in W)
cards += f'<div class="rk" data-r="4"><div class="medal m4">4</div><div><div class="wid">{FOURTH} 님</div><div class="pz">4등 · 스타벅스 3만 원권</div></div></div>'
five = ''.join(f'<div data-f="{i}">{x} 님</div>' for i, x in enumerate(FIVE))
s2 = (f'<section class="slide w2" id="s2">{BG}<div class="in">'
      f'<div class="eyebrow" id="e1">ANSWER · 정답 (Q1 → Q10)</div><div class="key" id="key">{digits}</div>'
      '<div class="sm" id="sm2">10개 만점은 <b class="gold">두 분</b> · 9개 맞힌 분이 다섯 분이었어요.</div>'
      '<div class="eyebrow" id="e2" style="margin-top:10px">WINNERS · 당첨자</div>'
      f'<div class="rank">{cards}</div><div class="lab" id="lab5">5등 · 스타벅스 아메리카노</div><div class="five">{five}</div></div>'
      '<canvas class="cf" id="cf2" width="1080" height="1350"></canvas>' + frame(2) + '</section>')

s3 = (f'<section class="slide" id="s3">{BG}<div class="end3"><div class="eyebrow" id="e3">이렇게 정했어요</div><div class="rules">'
      '<p data-p="0">많이 맞힌 순 → 같으면 댓글을 먼저 쓴 순</p><p data-p="1">마감(12/6 23:59) 뒤 댓글 · 비공개 계정 · 수정한 댓글은 공정하게 제외했어요</p>'
      '<p data-p="2">당첨되신 분께는 DM으로 연락드릴게요</p></div></div>'
      '<div class="thx" id="thx">3만 명,<br>정말 고마워요.</div><div class="thx2" id="thx2">참여해 주신 모든 분께</div>'
      '<canvas class="cf" id="cf3" width="1080" height="1350"></canvas>' + frame(3) + '</section>')

JS = r'''<script>
const T = {1: 6, 2: 10, 3: 6};
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const pr = (t, a, b) => cl((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3);
const eb = x => { const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
function rng(s) { return () => (s = (s * 16807) % 2147483647) / 2147483647; }
const COLS = ['#d9b166', '#f4ecdc', '#a87a2e', '#f3d48a'];
function confetti(n, seed, x, y, spread, up) { const r = rng(seed); return Array.from({length: n}, () => ({x: x + (r() - .5) * spread, y: y + (r() - .5) * 40, vx: (r() - .5) * 700, vy: -up * (.4 + r() * .8), rot: r() * 6.3, vr: (r() - .5) * 10, c: COLS[Math.floor(r() * 4)], w: 10 + r() * 12, h: 6 + r() * 8, sw: r() * 6.3})); }
const CF = {1: confetti(90, 7, 540, 420, 300, 900), 2: confetti(70, 11, 540, 470, 600, 700), 3: confetti(80, 23, 540, -40, 1100, -60)};
function drawCf(id, list, dt, G = 420) {
  const c = document.getElementById(id), g = c.getContext('2d'); g.clearRect(0, 0, 1080, 1350);
  if (dt <= 0) return;
  for (const p of list) {
    const x = p.x + p.vx * dt * Math.exp(-dt * .6) + Math.sin(p.sw + dt * 3) * 18, y = p.y + p.vy * dt + G * dt * dt * .5;
    if (y > 1400) continue;
    g.save(); g.translate(x, y); g.rotate(p.rot + p.vr * dt); g.globalAlpha = cl(1.4 - dt * .12, .35, 1);
    g.fillStyle = p.c; g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.abs(Math.cos(p.sw + dt * 5))); g.restore();
  }
}
function bg(sec, t) {
  sec.querySelector('.lines').style.transform = `translate(${(t * 22) % 65}px, 0)`;
  const k = .9 + .08 * Math.sin(t * 1.6); sec.querySelector('.glow').style.transform = `scale(${k})`;
}
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
function show(el, a, t, dy = 24, d = .45) { const x = eo(pr(t, a, a + d)); el.style.opacity = x; el.style.transform = `translateY(${(1 - x) * dy}px)`; }
function render(s, t) {
  $$('.slide').forEach(e => e.classList.toggle('on', e.id === 's' + s)); const sec = $('#s' + s); bg(sec, t);
  if (s === 1) {
    const f = eo(pr(t, 0, .8)), I = 34;
    Object.assign($('#fl1').style, {left: I + 'px', top: I + 'px', height: '2px', width: (1012 * f) + 'px'});
    Object.assign($('#fl2').style, {right: I + 'px', top: I + 'px', width: '2px', height: (1282 * f) + 'px'});
    Object.assign($('#fl3').style, {right: I + 'px', bottom: I + 'px', height: '2px', width: (1012 * f) + 'px'});
    Object.assign($('#fl4').style, {left: I + 'px', bottom: I + 'px', width: '2px', height: (1282 * f) + 'px'});
    const c = eo(pr(t, .2, 1.9)); $('#cnt').textContent = Math.round(30000 * c).toLocaleString('en-US');
    $('#cnt').style.transform = `scale(${1 + .06 * Math.sin(Math.PI * pr(t, 1.9, 2.3))})`;
    show($('#cntl'), 1.7, t, 10);
    for (const [id, a] of [['#t1', 2.0], ['#t2', 2.3]]) { const x = eo(pr(t, a, a + .6)); const e = $(id); e.style.clipPath = `inset(0 ${(1 - x) * 100}% 0 0)`; e.style.transform = `translateY(${(1 - x) * 20}px)`; }
    show($('#cue'), 3.1, t, 16); $('#arw').style.display = 'inline-block'; $('#arw').style.transform = `translateX(${t > 3.1 ? 10 * Math.sin((t - 3.1) * 5) : 0}px)`;
    drawCf('cf1', CF[1], t - 1.9);
  } else if (s === 2) {
    show($('#e1'), 0, t, 10, .3);
    $$('#key i').forEach((e, i) => { const a = .3 + Math.floor(i / 2) * .12 + (i % 2) * .06; const x = pr(t, a, a + .25); e.style.opacity = x; e.style.transform = `scale(${.6 + .4 * eb(x)})`; });
    show($('#sm2'), 1.6, t, 10); show($('#e2'), 2.0, t, 10); show($('#lab5'), 2.2, t, 10);
    $$('.five div').forEach((e, i) => { const x = pr(t, 2.3 + i * .12, 2.3 + i * .12 + .3); e.style.opacity = x; e.style.transform = `scale(${.7 + .3 * eb(x)})`; });
    const at = {4: 3.3, 3: 4.1, 2: 4.9, 1: 6.0};
    $$('.rk').forEach(e => { const a = at[e.dataset.r], x = pr(t, a, a + .5); e.style.opacity = x; e.style.transform = `translateX(${(1 - eo(x)) * -60}px) scale(${e.dataset.r === '1' ? .9 + .1 * eb(x) : 1})`; });
    const top = $('.rk.top'), g = Math.max(0, Math.sin(Math.PI * pr(t, 6.0, 7.4))) ;
    top.style.boxShadow = `0 0 ${10 + 50 * g}px rgba(217,177,102,${.15 + .55 * g})`;
    drawCf('cf2', CF[2], t - 6.0, 1100);
  } else {
    show($('#e3'), .2, t, 10);
    $$('.rules p').forEach((e, i) => show(e, .5 + i * .4, t, 14));
    const x = eo(pr(t, 2.0, 2.8)); $('#thx').style.clipPath = `inset(0 ${(1 - x) * 100}% 0 0)`;
    const sh = pr(t, 2.9, 3.9); $('#thx').style.textShadow = sh > 0 && sh < 1 ? `0 0 ${30 * Math.sin(Math.PI * sh)}px rgba(243,212,138,.9)` : 'none';
    show($('#thx2'), 3.0, t, 10);
    drawCf('cf3', CF[3], t - 2.0);
  }
}
window.READY = true;
</script>'''
open('cwin_mg.html', 'w', encoding='utf-8').write(css + s1 + s2 + s3 + JS + '</body></html>')
print('ok')
