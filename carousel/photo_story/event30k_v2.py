# 팔로워 3만 이벤트 · 2판 디자인 (12/1) — 평소 캐러셀(노랑 자막 상자)과 한눈에 다르게: 검정 + 금색 · 초대장 표지 · 퀴즈쇼 카드
# 후킹: "이 10문제 다 맞히면, 오마카세 쏩니다" · 문제 · 정답 · 조건 · 기간은 event30k.py 그대로 (정답은 저장소에 없음)
# python3 event30k_v2.py → node render66.js cev → ../cev_slide_01~20.png
import os, sys, html
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
os.chdir(D)
import event30k as EV
e = html.escape

DIFF = ['쉬움'] * 5 + ['중간'] * 2 + ['어려움'] * 2 + ['제일 어려움']
BG = ['pev/05.jpg', 'pev/07.jpg', 'pev/09.jpg', 'pev/11.jpg', 'pev/13.jpg', 'pev/15.jpg', 'pev/17.jpg', 'pev/19.jpg']  # pev/03(백화점 봉투 로고)은 뺌
Q10 = ('읽씹하던 남자가 다시 연락할 때', '맞는 것을 모두 고르면?',
       ['핑계(링크 · 사진)가 생기면 연락한다', '내가 연락을 더 자주 할수록 빨리 돌아온다',
        '밤에 온 "자?"는 마음보다 외로움일 때가 많다', '다시 온 연락이 나에게 질문을 하면 진심이다'],
       ['ㄱ, ㄴ', 'ㄱ, ㄷ, ㄹ', 'ㄴ, ㄷ, ㄹ', 'ㄱ, ㄴ, ㄷ, ㄹ'])

