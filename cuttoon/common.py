# 2편·3편 공용: 1편 CSS/헬퍼 재사용 + 크롭 프렙
import os, sys
from PIL import Image, ImageOps
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep1'))
from compose import FONT, CSS, box, dots  # noqa: E402

EXTRA = '''<style>
.room{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#ffe3ea,#f6b9c8)}
.head{position:absolute;left:50%;transform:translateX(-50%);top:150px;width:900px;height:900px;border-radius:50%;border:6px dashed rgba(29,29,29,.35)}
.mini{position:absolute;text-align:center;width:250px}
.mini .face{width:200px;height:200px;border-radius:50%;border:6px solid #1d1d1d;background-size:cover;background-position:center;margin:0 auto;box-shadow:8px 8px 0 #1d1d1d}
.mini .tag{display:inline-block;margin-top:14px;background:#2f3e63;color:#fff;font:900 34px 'Noto Sans KR';padding:4px 20px;border-radius:24px}
.wb{position:absolute;left:70px;right:70px;top:190px;bottom:150px;background:#fbfbf7;border:14px solid #c9ccd2;border-radius:18px;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:56px 64px;box-sizing:border-box}
.wb h3{margin:0 0 34px;font:900 52px 'Noto Sans KR';color:#2f3e63}
.wb .row{position:relative;font:700 54px/1.25 'Noto Sans KR';color:#1d1d1d;margin:0 0 30px}
.wb .row small{font:500 38px 'Noto Sans KR';color:#555;margin-left:22px}
.wb .row .x{position:relative;display:inline-block}.wb .row .x:after{content:'';position:absolute;left:-12px;right:-12px;top:50%;height:8px;background:#e5484d;transform:rotate(-2deg);border-radius:4px}
.wb .left{margin-top:46px;padding:24px 30px;border:6px solid #e5484d;border-radius:20px;font:900 54px/1.35 'Noto Sans KR';color:#e5484d;display:inline-block}
.wb .left small{display:block;font:700 34px 'Noto Sans KR';color:#1d1d1d}
.dark{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 58%,#3a4466 0%,#151a2b 60%,#0b0d16 100%)}
.phone{position:absolute;left:50%;top:330px;transform:translateX(-50%) rotate(-3deg);width:560px;height:700px;border-radius:56px;background:#0d0d0f;padding:22px;box-sizing:border-box;box-shadow:0 0 120px 30px rgba(170,200,255,.28)}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:38px}
.blanket{position:absolute;left:-60px;right:-60px;bottom:-80px;height:420px;background:#2f3e63;border-radius:50% 50% 0 0;box-shadow:inset 0 30px 60px rgba(0,0,0,.35)}
.hand{position:absolute;width:120px;height:170px;background:#f2c9a8;border-radius:60px;top:900px}
</style>'''
PG = "<div class='pg'>{n}/{t}</div>"
ID = "<div class='id'>남자들끼리 하는 말 · 컷툰</div>"
AI = "<div class='ai'>AI 생성 이미지</div>"

def prep(D, src, name, box_=None, top=None):
    """box_=(x0,y0,x1,y1) 비율 크롭 → 1080x1350. top: 4:5 맞출 때 세로 위치(0~1)."""
    im = Image.open(os.path.join(D, src)).convert('RGB')
    if box_:
        w, h = im.size; x0, y0, x1, y1 = box_
        im = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    im = ImageOps.fit(im, (1080, 1350), Image.LANCZOS, centering=(0.5, top if top is not None else 0.5))
    os.makedirs(os.path.join(D, 'bg'), exist_ok=True)
    p = f'bg/{name}.jpg'; im.save(os.path.join(D, p), quality=92); return p

def sec(n, t, body, bg=None, ai=True, ident=True):
    img = f"<img class='bg' src='{bg}'>" if bg else ''
    return f"<section>{img}{body}{PG.format(n=n, t=t)}{ID if ident else ''}{AI if ai else ''}</section>"

def write(D, name, cuts):
    open(os.path.join(D, name), 'w', encoding='utf-8').write(
        '<html><head><meta charset=utf-8>' + FONT + CSS + EXTRA + '</head><body>' + ''.join(cuts) + '</body></html>')
    print('ok', name)
