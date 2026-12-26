# #83 ~ #90 글 상자 (s82.py를 복사 · 12/2 · 8편) + 배경 (11/16) — 지훈님 사진 8장(보관함 · 표지와 마지막 장은 얼굴) + 그래픽 6장 · 모자이크 없음(11/16 결정)
# python3 gfx66_70.py → node render66.js gfx → python3 s64_65.py → node render66.js c64 c65
import os
from PIL import Image, ImageOps
from psgen import build
from s48_50 import bright
import stories_83_90 as S

# 장 → ('폴더/src_NN', 자르기 또는 None)
PLAN = {  # 12/4 #83 = 지훈님 새 사진 3장(엘리베이터 셀카 · 마른 소나무 · 회색 건물) · 지훈님 사진(보관함 · 아직 표지로 안 쓴 얼굴 사진 · #86 · #89는 한 달 전 표지(#50 · #43) 다시 씀) · 표지와 마지막 장은 얼굴 · 로고 · 간판 · 다른 사람 얼굴 큰 사진은 뺌
 '83': {1: ('p83n/src_01', (0.17, 0.25, 0.81, 0.85)), 3: ('p49/src_01', None), 5: ('p42/src_10', None), 7: ('p47/src_07', None), 9: ('p83n/src_03', None), 11: ('p43/src_05', None), 13: ('p83n/src_02', None), 14: ('p83n/src_01', (0.17, 0.25, 0.81, 0.85))},
 '84': {1: ('p84n/src_01', (0.408, 0.356, 0.792, 0.716)), 3: ('p84n/src_02', (0.0, 0.1, 0.78, 0.83)), 5: ('p49/src_07', None), 7: ('p84n/src_05', None), 9: ('p44/src_08', None), 11: ('p84n/src_03', None), 13: ('p84n/src_04', None), 14: ('p84n/src_01', (0.445, 0.4275, 0.755, 0.7175))},  # 12/4 지훈님 새 사진 5장 (셀카 · 위스키 · 뷔페 · 트리 · 건물) · 이름표는 잘라서 안 보이게 · 위스키 사진은 오른쪽 사람 잘라 냄
 '85': {1: ('p42/src_01', None), 3: ('p39/src_12', None), 5: ('p41/src_01', None), 7: ('p42/src_13', None), 9: ('p43/src_12', None), 11: ('p41/src_03', None), 13: ('p50/src_07', None), 14: ('p42/src_01', None)},
 '86': {1: ('p86n/src_05', (0.2, 0.25, 0.8, 0.85)), 3: ('p86n/src_02', (0.5, 0.0, 0.85, 0.45)), 5: ('p86n/src_01', None), 7: ('p41/src_13', None), 9: ('p86n/src_04', None), 11: ('p45/src_11', None), 13: ('p41/src_06', None), 14: ('p86n/src_05', (0.28, 0.3, 0.72, 0.78))},  # 12/5 지훈님 새 사진 4장 + 영상(14장) · 셀카 이름표는 잘라 냄 · 라운지 사진은 사람 없는 천장 조명 쪽만
 '87': {1: ('p87n/src_06', (0.15, 0.25, 0.85, 0.95)), 3: ('p87n/src_04', (0.0, 0.0, 0.66, 0.88)), 5: ('p87n/src_05', None), 7: ('p87n/src_03', None), 9: ('p87n/src_01', None), 11: ('p42/src_02', None), 13: ('p44/src_03', None), 14: ('p87n/src_06', (0.22, 0.32, 0.78, 0.88))},  # 12/6 지훈님 새 사진 4장 (시계 · 줄조명 · 스탠드 · 새장 전구) · 표지 · 마지막 장 = 12/6 정장 엘리베이터 셀카 · 초록 천막은 가게 로고 · 이름이 커서 뺌
 '88': {1: ('p51/src_01', (0.17, 0.3, 0.77, 0.86)), 3: ('p44/src_13', None), 5: ('p51/src_06', None), 7: ('p51/src_03', None), 9: ('p47/src_01', None), 11: ('p45/src_01', None), 13: ('p42/src_04', None), 14: ('p51/src_01', (0.17, 0.3, 0.77, 0.86))},
 '89': {1: ('p89n/src_01', None), 3: ('p89n/src_03', (0.15, 0.3, 1.0, 1.0)), 5: ('p89n/src_02', None), 7: ('p89n/src_04', None), 9: ('p89n/src_05', None), 11: ('p41/src_09', None), 13: ('p47/src_12', None), 14: ('p89n/src_01', None)},  # 12/8 지훈님 새 사진 5장 · 표지 · 마지막 장 = 벤치 사진(왼쪽 분은 잘라 냄 · 원본은 저장소에 안 올림) · 커피 사진은 건물 번호가 안 보이게 위쪽을 자름
 '90': {1: ('p90n/src_01', (0.38, 0.0, 0.98, 1.0)), 3: ('p90n/src_02', None), 5: ('p90n/src_03', None), 7: ('p40/src_05', None), 9: ('p41/src_12', None), 11: ('p41/src_10', None), 13: ('p49/src_03', None), 14: ('p90n/src_01', (0.38, 0.0, 0.98, 1.0))},  # 12/9 지훈님 새 사진 · 표지 · 마지막 장 = 오토바이 사진 · 치킨 · 해바라기 · 맥도날드 주문 화면은 #89 9장과 같은 사진이라 뺌
}
SHIFT = {1: 6}
SHIFT14 = {k: 22 for k in ('83', '84', '85', '86', '87', '88', '89', '90')}
ACCENT = {'83': 'lavender', '84': 'coral', '85': 'yellow', '86': 'mint', '87': 'coral', '88': 'green', '89': 'yellow', '90': 'lavender'}
POINT = {k: 13 for k in ('83', '84', '85', '86', '87', '88', '89', '90')}
VIDEO = set()  # 12/5 #86 영상 표지 · 마지막 장은 지훈님 요청으로 엘리베이터 셀카 사진으로 바꿈 (vid86.py는 기록용)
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
            sh = SHIFT14.get(no, 0) if i == 14 else SHIFT.get(i, 0)
            boxes = [(k, x, top + sh if top < 80 and k != 'S' else top, l) for k, x, top, l in boxes]
            if (no, i) in VIDEO:
                bg = {'video': True}
            elif i in PLAN[no]:
                bg = {'src': prep(no, i, *PLAN[no][i]), 'style': 'inset:0;width:100%;height:100%;object-fit:cover' + (';filter:saturate(.85) brightness(.9)' if (no, i) in VIVID else '')}
            else:
                g = f'p{no}g/{i:02d}.png'
                bg = {'src': g, 'noshade': not bright(g), 'style': 'inset:0;width:100%;height:100%;object-fit:cover;filter:none'}
            sl.append((bg, '', boxes))
        open(f'c{no}.html', 'w', encoding='utf-8').write(build(sl, no=no, accent=ACCENT.get(no), point=POINT.get(no)))
    print('ok')