CSS = '''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&family=Noto+Serif+KR:wght@600;700;900&display=block">
<style>
:root { --bg:#0f0e0c; --card:#191713; --line:rgba(217,177,102,.38); --gold:#d9b166; --deep:#a87a2e; --ivory:#f4ecdc; --muted:#b3a993;
  --serif:'Noto Serif KR',serif; --sans:'Noto Sans KR',sans-serif; }
* { box-sizing:border-box; margin:0; padding:0; }
body { background:#333; font-family:var(--sans); word-break:keep-all; color:var(--ivory); }
.slide { width:1080px; height:1350px; position:relative; overflow:hidden; margin-bottom:20px; background:var(--bg); }
.bgimg { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; filter:saturate(.7) brightness(.32); }
.photo { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; filter:saturate(.85) brightness(.92); }
.slide.vid { background:transparent; }
.vid .fade { height:42%; }
.vid .ticket { bottom:84px; padding:30px 44px 28px; }
.vid .ticket:before, .vid .ticket:after { top:148px; }
.vid .hook1 { font-size:52px; margin-top:14px; } .vid .hook2 { font-size:84px; }
.vid .perf { margin:18px -10px 16px; } .vid .prize { font-size:32px; } .vid .prize b { font-size:38px; }
.vid .ticket .sm { display:none; } .vid .next { bottom:34px; }
.fade { position:absolute; left:0; right:0; bottom:0; height:70%; background:linear-gradient(transparent, rgba(10,9,8,.92) 62%); }
.frame { position:absolute; inset:34px; border:1.5px solid var(--line); border-radius:8px; pointer-events:none; }
.num { position:absolute; right:58px; top:58px; font-size:26px; color:var(--muted); letter-spacing:.06em; }
.hd { position:absolute; left:64px; top:58px; font-size:24px; font-weight:700; color:var(--gold); letter-spacing:.12em; }
.ft { position:absolute; left:64px; right:64px; bottom:58px; display:flex; justify-content:space-between; font-size:24px; color:var(--muted); }
.in { position:absolute; left:92px; right:92px; top:150px; bottom:150px; display:flex; flex-direction:column; justify-content:center; gap:30px; }
.serif { font-family:var(--serif); }
.gold { color:var(--gold); }
.eyebrow { font-size:28px; font-weight:700; color:var(--gold); letter-spacing:.14em; }
.big { font-family:var(--serif); font-weight:900; font-size:84px; line-height:1.18; letter-spacing:-.02em; }
.mid { font-size:46px; font-weight:700; line-height:1.42; }
.sm { font-size:32px; color:var(--muted); line-height:1.55; }
/* 표지 초대장 */
.ticket { position:absolute; left:64px; right:64px; bottom:120px; background:rgba(15,14,12,.94); border:3px solid var(--gold); border-radius:22px; padding:44px 52px 40px; }
.ticket:before, .ticket:after { content:''; position:absolute; top:186px; width:44px; height:44px; border-radius:50%; background:#0f0e0c; border:3px solid var(--gold); }
.ticket:before { left:-25px; clip-path:inset(0 0 0 50%); } .ticket:after { right:-25px; clip-path:inset(0 50% 0 0); }
.trow { display:flex; justify-content:space-between; font-size:28px; font-weight:700; color:var(--gold); letter-spacing:.06em; }
.hook1 { font-family:var(--serif); font-weight:700; font-size:64px; line-height:1.2; margin-top:22px; }
.hook2 { font-family:var(--serif); font-weight:900; font-size:96px; line-height:1.1; color:var(--gold); letter-spacing:-.03em; }
.perf { border-top:3px dashed var(--line); margin:30px -10px 26px; }
.prize { display:flex; justify-content:space-between; align-items:baseline; font-size:36px; }
.prize b { font-size:44px; font-weight:900; }
.next { position:absolute; right:64px; bottom:56px; font-size:26px; color:var(--ivory); text-shadow:0 1px 8px rgba(0,0,0,.7); }
/* 순위 */
.rank { display:grid; gap:22px; }
.rk { display:grid; grid-template-columns:110px 1fr; align-items:center; gap:28px; background:var(--card); border:1.5px solid var(--line); border-radius:20px; padding:30px 36px; }
.medal { width:96px; height:96px; border-radius:50%; display:grid; place-items:center; font-family:var(--serif); font-weight:900; font-size:50px; color:#1a1610; }
.m1 { background:linear-gradient(145deg,#f3d48a,#b8862f); } .m2 { background:linear-gradient(145deg,#eceae4,#a8a59c); } .m3 { background:linear-gradient(145deg,#e7b48a,#9a5f33); }
.m4 { background:var(--bg); border:2px solid var(--gold); color:var(--gold); }
.rk .t { font-size:28px; color:var(--muted); } .rk .p { font-size:42px; font-weight:900; line-height:1.3; } .rk .v { font-size:30px; color:var(--gold); font-weight:700; }
/* 단계 카드 */
.step { background:var(--card); border:1.5px solid var(--line); border-radius:22px; padding:36px 40px; display:grid; gap:12px; }
.step .k { font-size:28px; font-weight:900; color:var(--gold); letter-spacing:.08em; }
.step .t { font-size:44px; font-weight:900; line-height:1.35; }
.step .s { font-size:30px; color:var(--muted); }
/* 퀴즈 카드 */
.qtop { display:flex; justify-content:space-between; align-items:center; }
.qno { font-family:var(--serif); font-weight:900; font-size:76px; color:var(--gold); line-height:1; }
.qno small { font-size:36px; color:var(--muted); font-weight:700; }
.chip { font-size:26px; font-weight:900; padding:10px 22px; border-radius:999px; border:2px solid var(--gold); color:var(--gold); }
.chip.hard { background:var(--gold); color:#14110c; }
.bar { display:grid; grid-template-columns:repeat(10,1fr); gap:8px; }
.bar i { height:8px; border-radius:4px; background:rgba(244,236,220,.16); } .bar i.on { background:var(--gold); }
.premise { align-self:flex-start; font-size:28px; color:var(--ivory); background:rgba(217,177,102,.16); border-radius:10px; padding:10px 18px; }
.ask { font-size:52px; font-weight:900; line-height:1.38; }
.opts { display:grid; gap:16px; }
.opt { display:grid; grid-template-columns:64px 1fr; align-items:center; gap:22px; background:rgba(25,23,19,.92); border:1.5px solid var(--line); border-radius:18px; padding:22px 28px; font-size:36px; line-height:1.4; }
.opt b { width:64px; height:64px; border-radius:50%; border:2px solid var(--gold); color:var(--gold); display:grid; place-items:center; font-family:var(--serif); font-size:34px; }
.stmts { display:grid; gap:12px; background:rgba(25,23,19,.92); border:1.5px solid var(--line); border-radius:18px; padding:24px 30px; }
.stmts div { font-size:32px; line-height:1.45; } .stmts b { color:var(--gold); margin-right:12px; }
.opts2 { display:grid; grid-template-columns:1fr 1fr; gap:14px; }
.opts2 .opt { font-size:34px; padding:18px 22px; grid-template-columns:56px 1fr; } .opts2 .opt b { width:56px; height:56px; font-size:30px; }
.qhint { font-size:26px; color:var(--muted); }
/* 답안지 */
.sheet { background:var(--ivory); color:#1a1610; border-radius:20px; padding:44px 46px; display:grid; gap:26px; }
.sheet h3 { font-family:var(--serif); font-size:46px; font-weight:900; }
.cells { display:grid; grid-template-columns:repeat(5,1fr); gap:14px; }
.cell { border:2px solid #a87a2e; border-radius:12px; height:110px; display:grid; grid-template-rows:auto 1fr; padding:8px 12px; }
.cell span { font-size:24px; font-weight:900; color:#a87a2e; }
.sub { font-size:32px; border-bottom:2px solid #a87a2e; padding-bottom:12px; }
.sheet p { font-size:26px; color:#6d6556; line-height:1.5; }
/* 규칙 */
.rules { display:grid; gap:18px; }
.rules div { display:grid; grid-template-columns:22px 1fr; gap:22px; font-size:36px; line-height:1.45; align-items:baseline; }
.rules div:before { content:''; width:14px; height:14px; border-radius:50%; background:var(--gold); transform:translateY(-4px); }
.send { position:absolute; left:64px; top:52px; background:var(--ivory); color:#1a1610; font-size:36px; font-weight:900; border:4px solid var(--gold); border-radius:999px; padding:12px 30px; box-shadow:0 6px 18px rgba(0,0,0,.4); }
.endcard { position:absolute; left:64px; right:64px; bottom:120px; background:rgba(15,14,12,.94); border:3px solid var(--gold); border-radius:22px; padding:40px 48px; display:grid; gap:16px; }
</style></head><body>
'''


