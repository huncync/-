# #106 ~ #111 글 상자 (s101_105.py를 복사 · 12/21 · 6편 · 지훈님 말투) + 배경 — 표지 · 마지막 장 = 한 달 넘게 안 쓴(또는 안 쓴) 얼굴 사진 · 안쪽 6장 = 한 달 가까이 안 쓴 보관함 사진 + 그래픽 6장
# python3 gfx106_111.py → node style_samples/render.js $PWD/gfx106_111.html $PWD/gfx106_111_out → python3 gfx106_111.py --copy → python3 s106_111.py → node render66.js c106 c107 c108 c109 c110 c111
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_106_111 as S

# 장 → ('폴더/src_NN', 자르기 또는 None) · 크리스마스 트리 · 상표 · 다른 사람 · 간판이 나온 사진은 뺌
PLAN = {
 '106': {1: ('p106n/src_02', None), 3: ('p72n/src_03', None), 5: ('p77n/src_03', None), 7: ('p106n/src_06', None), 9: ('p41/src_04', None), 11: ('p106n/src_01', (0.18, 0.08, 0.78, 0.643)), 13: ('p78n/src_01', None), 14: ('p106n/src_02', None)},  # 12/22 새 사진: 표지 · 끝장 = 엘리베이터 셀카(가까이) · 7장 사무실에서 일하는 뒷모습 · 11장 신호 기다리는 자전거(지나가는 분 · 차 · 깃발 잘라 냄)
 '107': {1: ('p107n/src_01', (265/1536, 400/2048, 1385/1536, 1800/2048)), 3: ('p43/src_08', None), 5: ('p40/src_11', None), 7: ('p75n/src_02', None), 9: ('p41/src_02', None), 11: ('p90n/src_03', None), 13: ('p47/src_08', None), 14: ('p107n/src_01', (165/1536, 262/2048, 1445/1536, 1862/2048))},  # 12/22 저녁 새 사진: 표지 · 끝장 = 검은 코트 · 정장, 손으로 가리키며 웃는 사진(옆 사람들은 배경에서 지움)
 '108': {1: ('p108n/src_01', (0.0, 161/2576, 1.0, 1.0)), 3: ('p44/src_01', None), 5: ('p77n/src_04', None), 7: ('p78n/src_02', None), 9: ('p79n/src_06', None), 11: ('p69n/src_06', None), 13: ('p106n/src_07', (0.0, 0.28, 0.64, 0.88)), 14: ('p108n/src_02', None)},  # 12/23 새 사진: 표지 = 헬스장 거울 뒷모습 셀카(유리의 상호는 배경에서 지움) · 끝장 = 벤치에 앉은 옆모습(기구 상표는 잘라 냄) · 13장 노트북 일정 칸 + 자판(마우스패드 상표 잘라 냄)
 '109': {1: ('p109n/src_01', (0.0, 0.0, 1.0, 1875/2000)), 3: ('p87n/src_03', None), 5: ('p42/src_10', None), 7: ('p80n/src_04', None), 9: ('p78n/src_03', None), 11: ('p74n/src_02', None), 13: ('p106n/src_05', None), 14: ('p109n/src_01', (0.0, 0.0, 1.0, 1875/2000))},  # 12/24 새 사진: 표지 · 끝장 = 골목 볼록거울 셀카(건물 이름은 배경에서 지움) · 12/22 새 사진: 13장 아래를 보는 얼굴(글은 아래로 내림)
 '110': {1: ('p110n/src_01', (0.0, 0.0625, 1.0, 1.0)), 3: ('p41/src_05', None), 5: ('p77n/src_02', None), 7: ('p43/src_05', None), 9: ('p45/src_11', None), 11: ('p91n/src_02', None), 13: ('p41/src_01', None), 14: ('p110n/src_01', (0.0, 0.0625, 1.0, 1.0))},  # 12/25 표지 · 끝장 = 지훈님이 보낸 엘리베이터 셀카(검은 코트)
 '111': {1: ('p111n/src_01', (0.0, 0.0625, 1.0, 1.0)), 3: ('p111n/src_03', None), 5: ('p111n/src_02', (0.30, 0.215, 0.705, 0.595)), 7: ('p111n/src_05', (0.0, 0.2, 0.52, 0.688)), 9: ('p111n/src_04', None), 11: ('p111n/src_06', None), 13: ('p39/src_02', None), 14: ('p111n/src_01', (0.0, 0.0625, 1.0, 1.0))},  # 12/27 지훈님 사진 6장: 표지 · 끝장 = 배낭 멘 엘리베이터 셀카, 5장 카메라 · 7장 술병 선반만 보이게 자름
}
SHIFT = {1: 6}
SHIFTN = {('108', 1): 12, ('109', 13): 36}  # 13장 글 상자를 얼굴 아래로
DROP = {('111', 14): 5, ('110', 14): 5, ('107', 14): 5.4, ('108', 14): 4}  # 가리키는 손이 보이게 위쪽 글 상자 두 개만 더 내림
NOS = ('106', '107', '108', '109', '110', '111')
KDOWN = {('111', 5): 3.4, ('111', 11): 2}  # 두 줄 글 상자와 아래 괄호 상자가 겹치지 않게
SHIFT14 = {k: 22 for k in NOS}
ACCENT = {'106': 'yellow', '107': 'coral', '108': 'green', '109': 'lavender', '110': 'mint', '111': 'yellow'}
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
            if (no, i) in DROP: boxes = [(k, x, top + DROP[(no, i)] if k in 'wgWG' and top < 75 else top, l) for k, x, top, l in boxes]
            if (no, i) in KDOWN: boxes = [(k, x, top + KDOWN[(no, i)] if k == 'k' else top, l) for k, x, top, l in boxes]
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
