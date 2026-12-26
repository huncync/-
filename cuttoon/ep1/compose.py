# 1편 「"ㅇㅇ"의 진실」 완성본 — AI 그림(raw/cN.png) 위에 말풍선·자막을 직접 얹음(한글 깨짐 방지)
# python3 compose.py → node ../../carousel/photo_story/style_samples/render.js $PWD/ep1.html $PWD/out
import os
from PIL import Image, ImageOps
D = os.path.dirname(os.path.abspath(__file__))
FONT = "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=block'>"
CSS = '''<style>
body{margin:0;background:#ccc}
section{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:10px;font-family:'Noto Sans KR'}
section>img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pg{position:absolute;right:28px;top:24px;background:rgba(0,0,0,.45);color:#fff;font:500 24px 'Noto Sans KR';padding:4px 14px;border-radius:20px}
.ai{position:absolute;right:28px;bottom:22px;color:rgba(255,255,255,.92);font:500 22px 'Noto Sans KR';text-shadow:0 1px 3px rgba(0,0,0,.6)}
.id{position:absolute;left:28px;bottom:22px;color:rgba(255,255,255,.92);font:500 22px 'Noto Sans KR';text-shadow:0 1px 3px rgba(0,0,0,.6)}
.nar{position:absolute;background:#fff;border:5px solid #1d1d1d;padding:12px 30px;font:700 44px 'Noto Sans KR';color:#1d1d1d;box-shadow:8px 8px 0 #1d1d1d}
.sp{position:absolute;background:#fff;border:4px solid #1d1d1d;border-radius:44px;padding:22px 34px;font:700 44px/1.4 'Noto Sans KR';color:#1d1d1d;word-break:keep-all;text-align:center}
.sp:after{content:'';position:absolute;width:34px;height:34px;background:#fff;border-right:4px solid #1d1d1d;border-bottom:4px solid #1d1d1d;bottom:-21px;left:var(--tx,50%);transform:rotate(var(--tr,45deg))}
.sp.up:after{bottom:auto;top:-21px;transform:rotate(225deg)}
.th{position:absolute;background:rgba(255,255,255,.96);border:4px dashed #1d1d1d;border-radius:60px;padding:24px 36px;font:500 42px/1.45 'Noto Sans KR';color:#1d1d1d;word-break:keep-all;text-align:center}
.dot{position:absolute;border-radius:50%;background:#fff;border:4px solid #1d1d1d}
.fx{position:absolute;font:900 88px/1 'Noto Sans KR';color:#1d1d1d;-webkit-text-stroke:10px #fff;paint-order:stroke;letter-spacing:-2px}
.title{position:absolute;left:44px;top:40px;font:900 104px/1.05 'Noto Sans KR';color:#1d1d1d;-webkit-text-stroke:12px #fff;paint-order:stroke;letter-spacing:-3px}
.kb{position:absolute;padding:20px 30px;border-radius:30px;font:500 40px/1.38 'Noto Sans KR';color:#191919;box-shadow:0 6px 18px rgba(0,0,0,.18);word-break:keep-all}
.kb.me{background:#fee500;border-top-right-radius:6px}
.kb.him{background:#fff;border-top-left-radius:6px}
.kav{position:absolute;width:84px;height:84px;border-radius:30px;background:#2f3e63;color:#fff;display:grid;place-items:center;font:700 36px 'Noto Sans KR';box-shadow:0 6px 18px rgba(0,0,0,.18)}
.kt{position:absolute;font:500 24px 'Noto Sans KR';color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.sum{position:absolute;left:40px;right:40px;bottom:70px;background:rgba(255,255,255,.97);border:5px solid #1d1d1d;box-shadow:10px 10px 0 #1d1d1d;padding:34px 40px}
.sum b{display:block;font:900 46px/1.4 'Noto Sans KR';color:#1d1d1d;word-break:keep-all}
.sum b em{font-style:normal;background:linear-gradient(transparent 58%,#ffd84d 58%)}
.sum p{margin:16px 0 0;font:500 34px/1.5 'Noto Sans KR';color:#333;word-break:keep-all}
.sum .go{margin-top:22px;font:700 34px 'Noto Sans KR';color:#2f3e63}
</style>'''
CROP = {1: .03, 5: .03, 6: .055, 2: .03}  # nano_banana가 그린 테두리 잘라 냄