def frame(n, total=20, head=True):
    return (f'<div class="frame"></div><div class="num">{n} / {total}</div>'
            + ('<div class="hd">팔로워 3만 감사 이벤트</div>' if head else '')
            + '<div class="ft"><span>@mszexc</span><span>남자어 번역 퀴즈 10</span></div>')


def sec(n, body, bg=None, head=True):
    b = f'<img class="bgimg" src="{bg}">' if bg else ''
    return f'<section class="slide" id="s{n}">{b}{body}{frame(n, head=head)}</section>\n'


S = []
# 1 표지 · 초대장 · 12/2 표지를 지훈님 새 사진(pev/01n.jpg · 엘리베이터 셀카)으로 · 글 상자는 영상 때 줄인 크기 그대로(얼굴이 위에 보이게) · (이전: 12/1 영상(pev/IMG_3437.mov · 우산 셀카 · 지훈님 요청) → node render_ov.js cev 1 → python3 videv.py
S.append(f'''<section class="slide vid" id="s1"><img class="photo" src="pev/01n.jpg"><div class="fade"></div>
<div class="num" style="color:#fff">1 / 20</div>
<div class="ticket"><div class="trow"><span>팔로워 3만 감사 이벤트</span><span>~ 12/6(일)</span></div>
<div class="hook1">이 10문제 다 맞히면,</div><div class="hook2">오마카세 쏩니다</div>
<div class="perf"></div><div class="prize"><span>1등 · 오마카세 런치</span><b class="gold">20만 원 상당</b></div>
<div class="sm" style="margin-top:8px">총 9분께 · 남자어 번역 퀴즈 10문제</div></div>
<div class="next">넘겨보세요 →</div></section>
''')
# 2 감사
S.append(sec(2, '''<div class="in"><div class="eyebrow">THANK YOU</div><div class="big gold" style="font-size:190px">30,000</div>
<div class="mid">여러분 덕분에 3만이 됐어요.<br>그래서 <span class="gold">9분께</span> 선물을 드려요.</div>
<div class="sm">남자가 하는 말, 이번엔 여러분이 번역해 주세요.</div></div>'''))
# 3 상품 1~3
S.append(sec(3, '''<div class="in"><div class="eyebrow">GIFTS · 1~3등</div><div class="rank">
<div class="rk"><div class="medal m1">1</div><div><div class="t">1명</div><div class="p">오마카세 런치 식사권</div><div class="v">20만 원 상당</div></div></div>
<div class="rk"><div class="medal m2">2</div><div><div class="t">1명</div><div class="p">오뎅바 식사권</div><div class="v">10만 원 상당</div></div></div>
<div class="rk"><div class="medal m3">3</div><div><div class="t">1명</div><div class="p">와인바 이용권</div><div class="v">5만 원 상당</div></div></div>
</div></div>'''))
# 4 상품 4~5
S.append(sec(4, '''<div class="in"><div class="eyebrow">GIFTS · 4~5등</div><div class="rank">
<div class="rk"><div class="medal m4">4</div><div><div class="t">1명</div><div class="p">스타벅스 3만 원권</div></div></div>
<div class="rk"><div class="medal m4">5</div><div><div class="t">5명</div><div class="p">스타벅스 아메리카노</div></div></div>
</div><div class="sm">3등 다음 순서 1명이 4등, 그다음 5명이 5등이에요.<br>한 분당 한 가지 상품만 받을 수 있어요.</div></div>'''))
# 5 참여 방법
S.append(sec(5, '''<div class="in"><div class="eyebrow">HOW TO JOIN</div>
<div class="step"><div class="k">① 팔로우</div><div class="t">@mszexc 팔로우</div><div class="s">→ 발표 때까지 유지해 주세요</div></div>
<div class="step"><div class="k">② 댓글</div><div class="t">댓글 하나에<br>번호 10개 + 주관식 한 줄</div><div class="s">→ 예) 1-2-3-4-1-2-3-4-1-2 / 요즘 바빠 = ○○○</div></div>
</div>'''))
# 6 등수
S.append(sec(6, '''<div class="in"><div class="eyebrow">HOW TO WIN</div><div class="rank">
<div class="rk"><div class="medal m1">1</div><div class="p" style="font-size:38px">만점자 중<br>주관식 답이 가장 좋은 1명</div></div>
<div class="rk"><div class="medal m2">2</div><div class="p" style="font-size:38px">많이 맞힌 순 → 먼저 쓴 순<br>첫 번째 1명</div></div>
<div class="rk"><div class="medal m3">3</div><div class="p" style="font-size:38px">그다음 순서 1명</div></div>
</div><div class="sm">2등부터는 맞힌 개수 → 같으면 댓글을 먼저 쓴 분이 앞서요.<br>4 · 5등도 추첨 없이 이 순서대로 이어져요.</div></div>'''))
# 7~16 퀴즈
for i in range(10):
    n = i + 1
    bar = ''.join(f'<i class="{"on" if k <= i else ""}"></i>' for k in range(10))
    d = DIFF[i]
    chip = f'<span class="chip{" hard" if d in ("어려움", "제일 어려움") else ""}">{d}</span>'
    if n < 10:
        lab, ask, opts = EV.QS[i]
        body = (f'<div class="qtop"><div class="qno">Q{n}<small> / 10</small></div>{chip}</div><div class="bar">{bar}</div>'
                f'<div class="premise">{e(lab)}</div><div class="ask">{e(ask)}</div><div class="opts">'
                + ''.join(f'<div class="opt"><b>{"①②③④"[k]}</b><span>{e(o)}</span></div>' for k, o in enumerate(opts)) + '</div>')
    else:
        lab, ask, st, prs = Q10
        body = (f'<div class="qtop"><div class="qno">Q10<small> / 10</small></div>{chip}</div><div class="bar">{bar}</div>'
                f'<div class="premise">{e(lab)}</div><div class="ask" style="font-size:46px">{e(ask)}</div>'
                '<div class="stmts">' + ''.join(f'<div><b>{"ㄱㄴㄷㄹ"[k]}.</b>{e(t)}</div>' for k, t in enumerate(st)) + '</div>'
                '<div class="opts2">' + ''.join(f'<div class="opt"><b>{"①②③④"[k]}</b><span>{e(p)}</span></div>' for k, p in enumerate(prs)) + '</div>')
    body += '<div class="qhint">정답은 이 계정 게시물 안에 있어요 · 답은 댓글로</div>'
    S.append(sec(6 + n, f'<div class="in" style="gap:26px">{body}</div>', bg=BG[i % len(BG)]))
