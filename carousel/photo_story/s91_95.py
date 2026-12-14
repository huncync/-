# #91 ~ #95 글 상자 (s83_90.py를 복사 · 12/7 · 5편) + 배경 (11/16) — 지훈님 사진 8장(보관함 · 표지와 마지막 장은 얼굴) + 그래픽 6장 · 모자이크 없음(11/16 결정)
# python3 gfx66_70.py → node render66.js gfx → python3 s64_65.py → node render66.js c64 c65
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_91_95 as S

# 장 → ('폴더/src_NN', 자르기 또는 None)
PLAN = {  # 12/7 · 사진 은행에서 골라요(#87 ~ #90에 쓴 사진은 빼기) · 표지 · 마지막 장 = 한 달 넘게 안 쓴 얼굴 사진(#55 · #62 · #60 · #67 · #52 표지) · 큰 간판 · 로고 · 다른 사람 얼굴 사진은 뺌
 '91': {1: ('p91n/src_01', (0.143, 0.3, 1.0, 0.975)), 3: ('p91n/src_02', None), 5: ('p91n/src_03', (0.15, 0.08, 0.8, 0.69)), 7: ('p42/src_14', None), 9: ('p39/src_05', None), 11: ('p50/src_04', None), 13: ('p48/src_06', None), 14: ('p91n/src_01', (0.143, 0.3, 1.0, 0.975))},  # 12/10 지훈님 새 사진 · 표지 · 마지막 장 = 거울 셀카(오른쪽 지나가는 분은 잘라 냄 · 원본은 저장소에 안 올림) · 3장 = 전시장 천장(전광판 · 사람은 잘라 냄) · 5장 = 깨진 향수병
 '92': {1: ('p92n/src_04', None), 3: ('p92n/src_02', None), 5: ('p92n/src_03', None), 7: ('p61n/src_05', None), 9: ('p48/src_07', None), 11: ('p60n/src_04', None), 13: ('p92n/src_04', None), 14: ('p92n/src_01', None)},
 '93': {1: ('p93n/src_01', (0.0, 0.0, 0.8, 0.75)), 3: ('p93n/src_03', None), 5: ('p93n/src_04', None), 7: ('p44/src_02', None), 9: ('p45/src_09', None), 11: ('p56n/src_03', None), 13: ('p93n/src_05', None), 14: ('p93n/src_02', None)},  # 12/12 new photos: cover = Apple Store selfie (cropped to exclude others), last = elevator selfie
 '94': {1: ('p50/src_05', (0.15, 0.2, 0.95, 0.85)), 3: ('p59s/src_06', None), 5: ('p45/src_06', None), 7: ('p94n/src_01', None), 9: ('p74n/src_05', None), 11: ('p64n/src_04', None), 13: ('p73n/src_02', None), 14: ('p50/src_05', (0.15, 0.2, 0.95, 0.85))},  # 12/13 지훈님 새 사진 · 영상: 7장 = 자전거 옆 흔들린 사진(바쁜 날 무드) · 14장 = 로비 셀카 영상(vid94.py · 첫 장은 보너스 조건 때문에 사진 유지)
 '95': {1: ('p95n/src_01', (0.365, 0.181, 0.725, 1.0)), 3: ('p95n/src_03', (0.0, 0.0, 1.0, 0.8)), 5: ('p95n/src_02', (0.0, 0.17, 1.0, 1.0)), 7: ('p95n/src_04', (0.087, 0.35, 0.66, 0.8875)), 9: ('p95n/src_07', (0.0, 0.0, 1.0, 0.93)), 11: ('p95n/src_06', None), 13: ('p95n/src_05', (0.173, 0.075, 0.853, 0.7125)), 14: ('p95n/src_01', (0.365, 0.181, 0.725, 1.0))},  # 12/14 지훈님 새 사진 7장: 표지 · 마지막 장 = 거리 카페 테라스(위쪽 간판 · 전화번호는 잘라 냄) · 3장 위스키(코스터 상표는 잘라 냄) · 5장 자전거 핸들(FREEDOM) · 7장 바 조명(가게 이름은 잘라 냄) · 9장 꽃 액자 · 11장 조명 · 13장 트리(포스터 · 은행 간판은 잘라 냄)
}
SHIFT = {1: 6}
SHIFTN = {('92', 1): -12, ('92', 13): 6, ('93', 1): 15, ('93', 14): -7, ('94', 14): 27}
NOS = ('91', '92', '93', '94', '95')
SHIFT14 = {k: 22 for k in NOS}
ACCENT = {'91': 'yellow', '92': 'mint', '93': 'green', '94': 'coral', '95': 'lavender'}
POINT = {k: 13 for k in NOS}
VIDEO = {('94', 14)}  # 12/13 #94 마지막 장 = 지훈님 로비 셀카 영상 (첫 장은 보너스 조건 때문에 사진)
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
        open(f'c{no}.html', 'w', encoding='utf-8').write(build(sl, no=no, accent=ACCENT.get(no), point=POINT.get(no), formal=int(no) >= 94))
    print('ok')
