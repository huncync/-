# #96 ~ #100 글 상자 (s91_95.py를 복사 · 12/12 · 5편 · 지훈님 말투) + 배경 — 지훈님 사진 8장(보관함 · 표지와 마지막 장은 한 달 넘게 안 쓴 얼굴 사진) + 그래픽 6장
# python3 gfx96_100.py → node style_samples/render.js $PWD/gfx96_100.html $PWD/gfx96_100_out → python3 gfx96_100.py --copy → python3 s96_100.py → node render66.js c96 c97 c98 c99 c100
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_96_100 as S

# 장 → ('폴더/src_NN', 자르기 또는 None)
PLAN = {  # 12/12 · 사진 은행에서 골라요(#76 ~ #95에 쓴 사진은 빼기) · 표지 · 마지막 장 = 한 달 넘게 안 쓴 얼굴 사진(#64 · #61 · #59 · #60 · #62 표지) · 다른 사람 · 큰 간판이 나온 사진은 뺌
 '96': {1: ('p96n/src_02', (0.0, 0.02, 1.0, 0.923)), 3: ('p40/src_02', None), 5: ('p41/src_07', None), 7: ('p55s/src_02', None), 9: ('p65n/src_04', None), 11: ('p47/src_04', None), 13: ('p52s/src_05', None), 14: ('p96n/src_02', (0.0, 0.02, 1.0, 0.923))},
 '97': {1: ('p61n/src_01', (0.12, 0.22, 0.92, 0.82)), 3: ('p39/src_06', None), 5: ('p55s/src_07', None), 7: ('p43/src_06', None), 9: ('p52s/src_06', None), 11: ('p39/src_03', None), 13: ('p74n/src_03', None), 14: ('p61n/src_01', (0.12, 0.22, 0.92, 0.82))},
 '98': {1: ('p98n/src_02', (0.0, 0.0625, 1.0, 1.0)), 3: ('p39/src_11', None), 5: ('p51/src_05', None), 7: ('p59n/src_05', None), 9: ('p47/src_11', None), 11: ('p59s/src_04', None), 13: ('p64n/src_06', None), 14: ('p98n/src_02', (0.0, 0.0625, 1.0, 1.0))},
 '99': {1: ('p60n/src_01', (0.05, 0.25, 0.95, 1.0)), 3: ('p51/src_07', None), 5: ('p44/src_04', None), 7: ('p44/src_07', None), 9: ('p44/src_09', None), 11: ('p58n/src_06', None), 13: ('p49/src_05', None), 14: ('p60n/src_01', (0.05, 0.25, 0.95, 1.0))},
 '100': {1: ('p100n/src_01', (0.0, 0.03, 1.0, 0.9675)), 3: ('p43/src_07', None), 5: ('p45/src_05', None), 7: ('p47/src_10', None), 9: ('p64n/src_02', None), 11: ('p100n/src_02', (0.0, 0.03, 1.0, 0.9675)), 13: ('p43/src_04', None), 14: ('p100n/src_01', (0.0, 0.03, 1.0, 0.9675))},
}
SHIFT = {1: 6}
SHIFTN = {('96', 14): 27, ('98', 1): 8, ('98', 14): 31}
NOS = ('96', '97', '98', '99', '100')
SHIFT14 = {k: 22 for k in NOS}
ACCENT = {'96': 'yellow', '97': 'coral', '98': 'green', '99': 'lavender', '100': 'mint'}
POINT = {k: 13 for k in NOS}
VIDEO = set()
VIVID = set()

def prep(no, i, src, crop=None):
    im = ImageOps.exif_transpose(Image.open(f'{src}.jpg')).convert('RGB')
    w, h = im.size
    if crop: im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    im = ImageOps.fit(im, (1080, 1350), Image.LANCZOS)
    out = f'p{no}/{i:02d}.jpg'
    im.save(out, quality=90)
    return out

if __name__ == '__main__':
    for no, (t, c, cap, pin) in S.DATA.items():
        assert len(c) == 14 and cap.count('#') == 5, no
        os.makedirs(f'p{no}', exist_ok=True)
        sl = []
        for i, boxes in enumerate(c, 1):
            sh = SHIFTN[(no, i)] if (no, i) in SHIFTN else SHIFT14.get(no, 0) if i == 14 else SHIFT.get(i, 0)
            boxes = [(k, x, top + sh if top < 80 and k != 'S' else top, l) for k, x, top, l in boxes]
            if (no, i) in VIDEO:
                bg = {'video': True}
            elif i in PLAN[no]:
                bg = {'src': prep(no, i, *PLAN[no][i]), 'style': 'inset:0;width:100%;height:100%;object-fit:cover' + (';filter:saturate(.85) brightness(.9)' if (no, i) in VIVID else '')}
            else:
                g = f'p{no}g/{i:02d}.png'
                bg = {'src': g, 'noshade': not bright(g), 'style': 'inset:0;width:100%;height:100%;object-fit:cover;filter:none'}
            sl.append((bg, '', boxes))
        open(f'c{no}.html', 'w', encoding='utf-8').write(build(sl, no=no, accent=ACCENT.get(no), point=POINT.get(no), formal=True))
    print('ok')
