# #101 ~ #105 글 상자 (s96_100.py를 복사 · 12/18 · 5편 · 지훈님 말투) + 배경 — 지훈님 사진 8장(보관함 · 표지와 마지막 장은 한 달 넘게 안 쓴 얼굴 사진) + 그래픽 6장
# python3 gfx101_105.py → node style_samples/render.js $PWD/gfx101_105.html $PWD/gfx101_105_out → python3 gfx101_105.py --copy → python3 s96_100.py → node render66.js c101 c102 c103 c104 c105
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_101_105 as S

# 장 → ('폴더/src_NN', 자르기 또는 None)
PLAN = {  # 12/18 · 사진 은행에서 골라요(아직 안 쓴 사진 위주) · 표지 · 마지막 장 = 안 쓴 얼굴 사진 또는 한 달 넘게 안 쓴 얼굴 사진(#55 · #57 · #54 표지) · 다른 사람 · 큰 간판 · 번호판이 나온 사진은 뺌
 '101': {1: ('p101n/src_01w', None), 3: ('p101n/src_02', (0.2, 0.45, 0.78, 1)), 5: ('p101n/src_03', (0, 0.1, 1, 0.95)), 7: ('p52s/src_07', None), 9: ('p42/src_07', None), 11: ('p101n/src_04', (0.28, 0.3, 1, 0.806)), 13: ('p47/src_02', None), 14: ('p101n/src_01w', None)},  # 12/19 지훈님이 보낸 셀카(표지·끝장) · 식물·의자(벽 글자 잘라 냄) · 라멘 영상 장면 2개
 '102': {1: ('p102n/src_01', None), 3: ('p40/src_03', None), 5: ('p59s/src_03', None), 7: ('p45/src_13', None), 9: ('p40/src_06', None), 11: ('p43/src_13', None), 13: ('p59s/src_07', None), 14: ('p102n/src_01', None)},  # 12/20 지훈님이 보낸 여우 사진(표지·끝장 · 4:5 그대로 · 보정 없음)
 '103': {1: ('p103n/src_01', (0, 0.0625, 1, 1)), 3: ('p103n/src_02', None), 5: ('p103n/src_03', (0.12, 0.25, 0.95, 1)), 7: ('p103n/src_04', (0.05, 0.47, 1, 1)), 9: ('p50/src_02', None), 11: ('p50/src_03', None), 13: ('p50/src_06', None), 14: ('p103n/src_01', (0, 0.0625, 1, 1))},  # 12/20 지훈님이 보낸 거울 셀카(표지·끝장) · 회 · 보자기 선물(뒤 상자 글자 잘라 냄) · 식물·의자(벽 글자 잘라 냄) · 벽 글자 사진은 큰 간판이라 뺌
 '104': {1: ('p104n/src_01', (0, 0.1, 0.83, 0.88)), 3: ('p104n/src_02', (0.12, 0, 1, 0.66)), 5: ('p58n/src_03', None), 7: ('p48/src_02', None), 9: ('p42/src_06', None), 11: ('p43/src_11', None), 13: ('p56n/src_04', None), 14: ('p104n/src_01', (0, 0.1, 0.83, 0.88))},  # 12/21 지훈님이 보낸 볼록거울 셀카(표지·끝장 · 아래 상자 · 위 건물 글자는 잘라 냄) · 3장 나무 테이블(아래 열쇠 잘라 냄)
 '105': {1: ('p105n/src_01', (0.12, 0.07, 0.97, 0.867)), 3: ('p47/src_06', None), 5: ('p39/src_08', None), 7: ('p55s/src_06', None), 9: ('p48/src_01', None), 11: ('p39/src_10', None), 13: ('p59n/src_07', None), 14: ('p105n/src_02', (0.22, 0.12, 0.88, 0.74))},  # 12/21 지훈님이 보낸 오토바이 거울 셀카 2장(표지 · 끝장) · 전봇대 전화번호 스티커 · QR · 지나가는 분은 잘라 냄 · 원본은 저장소에 안 올림
}
SHIFT = {1: 6}
SHIFTN = {('103', 14): 32}  # 12/20 #103 끝장: 거울 셀카 얼굴이 가운데라 글 상자를 턱 아래로
NOS = ('101', '102', '103', '104', '105')
SHIFT14 = {k: 22 for k in NOS}
ACCENT = {'101': 'yellow', '102': 'green', '103': 'coral', '104': 'lavender', '105': 'mint'}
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
