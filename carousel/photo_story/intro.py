# 소개 캐러셀 v3 (12/24 · 8장에 일상 추가: 일렉트릭 바이크 · 헬스 · 9장)
# v2 (12/21 · 팀 검토 반영 · 8장 · 장마다 글씨체 · 글자 상자를 다르게)
# v1(10장)에서 바꾼 것: 3+5장 합침 · MBTI 뺌 · 4장 "일로 여성분들을 만났습니다" → 카톡 번역 · 번역 예시 장 추가(#64 "괜찮아") · 행동 유도는 전자책 하나
# python3 intro.py → node render66.js cintro → ../cintro_slide_NN.png
import os, sys, html
from PIL import Image, ImageOps
sys.path.insert(0, '/home/user/-/carousel/plan90')
from hashtags import tags
e = html.escape

T = '남자가 직접 말하는 남자심리, 박지훈입니다'
CROP = {8: (0.13, 0.19, 0.93, 0.94)}  # 일렉트릭 바이크 거울 셀카 · 왼쪽 간판 빼고
PHOTO = ['p101n', 'p96n', 'p72n', 'p82n', 'p91n', 'p61n', 'p73n', 'p63n', 'p101n']  # 1장 = 9장 같은 사진 (표지 · 마지막 장 얼굴)

FONTS = ('Black+Han+Sans', 'Nanum+Myeongjo:wght@400;700;800', 'Gowun+Batang:wght@400;700', 'IBM+Plex+Sans+KR:wght@400;600',
         'Do+Hyeon', 'Nanum+Pen+Script', 'Hahmlet:wght@500;800', 'Gothic+A1:wght@400;700;900', 'Jua')
