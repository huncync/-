# 소개 캐러셀 B안 v2 · 9장 (12/24 · 공부 장 빼고 일상(일렉트릭 바이크 · 헬스) · 계정 사용법 추가)
# 이전: 8장 (12/21 · 7 · 8장은 지훈님 요청으로 디자인 · 문구 교체(선언문 · 명함) · v2와 글 · 사진은 같고 디자인만 다름 · 장마다 글씨체 · 글자 상자 다르게 · 표지에 히즈모션)
# 사진은 intro.py가 만든 pintro/NN.jpg를 그대로 써요 → python3 intro.py 먼저
# python3 intro_b.py → node render66.js cintro_b → ../cintro_b_slide_NN.png
import html
e = html.escape

FONTS = ('Noto+Sans+KR:wght@500;900', 'Playfair+Display:wght@700;900', 'Noto+Serif+KR:wght@500;900', 'Gowun+Dodum', 'Nanum+Gothic+Coding:wght@400;700',
         'Diphylleia', 'Jua', 'Nanum+Gothic:wght@400;800', 'Song+Myung', 'Sunflower:wght@500;700', 'Gaegu:wght@700', 'Do+Hyeon')
CSS = '''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?''' + '&'.join('family=' + f for f in FONTS) + '''&display=block">
<style>
* { box-sizing:border-box; margin:0; padding:0; }
body { word-break:keep-all; background:#333; }
.slide { width:1080px; height:1350px; position:relative; overflow:hidden; margin-bottom:20px; background:#111; color:#151515; }
.slide img.bg { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; filter:saturate(.55) brightness(.85); }
.shade { position:absolute; left:0; right:0; bottom:0; height:62%; background:linear-gradient(transparent, rgba(0,0,0,.6)); }
.num { position:absolute; right:40px; top:40px; font:700 26px 'Sunflower',sans-serif; color:#fff; background:rgba(0,0,0,.45); border-radius:999px; padding:6px 18px; z-index:5; }
.hd, .ser { position:absolute; bottom:36px; font:500 28px 'Sunflower',sans-serif; color:rgba(255,255,255,.85); text-shadow:0 1px 6px rgba(0,0,0,.6); z-index:5; }
.hd { left:40px; } .ser { right:40px; }
.t { position:absolute; }

/* 1 표지 · 잡지 표지: 맨 위 영문 제호(Playfair) + 히즈모션 · 제목은 노토세리프 900 · 상자 없이 노란 밑줄 */
#s1 .mast { position:absolute; left:0; right:0; top:5%; text-align:center; font:900 128px/1 'Playfair Display',serif; letter-spacing:.04em; color:#fff; text-shadow:0 4px 24px rgba(0,0,0,.45); }
#s1 .sub { position:absolute; left:0; right:0; top:15.6%; text-align:center; font:500 34px 'Noto Serif KR'; color:#fff; letter-spacing:.5em; text-shadow:0 2px 10px rgba(0,0,0,.6); }
#s1 .t { left:6%; right:6%; top:63%; color:#fff; font-family:'Noto Serif KR'; text-shadow:0 2px 16px rgba(0,0,0,.7); }
#s1 .a { font-size:52px; font-weight:500; } #s1 .b { font-size:112px; font-weight:900; line-height:1.15; margin-top:6px; }
#s1 .b span { background:linear-gradient(transparent 62%, #ffcb3d 62%, #ffcb3d 90%, transparent 90%); color:#fff; padding:0 6px; }
#s1 .c { font-size:34px; font-weight:500; margin-top:22px; color:#eee; }

/* 2 이별 · 영화 자막: 위아래 검은 띠 + 가운데 흰 자막(고운돋움) */
#s2 .bar { position:absolute; left:0; right:0; height:15%; background:#000; z-index:2; }
#s2 .bar.top { top:0; } #s2 .bar.bot { bottom:0; }
#s2 .t { left:0; right:0; bottom:17%; text-align:center; color:#fff; font-family:'Gowun Dodum'; text-shadow:0 0 8px #000, 0 2px 3px #000; }
#s2 .a { font-size:46px; line-height:1.5; } #s2 .b { font-size:46px; line-height:1.5; margin-top:26px; color:#ffe07a; }

/* 3 카톡 번역 · 사전 항목: 디필레아 · 표제어 + 뜻풀이 */
#s3 .t { left:6%; right:6%; top:55%; background:rgba(250,248,242,.96); padding:36px 44px; border-radius:4px; font-family:'Diphylleia'; }
#s3 .w { font-size:72px; } #s3 .w small { font-size:32px; color:#777; margin-left:14px; }
#s3 .pos { display:inline-block; font-size:26px; border:2px solid #151515; border-radius:6px; padding:0 10px; margin:10px 0 16px; }
#s3 .d { font-size:40px; line-height:1.5; } #s3 .d b { background:#ffcb3d; font-weight:400; padding:0 4px; }
#s3 .ex { font-size:30px; color:#666; margin-top:14px; }

/* 4 핵심 장 · 네온: 어두운 사진 + 노란 빛 글씨(주아) */
#s4 img.bg { filter:saturate(.3) brightness(.4); }
#s4 .t { left:0; right:0; top:52%; text-align:center; font-family:'Jua'; }
#s4 .a { font-size:50px; color:#fff; text-shadow:0 0 12px rgba(255,255,255,.6); }
#s4 .b { font-size:92px; line-height:1.2; color:#fff6c2; margin-top:22px; text-shadow:0 0 6px #ffcb3d, 0 0 18px #ffcb3d, 0 0 42px #ffb300, 0 0 80px #ff9d00; }
#s4 .c { font-size:34px; color:#ddd; margin-top:30px; }

/* 5 번역 예시 · 번역기 화면: 두 칸 카드(나눔고딕) + 가운데 화살표 */
#s5 .t { left:6%; right:6%; top:44%; background:#fff; border-radius:28px; overflow:hidden; box-shadow:0 18px 40px rgba(0,0,0,.45); font-family:'Nanum Gothic'; }
#s5 .row { padding:30px 40px; } #s5 .row + .row { border-top:2px solid #eee; background:#fffaf0; }
#s5 .lang { font-size:26px; font-weight:800; color:#888; letter-spacing:.06em; }
#s5 .q { font-size:72px; font-weight:800; margin-top:6px; }
#s5 .ans { font-size:44px; font-weight:800; line-height:1.4; margin-top:8px; } #s5 .ans b { color:#d98b00; }
#s5 .no { font-size:34px; color:#aaa; text-decoration:line-through; margin-top:6px; }
#s5 .hd2 { position:absolute; left:6%; top:37%; font:800 40px 'Nanum Gothic'; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.7); }

#s3 .hd2 { font-size:38px; color:#8a6a1d; border-bottom:2px solid #d9cfb4; padding-bottom:12px; margin-bottom:14px; }

/* 6 사람 박지훈 · 다이어리: 살짝 기운 마스킹 테이프 위 손글씨(개구) */
#s6 .t { left:6%; top:61%; font-family:'Gaegu'; font-weight:700; }
#s6 .a { font-size:50px; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.85); margin-bottom:14px; }
#s6 .b span { display:table; font-size:74px; line-height:1.1; padding:14px 34px; background:#fbf6e6; transform:rotate(-1.5deg); box-shadow:0 10px 22px rgba(0,0,0,.35); margin-bottom:18px; }
#s6 .b span + span { background:#ffcb3d; transform:rotate(1.2deg); margin-left:60px; }
#s6 .c { font-size:46px; color:#fff; margin-top:24px; text-shadow:0 2px 10px rgba(0,0,0,.85); }

/* 7 지키는 것 · 선언문 포스터: 상자 없이 큰 흰 글씨 + 노란 세로줄 + 큰 번호(노토산스 900) */
#s7 img.bg { filter:saturate(.4) brightness(.55); }
#s7 .t { left:7%; right:7%; top:46%; border-left:10px solid #ffcb3d; padding-left:40px; color:#fff; font-family:'Noto Sans KR'; }
#s7 .a { font-size:34px; font-weight:500; letter-spacing:.2em; color:#ffcb3d; }
#s7 .li { margin-top:34px; } #s7 .li i { display:block; font-style:normal; font-size:40px; font-weight:900; color:#ffcb3d; }
#s7 .li b { display:block; font-size:62px; font-weight:900; line-height:1.25; letter-spacing:-.02em; }

/* 8 계정 사용법 · 사진 없이 노란 시간표(도현) */
#s8 { background:#ffcb3d; }
#s8 .t { left:7%; right:7%; top:11%; font-family:'Do Hyeon'; color:#151515; }
#s8 .a { font-size:88px; line-height:1.15; padding-bottom:34px; border-bottom:8px solid #151515; }
#s8 .r { display:grid; grid-template-columns:300px 1fr; gap:24px; align-items:center; padding:34px 0; border-bottom:3px solid rgba(21,21,21,.35); }
#s8 .r i { font-style:normal; font-size:42px; background:#151515; color:#ffcb3d; text-align:center; padding:12px 6px 10px; border-radius:10px; }
#s8 .r b { font-weight:400; font-size:54px; line-height:1.2; } #s8 .r small { display:block; font-size:35px; color:#5a4710; margin-top:4px; }
#s8 .hd, #s8 .ser { color:#5a4710; text-shadow:none; }

/* 9 마지막 장 · 명함: 위 54%는 얼굴 사진, 아래는 미색 명함 면(송명 + 해바라기) */
#s9 { background:#f6f1e7; }
#s9 img.bg { height:54%; object-position:50% 0%; filter:saturate(.7); }
#s9 .shade { display:none; }
#s9 .q { position:absolute; left:7%; right:7%; top:57.5%; font-family:'Sunflower'; }
#s9 .q .a { font-size:38px; font-weight:500; color:#6b655b; } #s9 .q .b { font-size:60px; font-weight:700; margin-top:4px; }
#s9 .card { position:absolute; left:7%; right:7%; top:73%; }
#s9 .rule { height:2px; background:#151515; margin-bottom:22px; }
#s9 .nm { font:400 70px/1 'Song Myung'; display:inline-block; } #s9 .ti { font:500 30px 'Sunflower'; color:#6b655b; display:inline-block; margin-left:22px; letter-spacing:.04em; }
#s9 .cta { font:700 36px 'Sunflower'; margin-top:22px; } #s9 .cta span { background:#ffcb3d; padding:2px 10px; }
#s9 .fo { font:500 28px 'Sunflower'; color:#6b655b; margin-top:10px; }
#s9 .hd, #s9 .ser { color:#6b655b; text-shadow:none; }
</style></head><body>
'''

