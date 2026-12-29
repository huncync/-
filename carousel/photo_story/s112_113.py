# #112 · #113 글 상자 + 배경 (12/23 · s106_111.py와 같은 방식)
# python3 gfx112_113.py → node style_samples/render.js $PWD/gfx112_113.html $PWD/gfx112_113_out → python3 gfx112_113.py --copy → python3 s112_113.py → node render66.js c112 c113
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_112_113 as S

# 장 → ('폴더/src_NN', 자르기 또는 None) · 크리스마스 트리 · 상표 · 다른 사람 · 간판이 나온 사진은 뺌
PLAN = {
 '112': {1: ('p112n/src_01', (0.0, 0.0, 1.0, 1875/2000)), 3: ('p112n/src_02', (0.0, 0.0625, 1.0, 1.0)), 5: ('p65n/src_03', None), 7: ('p60n/src_05', None), 9: ('p112n/src_03', (0.2, 0.235, 0.847, 0.8415)), 11: ('p56n/src_07', None), 13: ('p61n/src_06', None), 14: ('p112n/src_01', (0.0, 0.0, 1.0, 1875/2000))},  # 12/28 새 사진 3장: 표지 · 끝장 = 겨울 길 셀카(간판 글씨만 지움) · 3 = 유리 해골 · 9 = 달 조명(기기 글씨 지움)
 '113': {1: ('p113n/src_02', (0.06, 0.15, 0.9667, 1.0)), 3: ('p59n/src_03', None), 5: ('p113n/src_03', (0.0, 0.0625, 1.0, 1.0)), 7: ('p65n/src_02', None), 9: ('p80n/src_03', None), 11: ('p39/src_04', None), 13: ('p60n/src_03', (0.05, 0.2, 0.83, 0.93)), 14: ('p113n/src_01', None)},  # 12/29 새 사진 3장: 표지(정면) · 끝장(휴대폰을 보는 얼굴) = 볼록거울 속 일렉트릭 바이크 셀카(전화번호 스티커 · 전봇대 번호 · 건물 이름 · 상표는 배경에서 지움) · 5 = 켜 둔 조명
}
SHIFT = {1: 6}
SHIFTN = {('112', 1): 18.3, ('113', 1): 13.5, ('113', 5): 33, ('113', 14): 31.2}  # 112 표지: 글 상자로 옷 상표를 가림 · 113: 얼굴 · 손 · 깃발 · 조명을 안 가리게 아래로
NUDGE = {('112', 1): {'k': -2.4}, ('113', 1): {'k': -1.2}, ('113', 14): {'g': -.8, 'k': .6}}
DROP = {}
NOS = ('112', '113')
SHIFT14 = {k: 22 for k in NOS}
ACCENT = {'112': 'coral', '113': 'green'}
POINT = {k: 13 for k in NOS}
VIDEO = set()
VIVID = {('112', 3), ('112', 9), ('113', 1), ('113', 5), ('113', 14)}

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
            if (no, i) in DROP: boxes = [(k, x, top + DROP[(no, i)] if k in 'wgWG' and top < 75 else top, l) for k, x, top, l in boxes]
            if (no, i) in NUDGE: boxes = [(k, x, top + NUDGE[(no, i)].get(k, 0), l) for k, x, top, l in boxes]
            if (no, i) in VIDEO:
                bg = {'video': True}
            elif i in PLAN[no]:
                bg = {'src': prep(no, i, *PLAN[no][i]), 'style': 'inset:0;width:100%;height:100%;object-fit:cover' + (';filter:saturate(.85) brightness(.9)' if (no, i) in VIVID else '')}
            else:
                g = f'p{no}g/{i:02d}.png'
                bg = {'src': g, 'noshade': not bright(g), 'style': 'inset:0;width:100%;height:100%;object-fit:cover;filter:none'}
            sl.append((bg, '', boxes))
        open(f'c{no}.html', 'w', encoding='utf-8').write(build(sl, no=no, accent=ACCENT.get(no), point=POINT.get(no), formal=True).replace('⏎', '<br>'))
    print('ok')