CSS = '''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?''' + '&'.join('family=' + f for f in FONTS) + '''&display=block">
<style>
* { box-sizing:border-box; margin:0; padding:0; }
body { word-break:keep-all; background:#333; }
.slide { width:1080px; height:1350px; position:relative; overflow:hidden; margin-bottom:20px; background:#111; color:#151515; }
.slide img.bg { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; filter:saturate(.55) brightness(.85); }
.shade { position:absolute; left:0; right:0; bottom:0; height:62%; background:linear-gradient(transparent, rgba(0,0,0,.6)); }
.num { position:absolute; right:40px; top:40px; font:500 28px 'Gothic A1',sans-serif; color:#fff; background:rgba(0,0,0,.45); border-radius:999px; padding:6px 18px; }
.hd, .ser { position:absolute; bottom:36px; font:400 28px 'Gothic A1',sans-serif; color:rgba(255,255,255,.8); text-shadow:0 1px 6px rgba(0,0,0,.6); }
.hd { left:40px; } .ser { right:40px; }
.t { position:absolute; }

/* 1 표지 · Black Han Sans · 두꺼운 테두리 포스터 + 어긋난 그림자 */
#s1 .t { left:6%; top:60%; width:86%; background:#ffcb3d; border:6px solid #151515; box-shadow:16px 16px 0 #151515; padding:30px 38px 34px; font-family:'Black Han Sans'; }
#s1 .a { font-size:58px; line-height:1.15; } #s1 .b { font-size:104px; line-height:1.05; margin-top:10px; }
#s1 .brand { position:absolute; left:6%; top:53.2%; background:#151515; color:#ffcb3d; font:900 34px 'Gothic A1'; letter-spacing:.12em; padding:10px 22px; }
#s1 .c { position:absolute; left:6%; top:88.5%; font:700 34px 'Gothic A1'; color:#fff; }

/* 2 이별 · 나눔명조 · 상자 없이 사진 위 글 + 가는 세로줄 */
#s2 .t { left:9%; top:57%; width:80%; border-left:3px solid rgba(255,255,255,.85); padding:6px 0 6px 40px; color:#fff; font-family:'Nanum Myeongjo'; text-shadow:0 2px 14px rgba(0,0,0,.7); }
#s2 .a { font-size:54px; font-weight:800; line-height:1.4; } #s2 .b { font-size:44px; margin-top:34px; line-height:1.5; }
#s2 .b em { font-style:normal; font-weight:800; border-bottom:3px solid #fff; }

/* 3 공부 · 고운바탕 · 살짝 기운 종이 쪽지 */
#s3 .t { left:7%; top:58%; width:84%; background:#f6f0e4; border-radius:6px; padding:40px 44px; transform:rotate(-1.6deg); box-shadow:0 18px 40px rgba(0,0,0,.45); font-family:'Gowun Batang'; }
#s3 .t:before { content:''; position:absolute; left:50%; top:-18px; width:150px; height:38px; margin-left:-75px; background:rgba(255,236,170,.85); transform:rotate(2deg); }
#s3 .a { font-size:46px; line-height:1.45; } #s3 .b { font-size:46px; font-weight:700; line-height:1.45; margin-top:18px; color:#7a4b12; }

/* 4 카톡 번역 · IBM Plex Sans KR · 말풍선 두 개 */
#s4 .t { left:6%; right:6%; top:55%; font-family:'IBM Plex Sans KR'; }
#s4 .l, #s4 .r { position:relative; font-size:44px; line-height:1.4; padding:24px 34px; border-radius:34px; max-width:84%; }
#s4 .l { background:#fff; border-top-left-radius:8px; }
#s4 .r { background:#fee500; margin:26px 0 0 auto; border-top-right-radius:8px; font-weight:600; }
#s4 .who { font-size:28px; color:#fff; margin:0 0 10px 10px; text-shadow:0 1px 6px rgba(0,0,0,.6); }

/* 5 핵심 장 · 도현 · 가로 꽉 찬 검은 띠 + 노란 글씨 */
#s5 .t { left:0; right:0; top:57%; background:#151515; padding:44px 7%; border-top:8px solid #ffcb3d; border-bottom:8px solid #ffcb3d; font-family:'Do Hyeon'; }
#s5 .a { font-size:52px; color:#fff; } #s5 .b { font-size:76px; color:#ffcb3d; line-height:1.2; margin-top:14px; }
#s5 .c { font-size:34px; color:#bbb; margin-top:18px; text-align:right; }

/* 6 번역 예시 · 나눔펜 · 노란 포스트잇 + 테이프 */
#s6 .t { left:8%; top:45%; width:82%; background:#ffe873; padding:44px 50px 48px; transform:rotate(1.4deg); box-shadow:0 20px 34px rgba(0,0,0,.45); font-family:'Nanum Pen Script'; }
#s6 .t:before, #s6 .t:after { content:''; position:absolute; top:-20px; width:120px; height:40px; background:rgba(255,255,255,.6); }
#s6 .t:before { left:-20px; transform:rotate(-30deg); } #s6 .t:after { right:-20px; transform:rotate(30deg); }
#s6 .q { font-size:110px; line-height:1; } #s6 .row { font-size:70px; line-height:1.25; margin-top:24px; }
#s6 .row b { display:inline-block; font-weight:400; background:#151515; color:#ffe873; padding:0 14px; margin-right:12px; }
#s6 .no { text-decoration:line-through; color:#6b5f2a; }
#s6 .hd2 { position:absolute; left:9%; top:38%; font:400 64px 'Nanum Pen Script'; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.7); }

/* 7 지키는 것 · 함렛 · 두 줄 테두리 증서 + 번호 */
#s7 .t { left:7%; top:53%; width:86%; background:#fbfaf6; border:3px solid #151515; outline:3px solid #fbfaf6; outline-offset:8px; padding:40px 46px; font-family:'Hahmlet'; }
#s7 .a { font-size:40px; font-weight:500; letter-spacing:.06em; color:#555; border-bottom:2px solid #151515; padding-bottom:18px; }
#s7 .li { font-size:46px; font-weight:800; line-height:1.4; margin-top:24px; display:flex; gap:22px; }
#s7 .li i { font-style:normal; color:#b8860b; }

/* 8 일상 · 주아 · 줄마다 따로 붙인 흰 라벨 스티커 */
#s8 .t { left:7%; top:61%; font-family:'Jua'; }
#s8 .a { font-size:42px; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.8); margin-bottom:18px; }
#s8 .b span { display:table; background:#fff; color:#151515; font-size:60px; line-height:1.15; padding:16px 30px 14px; border-radius:14px; box-shadow:0 10px 24px rgba(0,0,0,.35); margin-bottom:16px; }
#s8 .b span:nth-child(2) { margin-left:52px; background:#ffcb3d; }
#s8 .c { font-size:38px; color:#fff; margin-top:26px; text-shadow:0 2px 10px rgba(0,0,0,.8); }

/* 9 마지막 장 · Gothic A1 · 흐린 유리 상자 + 알약 버튼 */
#s9 .t { left:6%; right:6%; top:58%; padding:40px 44px; border-radius:30px; background:rgba(20,20,20,.42); backdrop-filter:blur(18px); -webkit-backdrop-filter:blur(18px); border:1.5px solid rgba(255,255,255,.35); color:#fff; font-family:'Gothic A1'; }
#s9 .a { font-size:46px; font-weight:400; line-height:1.4; } #s9 .b { font-size:60px; font-weight:900; margin-top:8px; letter-spacing:-.02em; }
#s9 .btn { display:inline-block; margin-top:30px; background:#ffcb3d; color:#151515; font-size:36px; font-weight:700; padding:16px 34px; border-radius:999px; }
#s9 .sig { position:absolute; right:6%; top:89%; font:700 32px 'Gothic A1'; color:#fff; letter-spacing:.04em; }
</style></head><body>
'''

