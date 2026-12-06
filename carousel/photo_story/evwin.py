# 3만 이벤트 당첨자 발표 피드 (12/7 · 5장) — event30k_v2.py 디자인(검정 + 금색) 그대로 · 아이디는 일부만
# 렌더 결과(cwin.html · cwin_slide_*.png)엔 정답이 들어가서 저장소에 안 올려요
# python3 evwin.py → node render66.js cwin → ../cwin_slide_01~05.png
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
.rules p { font-size:34px; line-height:1.55; padding:14px 0; border-bottom:1.5px dashed var(--line); }
</style>''', 1)
N = 5
def frame(n):
    return (f'<div class="frame"></div><div class="num">{n} / {N}</div><div class="hd">팔로워 3만 감사 이벤트 · 당첨자 발표</div>'
            '<div class="ft"><span>@mszexc</span><span>남자어 번역 퀴즈 10</span></div>')
def sec(n, body, bg=None):
    b = f'<img class="bgimg" src="{bg}">' if bg else ''
    return f'<section class="slide" id="s{n}">{b}{body}{frame(n)}</section>\n'
W = [('🥇', '1', '오마카세 런치 식사권 · 20만 원 상당', 'jja***g'), ('🥈', '2', '오뎅바 식사권 · 10만 원 상당', 'seo***g'), ('🥉', '3', '와인바 이용권 · 5만 원 상당', 'goc***_')]
FIVE = ['hs***u', 'two***e', 'sim***t', 'uki***8', 'ter***c']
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
cells = ''.join(f'<div><small>Q{i}</small><b>{k}</b></div>' for i, k in enumerate(KEY, 1))
S.append(sec(2, f'''<div class="in"><div class="eyebrow">ANSWER · 정답</div><div class="big" style="font-size:72px">{"-".join(map(str, KEY))}</div>
<div class="ans">{cells}</div>
<div class="sm">10문제를 전부 맞힌 분은 <b class="gold">딱 한 분</b>이었어요.<br>9개 맞힌 분이 다섯 분, 한 문제 차이로 순위가 갈렸어요.</div></div></div>''', bg='pev/05.jpg'))
rk = ''.join(f'<div class="rk"><div class="medal m{n}">{n}</div><div><div class="wid">{w} 님</div><div class="pz">{n}등 · {p}</div></div></div>' for m, n, p, w in W)
S.append(sec(3, f'''<div class="in"><div class="eyebrow">WINNERS · 1~3등</div><div class="rank">{rk}</div>
<div class="sm">1등은 10개 만점 중 "요즘 좀 바빠" 번역이 가장 좋은 분이에요.</div></div>''', bg='pev/09.jpg'))
five = ''.join(f'<div>{x} 님</div>' for x in FIVE)
S.append(sec(4, f'''<div class="in"><div class="eyebrow">WINNERS · 4~5등</div>
<div class="rk"><div class="medal m4">4</div><div><div class="wid">hel***e 님</div><div class="pz">4등 · 스타벅스 3만 원권</div></div></div>
<div class="mid" style="font-size:38px">5등 · 스타벅스 아메리카노</div><div class="five">{five}</div></div>''', bg='pev/07.jpg'))
S.append(f'''<section class="slide" id="s5"><img class="photo" src="pev/20.jpg"><div class="fade"></div>
<div class="num" style="color:#fff">5 / {N}</div>
<div class="endcard"><div class="eyebrow">이렇게 정했어요</div><div class="rules">
<p>많이 맞힌 순 → 같으면 댓글을 먼저 쓴 순</p>
<p>비공개 계정 · 수정한 댓글은 공정하게 제외했어요</p>
<p>당첨되신 분께는 DM으로 연락드릴게요</p></div>
<div class="big gold" style="font-size:60px;margin-top:6px">3만 명, 정말 고마워요.</div></div></section>
''')
open('cwin.html', 'w', encoding='utf-8').write(CSS + ''.join(S) + '</body></html>')
print('ok', len(S))
