# #114 ~ #120 글 상자 + 배경 (12/30 · s112_113.py와 같은 방식)
# python3 gfx114_120.py → node style_samples/render.js $PWD/gfx114_120.html $PWD/gfx114_120_out → python3 gfx114_120.py --copy → python3 s114_120.py → node render66.js c114 … c120
# #114 · #115 끝장(영상): node render_ov.js c114 14 → python3 vid114.py 114 <영상> (115도 같은 방법)
import os, sys
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_114_120 as S

FULL = (0.0, 0.0625, 1.0, 1.0)   # 3:4 사진의 위를 조금 잘라 4:5로
TOP = (0.0, 0.0, 1.0, 0.9375)    # 아래를 조금 잘라 4:5로
# 장 → ('폴더/src_NN', 자르기 또는 None) · 상표 · 간판 글씨 · 다른 사람 얼굴이 나온 곳은 잘라냄
PLAN = {
 # 114: 12/30 지훈님이 보낸 엘리베이터 사진(표지) + 길에서 찍은 영상(끝장)
 '114': {1: ('p114n/src_01', FULL), 3: ('p51/src_03', FULL), 5: ('p43/src_01', FULL), 7: ('p82n/src_03', (0.08, 0.06, 1.0, 0.9225)), 9: ('p45/src_01', None), 11: ('p58n/src_05', FULL), 13: ('p40/src_01', TOP)},
 # 115: 12/31 지훈님이 보낸 고깃집 사진(표지 · 술 포스터 · TV 화면 · 식탁만 정리) + 같은 길거리 영상의 다른 구간(끝장)
 '115': {1: ('p115n/src_01', None), 3: ('p47/src_05', None), 5: ('p44/src_03', None), 7: ('p48/src_04', None), 9: ('p80n/src_01', FULL), 11: ('p87n/src_01', None), 13: ('p84n/src_05', TOP)},
 # 116: 1/1 지훈님이 보낸 엘리베이터 셀카(표지 · 끝장, 손대지 않음) + 떡국 사진(11장, 색만 따뜻하게) · 3장은 아파트 이름을 지운 사진(clean_signs.py)
 '116': {1: ('p116n/src_01', FULL), 3: ('p116n/src_03', TOP), 5: ('p41/src_14', (0.2, 0.44, 0.797, 1.0)), 7: ('p47/src_07', None), 9: ('p40/src_12', FULL), 11: ('p116n/src_02', FULL), 13: ('p73n/src_03', FULL), 14: ('p116n/src_01', FULL)},
 # 117: 1/2 지훈님이 보낸 오락실 사진(표지 · 3장 게임하는 손 · 끝장) · 유리에 비친 손님 · 가방 고리 QR · 회사 로고만 지움, 얼굴 · 몸은 그대로
 '117': {1: ('p117n/src_02', (0.05, 0.24, 0.85, 0.99)), 3: ('p117n/src_02', (0.37, 0.53, 0.87, 0.99875)), 5: ('p49/src_04', TOP), 7: ('p42/src_02', None), 9: ('p47/src_13', TOP), 11: ('p43/src_14', None), 13: ('p60n/src_04', None), 14: ('p117n/src_02', (0.05, 0.24, 0.85, 0.99))},
 '118': {1: ('p118n/src_01', (0.0, 0.1, 0.925, 0.967)), 3: ('p41/src_13', TOP), 5: ('p90n/src_02', TOP), 7: ('p79n/src_05', TOP), 9: ('p43/src_10', TOP), 11: ('p50/src_04', TOP), 13: ('p42/src_12', (0.4, 0.0, 1.0, 0.5625)), 14: ('p118n/src_01', (0.0, 0.1, 0.925, 0.967))},
 '119': {1: ('p43/src_03', (0.0, 0.03, 1.0, 0.9675)), 3: ('p48/src_05', FULL), 5: ('p119n/src_05', TOP), 7: ('p41/src_03', FULL), 9: ('p56n/src_02', (0.0, 0.15, 0.88, 0.975)), 11: ('p51/src_04', None), 13: ('p42/src_13', None), 14: ('p43/src_03', (0.0, 0.03, 1.0, 0.9675))},
 '120': {1: ('p47/src_03', (0.0, 0.03, 1.0, 0.9675)), 3: ('p70n/src_04', (0.235, 0.36, 0.811, 1.0)), 5: ('p87n/src_04', TOP), 7: ('p61n/src_02', (0.0, 0.08, 0.8, 0.83)), 9: ('p44/src_06', None), 11: ('p42/src_04', None), 13: ('p47/src_09', TOP), 14: ('p47/src_03', (0.0, 0.03, 1.0, 0.9675))},
}
SHIFT = {1: 6}
SHIFTN = {('115', 1): 11, ('116', 1): 10.5, ('117', 1): 10.5, ('117', 3): 3, ('118', 1): 10, ('119', 1): 9.5, ('120', 1): 9.5, ('118', 9): 10, ('117', 8): 6, ('118', 6): 6}  # 얼굴 · 버스 · 말풍선 4개를 안 가리게 아래로
NUDGE = {}
DROP = {}
NOS = tuple(PLAN)
SHIFT14 = {k: 22 for k in NOS}; SHIFT14['115'] = 27; SHIFT14['116'] = 26; SHIFT14['117'] = 28  # 턱 · 휴대폰을 안 가리게
ACCENT = {'114': 'coral', '115': 'yellow', '116': 'coral', '117': 'yellow', '118': 'yellow', '119': 'green', '120': 'coral'}
POINT = {k: 13 for k in NOS}
VIDEO = {('114', 14), ('115', 14)}
VIVID = {(k, i) for k in NOS for i in (1, 14)}
FOOD = {('116', 11)}  # 음식 사진은 색을 죽이지 않음
EXTRA = {k: '#s14 .bx.S{font-size:40px}' for k in NOS}  # 보낼 사람 줄이 쪽수 표시에 안 닿게
for k in ('114', '116'): EXTRA[k] += '#s1 .bx.W{font-size:56px;max-width:94%}'  # 긴 제목도 한 줄로

