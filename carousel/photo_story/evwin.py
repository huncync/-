# 3만 이벤트 당첨자 발표 피드 (12/7 · 3장 · 12/7 5장 → 3장으로 줄임) — event30k_v2.py 디자인(검정 + 금색) 그대로 · 아이디는 일부만
# 렌더 결과(cwin.html · cwin_slide_*.png)엔 정답이 들어가서 저장소에 안 올려요
# python3 evwin.py → node render66.js cwin → ../cwin_slide_01~03.png
import os, ast, html
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
e = html.escape
src = open('event30k_v2.py', encoding='utf-8').read()
CSS = next(ast.literal_eval(n.value) for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'CSS')
CSS = CSS.replace('</style>', '''.wid { font-family:var(--serif); font-size:52px; font-weight:900; letter-spacing:.02em; }
.pz { font-size:30px; color:var(--muted); } .rk .p { font-size:40px; }
.ans { display:grid; grid-template-columns:repeat(5,1fr); gap:16px; }
.ans div { background:var(--card); border:1.5px solid var(--line); border-radius:16px; padding:18px 0; text-align:center; }
.ans small { display:block; font-size:24px; color:var(--muted); } .ans b { font-family:var(--serif); font-size:60px; color:var(--gold); line-height:1.1; }
.five { display:grid; grid-template-columns:1fr 1fr; gap:16px; } .five div { background:var(--card); border:1.5px solid var(--line); border-radius:16px; padding:22px 26px; font-family:var(--serif); font-size:40px; font-weight:900; text-align:center; }
.w2 .in { top:120px; bottom:120px; gap:22px; }
.key { font-family:var(--serif); font-size:64px; font-weight:900; color:var(--gold); letter-spacing:.04em; line-height:1.1; }
.w2 .sm { font-size:28px; }
.w2 .rank { gap:12px; } .w2 .rk { grid-template-columns:76px 1fr; gap:22px; padding:16px 26px; border-radius:16px; }
.w2 .medal { width:68px; height:68px; font-size:36px; } .w2 .wid { font-size:42px; } .w2 .pz { font-size:25px; }
.w2 .five { grid-template-columns:repeat(3,1fr); gap:10px; } .w2 .five div { font-size:30px; padding:14px 6px; border-radius:12px; }
.w2 .lab { font-size:28px; font-weight:700; color:var(--muted); margin-bottom:-8px; }
.rules p { font-size:34px; line-height:1.55; padding:14px 0; border-bottom:1.5px dashed var(--line); }
</style>''', 1)
N = 3
def frame(n):
    return (f'<div class="frame"></div><div class="num">{n} / {N}</div><div class="hd">팔로워 3만 감사 이벤트 · 당첨자 발표</div>'
            '<div class="ft"><span>@mszexc</span><span>남자어 번역 퀴즈 10</span></div>')
def sec(n, body, bg=None):
    b = f'<img class="bgimg" src="{bg}">' if bg else ''
    return f'<section class="slide" id="s{n}">{b}{body}{frame(n)}</section>\n'
W = [('🥇', '1', '오마카세 런치 식사권 · 20만 원 상당', 'jja***g'), ('🥈', '2', '오뎅바 식사권 · 10만 원 상당', 'qng***a'), ('🥉', '3', '와인바 이용권 · 5만 원 상당', 'seo***g')]  # 12/7 마감 전 만점 댓글(qngela.na) 추가로 한 칸씩 내려감
FIVE = ['hel***e', 'hs***u', 'two***e', 'sim***t', 'uki***8']
import re  # 정답은 저장소에 없음 → 비공개 .work/event/answers.txt 에서 읽어요
KEY = [int(m) for m in re.findall(r'^Q\d+ .*?→ (\d)', open(os.path.join(D, '../../.work/event/answers.txt'), encoding='utf-8').read(), re.M)]
assert len(KEY) == 10, KEY
S = []
S.append(f'''<section class="slide vid" id="s1"><img class="photo" src="pev/01n.jpg"><div class="fade"></div>
<div class="num" style="color:#fff">1 / {N}</div>
<div class="ticket"><div class="trow"><span>팔로워 3만 감사 이벤트</span><span>결과 발표</span></div>
<div class="hook1">남자어 번역 퀴즈 10</div><div class="hook2">당첨자 발표</div>
<div class="perf"></div><div class="prize"><span>1등 · 오마카세 런치</span><b class="gold">jja***g 님</b></div></div>
<div class="next">넘겨보세요 →</div></section>
''')
rk = ''.join(f'<div class="rk"><div class="medal m{n}">{n}</div><div><div class="wid">{w} 님</div><div class="pz">{n}등 · {p}</div></div></div>' for m, n, p, w in W)
rk += '<div class="rk"><div class="medal m4">4</div><div><div class="wid">goc***_ 님</div><div class="pz">4등 · 스타벅스 3만 원권</div></div></div>'
five = ''.join(f'<div>{x} 님</div>' for x in FIVE)
S.append(f'''<section class="slide w2" id="s2"><img class="bgimg" src="pev/05.jpg"><div class="in">
<div class="eyebrow">ANSWER · 정답 (Q1 → Q10)</div><div class="key">{"-".join(map(str, KEY))}</div>
<div class="sm">10개 만점은 <b class="gold">두 분</b> · 9개 맞힌 분이 다섯 분이었어요.</div>
<div class="eyebrow" style="margin-top:10px">WINNERS · 당첨자</div><div class="rank">{rk}</div>
<div class="lab">5등 · 스타벅스 아메리카노</div><div class="five">{five}</div></div>{frame(2)}</section>
''')
S.append(f'''<section class="slide" id="s3"><img class="photo" src="pev/20.jpg"><div class="fade"></div>
<div class="num" style="color:#fff">3 / {N}</div>
<div class="endcard"><div class="eyebrow">이렇게 정했어요</div><div class="rules">
<p>많이 맞힌 순 → 같으면 댓글을 먼저 쓴 순</p>
<p>비공개 계정 · 수정한 댓글은 공정하게 제외했어요</p>
<p>당첨되신 분께는 DM으로 연락드릴게요</p></div>
<div class="big gold" style="font-size:60px;margin-top:6px">3만 명, 정말 고마워요.</div></div></section>
''')
open('cwin.html', 'w', encoding='utf-8').write(CSS + ''.join(S) + '</body></html>')
print('ok', len(S))