# 17 주관식 (12/2 9차 · 1등을 가리는 한 문제 · 댓글로)
S.append(sec(17, '''<div class="in"><div class="eyebrow">주관식 · 1등을 가리는 문제</div>
<div class="big" style="font-size:110px">"요즘 좀<br>바빠."</div>
<div class="mid">남자 입장에서 한 줄로 번역해서<br><span class="gold">번호와 같은 댓글에</span> 적어주세요.</div>
<div class="sm">예) 1-2-3-4-1-2-3-4-1-2 / 요즘 바빠 = ○○○<br>1등은 만점자 중 이 답이 가장 좋은 분 · 비슷하면 먼저 쓴 분.<br>안 써도 2~5등은 그대로 도전할 수 있어요.</div></div>'''))
# 18 답안지
cells = ''.join(f'<div class="cell"><span>{k}</span></div>' for k in range(1, 11))
S.append(sec(18, f'''<div class="in"><div class="eyebrow">ANSWER SHEET · 댓글로</div><div class="sheet">
<h3>답안지</h3><div class="cells">{cells}</div>
<p>번호 10개 + 주관식 한 줄을 댓글 하나에.<br>예) 1-2-3-4-1-2-3-4-1-2 / 요즘 바빠 = ○○○</p></div>
<div class="sm">한 사람당 처음 쓴 댓글 하나만 세요.<br>지우고 다시 쓰면 다시 쓴 시간이 기준이에요.</div></div>'''))
# 19 규칙
S.append(sec(19, '''<div class="in"><div class="eyebrow">꼭 확인하세요</div><div class="rules">
<div><p>@mszexc 팔로우 필수 (발표 때까지 유지)</p></div><div><p>공개 계정 · 게시물 3개 이상만 참여할 수 있어요</p></div>
<div><p>가계정 · 한 사람의 여러 계정 참여는 모두 제외</p></div><div><p>만 19세 이상 · 한 분당 한 가지 상품</p></div><div><p>응모는 댓글로만 · 한 사람당 첫 댓글 하나</p></div>
<div><p>응모 <span class="gold">12/6(일) 23:59</span>까지 · 발표 <span class="gold">12/7(월)</span> 스토리</p></div>
</div><div class="sm">참여가 저조하면 본 이벤트는 종료될 수 있어요 (먼저 공지해요).<br>본 이벤트는 Instagram과 관련이 없어요.</div></div>''', bg=BG[0]))
# 20 마지막 · 얼굴
S.append('''<section class="slide" id="s20"><img class="photo" src="pev/20.jpg"><div class="fade"></div>
<div class="send">같이 풀 친구에게 보내주세요 ↗</div><div class="num" style="color:#fff">20 / 20</div>
<div class="endcard"><div class="mid">정답은 전부,<br>이 계정 게시물 안에 있어요.</div>
<div class="big gold" style="font-size:72px">3만 명, 정말 고마워요.</div>
<div class="sm">응모 12/6(일) 23:59까지 · 발표 12/7(월)</div></div></section>
''')
assert len(S) == 20
open(os.path.join(D, 'cev.html'), 'w', encoding='utf-8').write(CSS + ''.join(S) + '</body></html>')
print('ok 20')