S = [
 '<div class="mast">HISMOTION</div><div class="sub">히 즈 모 션</div><div class="t"><div class="a">남자가 직접 말하는 남자심리,</div><div class="b"><span>박지훈입니다</span></div><div class="c">그의 말, 남자 입장에서 번역해 드립니다.</div></div>',
 '<div class="bar top"></div><div class="bar bot"></div><div class="t"><div class="a">목숨을 바쳐도 아깝지 않을 여자가 있었습니다.</div><div class="b">수년을 만났고, 헤어졌습니다.</div></div>',
 '<div class="t"><div class="hd2">그 뒤로, 제가 하게 된 일</div><div class="w">번역<small>飜譯</small></div><div class="pos">박지훈이 하는 일</div><div class="d">여성분들이 보여 준 실제 카톡에서,<br>남자가 보낸 말 한마디의 뜻을<br><b>남자 입장에서</b> 옮겨 드리는 것.</div></div>',
 '<div class="t"><div class="a">제가 바라는 건 하나입니다.</div><div class="b">남자와 여자가<br>서로를 이해하는 것.</div><div class="c">그래서 이 일을 시작했습니다.</div></div>',
 '<div class="hd2">예를 들면, 이런 겁니다.</div><div class="t"><div class="row"><div class="lang">남자의 말</div><div class="q">"괜찮아."</div></div><div class="row"><div class="lang">여자가 듣는 뜻 → 남자의 진짜 뜻</div><div class="no">괜찮구나</div><div class="ans">괜찮은 게 아니라,<br><b>말하는 법을 모르는 겁니다.</b></div></div></div>',
 '<div class="t"><div class="a">번역을 쉴 때는</div><div class="b"><span>일렉트릭 바이크를 타거나,</span><span>헬스장에 있습니다.</span></div><div class="c">화면 밖에서는, 평범한 남자입니다.</div></div>',
 '<div class="t"><div class="a">여기서 지키는 두 가지</div><div class="li"><i>01</i><b>없던 이야기는<br>만들지 않습니다.</b></div><div class="li"><i>02</i><b>한 사람 편이 아니라,<br>두 사람 편입니다.</b></div></div>',
 '<div class="t"><div class="a">이 계정,<br>이렇게 보십시오.</div><div class="r"><i>매일</i><b>남자의 말, 하나씩 번역<small>넘겨 보는 글</small></b></div><div class="r"><i>목 · 일 21시</i><b>남자의 머릿속<small>릴스</small></b></div><div class="r"><i>프로필 링크</i><b>「남자들끼리 하는 말」<small>전자책 1·2권 무료</small></b></div><div class="r"><i>구독자만</i><b>HIDDEN<small>피드에 올리지 않는 이야기</small></b></div></div>',
 '<div class="q"><div class="a">그의 말이 헷갈릴 때,</div><div class="b">제가 번역해 드리겠습니다.</div></div><div class="card"><div class="rule"></div><div class="nm">박지훈</div><div class="ti">히즈모션 대표 · 남자 심리 번역</div><div class="cta">📕 <span>전자책 1·2권 무료</span> · 프로필 링크</div><div class="fo">팔로우해 두시면, 매일 하나씩 번역해 드립니다.</div></div>',
]

PIC = [1, 2, 4, 5, 6, 8, 7, 0, 9]  # pintro 번호 · 0 = 사진 없음

if __name__ == '__main__':
    out = CSS; n = len(S)
    for i, body in enumerate(S, 1):
        bg = f'<img class="bg" src="pintro/{PIC[i-1]:02d}.jpg"><div class="shade"></div>' if PIC[i-1] else ''
        ser = '넘겨 보십시오 →' if i == 1 else '처음 오신 분께'
        out += f'<section class="slide" id="s{i}">{bg}{body}<div class="num">{i}/{n}</div><div class="hd">@mszexc</div><div class="ser">{ser}</div></section>\n'
    open('cintro_b.html', 'w', encoding='utf-8').write(out + '</body></html>')
    print('ok')
