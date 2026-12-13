# #94 마지막 장(14)을 영상으로 (12/4 지훈님 로비 셀카 · 가로 1920×1080 · 소리 없음 · 끝에 웃는 장면까지 · 위치 정보는 지움)
# python3 s91_95.py → node render66.js c94 → node render_ov.js c94 14 → python3 vid94.py
import vidgen
EQ = 'saturation=0.9:brightness=0.0:contrast=1.0'
vidgen.make('p94n/IMG_0154.mov', 'p94/ov_14.png', '../c94_slide_14.mp4', '../c94_slide_14.png', start=1.0, dur=5.6, eq=EQ, land=True, xoff=0)
print('mp4 14')