S = [
 '<div class="brand">HISMOTION · 히즈모션</div><div class="t"><div class="a">남자가 직접 말하는 남자심리,</div><div class="b">박지훈입니다</div></div><div class="c">처음 오신 분께, 제 소개부터 하겠습니다.</div>',
 '<div class="t"><div class="a">목숨을 바쳐도 아깝지 않을<br>여자가 있었습니다.</div><div class="b">수년을 만났고,<br><em>헤어졌습니다.</em></div></div>',
 '<div class="t"><div class="a">그 뒤로, 여자를 제대로<br>이해하고 싶었습니다.</div><div class="b">그래서 남자와 여자의 심리를<br>깊게 공부했습니다.</div></div>',
 '<div class="t"><div class="who">여성분들이 보여 준 실제 카톡</div><div class="l">남자가 보낸 말 한마디,<br>이게 무슨 뜻일까요?</div><div class="r">그 한마디의 뜻을<br>남자 입장에서 번역해 왔습니다.</div></div>',
 '<div class="t"><div class="a">제가 바라는 건 하나입니다.</div><div class="b">남자와 여자가<br>서로를 이해하는 것.</div><div class="c">그래서 이 일을 시작했습니다.</div></div>',
 '<div class="hd2">예를 들면, 이런 겁니다.</div><div class="t"><div class="q">"괜찮아."</div><div class="row"><b>여자</b><span class="no">괜찮구나</span></div><div class="row"><b>남자</b>괜찮은 게 아니라,<br>말하는 법을 모르는 겁니다.</div></div>',
 '<div class="t"><div class="a">여기서 지키는 것</div><div class="li"><i>01</i><span>지어낸 사연과 숫자는<br>쓰지 않습니다.</span></div><div class="li"><i>02</i><span>남자 편만, 여자 편만<br>들지 않습니다.</span></div></div>',
 '<div class="t"><div class="a">글을 안 쓸 때는</div><div class="b"><span>일렉트릭 바이크를 타거나,</span><span>헬스장에 있습니다.</span></div><div class="c">화면 밖에서는, 평범한 남자입니다.</div></div>',
 '<div class="t"><div class="a">남자들은 이 얘기 여자한테 안 해 줍니다.</div><div class="b">그래서 제가 대신 합니다.</div><div class="btn">📕 전자책 1·2권 무료 · 프로필 링크</div></div><div class="sig">박지훈 · 히즈모션 대표</div>',
]

CAP = f'''남자가 직접 말하는 남자심리, 박지훈입니다.
처음 오신 분께, 제 소개부터 하겠습니다.

목숨을 바쳐도 아깝지 않을 여자가 있었습니다. 수년을 만났고, 헤어졌습니다.
그 뒤로 여자를 제대로 이해하고 싶었고, 남자와 여자의 심리를 깊게 공부했습니다.

여성분들이 보여 준 실제 카톡에서, 남자가 보낸 말 한마디의 뜻을 남자 입장에서 번역해 왔습니다.
예를 들어 남자의 "괜찮아."는, 괜찮은 게 아니라 말하는 법을 모르는 겁니다.

제가 바라는 건 하나입니다. 남자와 여자가 서로를 이해하는 것.
그래서 이 일을 시작했습니다.

여기서는 지어낸 사연과 숫자는 쓰지 않고, 남자 편만 여자 편만 들지 않습니다.

글을 안 쓸 때는 일렉트릭 바이크를 타거나, 헬스장에 있습니다.

📕 전자책 「남자들끼리 하는 말」 1·2권은 프로필 링크에서 무료로 받아 보십시오.

남자들은 이 얘기 여자한테 안 해 줍니다. 그래서 제가 대신 합니다.

{tags(['#여자심리', '#남자속마음'])}'''
PIN = '처음 오셨다면, 가장 궁금한 건 몇 번입니까? 1 연락 · 2 이별과 재회 · 3 그의 속마음. 번호만 남겨 주십시오 👇'

if __name__ == '__main__':
    assert CAP.count('#') == 5 and len(S) == len(PHOTO)
    os.makedirs('pintro', exist_ok=True)
    out = CSS; n = len(S)
    for i, (src, body) in enumerate(zip(PHOTO, S), 1):
        ph = ImageOps.exif_transpose(Image.open(f'{src}/src_01.jpg')).convert('RGB')
        if i in CROP: ph = ph.crop(tuple(round(v * s) for v, s in zip(CROP[i], ph.size * 2)))
        im = ImageOps.fit(ph, (1080, 1350), Image.LANCZOS, centering=(0.5, 0.35))
        im.save(f'pintro/{i:02d}.jpg', quality=90)  # 다시 저장하면서 EXIF는 빠져요
        ser = '넘겨 보십시오 →' if i == 1 else '처음 오신 분께'
        out += (f'<section class="slide" id="s{i}"><img class="bg" src="pintro/{i:02d}.jpg"><div class="shade"></div>{body}'
                f'<div class="num">{i}/{n}</div><div class="hd">@mszexc</div><div class="ser">{ser}</div></section>\n')
    open('cintro.html', 'w', encoding='utf-8').write(out + '</body></html>')
    open('cintro_caption.txt', 'w', encoding='utf-8').write(T + '\n\n' + CAP + '\n\n[고정 댓글]\n' + PIN + '\n')
    print('ok')