def prep(n):
    im = Image.open(os.path.join(D, f'raw/c{n}.png')).convert('RGB')
    c = CROP.get(n, 0)
    if c:
        w, h = im.size; im = im.crop((int(w * c), int(h * c * 0.8), int(w * (1 - c)), int(h * (1 - c * 0.8))))
    im = ImageOps.fit(im, (1080, 1350), Image.LANCZOS)
    os.makedirs(os.path.join(D, 'bg'), exist_ok=True)
    p = f'bg/c{n}.jpg'; im.save(os.path.join(D, p), quality=92); return p

def box(cls, x, y, html, w=None, extra=''):
    ws = f'width:{w}px;' if w else ''
    return f"<div class='{cls}' style='left:{x}px;top:{y}px;{ws}{extra}'>{html}</div>"
def dots(pts):  # 생각 풍선 꼬리
    return ''.join(f"<div class='dot' style='left:{x}px;top:{y}px;width:{r}px;height:{r}px'></div>" for x, y, r in pts)

def cut(n, body, total=6):
    return (f"<section><img class='bg' src='{prep(n)}'>{body}<div class='pg'>{n}/{total}</div>"
            f"<div class='id'>남자들끼리 하는 말 · 컷툰</div><div class='ai'>AI 생성 이미지</div></section>")

CUTS = [
 cut(1, "<div class='title'>“ㅇㅇ”의<br>진실</div>"
        + box('kb me', 400, 70, '오늘 7시 괜찮아?<br>그 파스타집 예약할까?<br>창가 자리 있으면 좋겠다!', extra='right:40px;left:auto')
        + "<div class='kt' style='right:44px;top:290px'>오후 5:12</div>"
        + "<div class='kav' style='left:44px;top:310px'>준</div>"
        + box('kb him', 146, 318, 'ㅇㅇ')
        + "<div class='kt' style='left:300px;top:356px'>오후 5:31</div>"),
 cut(2, box('th', 60, 70, '장문 보냈는데…<br><b>두 글자?</b>', w=470)
        + box('th', 560, 200, '요즘 나한테<br>관심 식었나.', w=420)
        + dots([(610, 392, 28), (585, 428, 18)])),
 cut(3, box('nar', 40, 70, '같은 시각.')
        + box('th', 530, 70, '신호 3초 남았다.<br><b>3초 안에 답한다.</b>', w=440)
        + dots([(600, 300, 30), (560, 340, 20)])),
 cut(4, box('th', 50, 50, '됐다.<br><b>“ㅇㅇ”</b> =<br>7시 OK · 예약은 내가 ·<br>창가 자리 확인함.', w=560)
        + dots([(330, 400, 30), (300, 445, 20)])
        + "<div class='fx' style='right:60px;top:110px;font-size:70px'>부웅—</div>"),
 cut(5, box('nar', 40, 60, '저녁 6시 50분')
        + box('sp', 40, 470, '예약 내가 했어.<br>창가.', w=380, extra='--tx:150px')
        + box('sp', 520, 150, '…“ㅇㅇ”에<br>이게 다 들어 있었어?', w=440, extra='--tx:250px')),
 cut(6, "<div class='sum'><b>남자의 <em>“ㅇㅇ”</em>은<br>‘알겠어, 지금은 길게 못 써’일 때가 많습니다.</b>"
        "<p>단, 몇 주째 “ㅇㅇ”만 온다면 그건 다른 얘기입니다.</p><div class='go'>남자 말의 뜻 더 보기 → @mszexc</div></div>"),
]
if __name__ == '__main__':
    open(os.path.join(D, 'ep1.html'), 'w', encoding='utf-8').write('<html><head><meta charset=utf-8>' + FONT + CSS + '</head><body>' + ''.join(CUTS) + '</body></html>')
    print('ok')