def prep(no, i, src, crop=None):
    im = ImageOps.exif_transpose(Image.open(f'{src}.jpg')).convert('RGB')
    w, h = im.size
    if crop: im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    im = ImageOps.fit(im, (1080, 1350), Image.LANCZOS)
    out = f'p{no}/{i:02d}.jpg'
    im.save(out, quality=90)
    return out

if __name__ == '__main__':
    only = [a.lstrip('c') for a in sys.argv[1:]] or list(NOS)
    for no in only:
        t, c, cap, pin = S.DATA[no]
        assert len(c) == 14 and cap.count('#') == 5, no
        os.makedirs(f'p{no}', exist_ok=True)
        sl = []
        for i, boxes in enumerate(c, 1):
            sh = SHIFTN[(no, i)] if (no, i) in SHIFTN else SHIFT14.get(no, 0) if i == 14 else SHIFT.get(i, 0)
            boxes = [(k, x, top + sh if top < 80 and k != 'S' else top, l) for k, x, top, l in boxes]
            if (no, i) in DROP: boxes = [(k, x, top + DROP[(no, i)] if k in 'wgWG' and top < 75 else top, l) for k, x, top, l in boxes]
            if (no, i) in NUDGE: boxes = [(k, x, top + NUDGE[(no, i)].get(k, 0), l) for k, x, top, l in boxes]
            if (no, i) in VIDEO:
                bg = {'video': True}
            elif i in PLAN[no]:
                bg = {'src': prep(no, i, *PLAN[no][i]), 'style': 'inset:0;width:100%;height:100%;object-fit:cover' + (';filter:saturate(1.05) brightness(.98)' if (no, i) in FOOD else ';filter:saturate(.85) brightness(.9)' if (no, i) in VIVID else '')}
            else:
                g = f'p{no}g/{i:02d}.png'
                bg = {'src': g, 'noshade': not bright(g), 'style': 'inset:0;width:100%;height:100%;object-fit:cover;filter:none'}
            sl.append((bg, '', boxes))
        h = build(sl, no=no, accent=ACCENT.get(no), point=POINT.get(no), formal=True).replace('⏎', '<br>')
        if no in EXTRA: h = h.replace('</style>', EXTRA[no] + '</style>', 1)
        open(f'c{no}.html', 'w', encoding='utf-8').write(h)
    print('ok', only)
