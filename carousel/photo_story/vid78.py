# #78 마지막 장을 영상으로 (11/29 지훈님 영상 · 가로 1920×1080 · 3.5초)
# python3 s76_80.py → node render66.js c78 → node render_ov.js c78 14 → python3 vid78.py
import vidgen
SRC = 'p78n/IMG_9951.mov'
EQ = 'saturation=0.85:brightness=-0.03'
vidgen.make(SRC, 'p78/ov_14.png', '../c78_slide_14.mp4', '../c78_slide_14.png', start=0.0, dur=3.5, eq=EQ, land=True)
print('mp4 14')
