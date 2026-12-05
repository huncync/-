# #78 표지 · 마지막 장을 영상으로 (11/29 지훈님 영상 · 가로 1920×1080 · 3.5초 · 11/29 표지도 영상으로 요청)
# python3 s76_80.py → node render66.js c78 → node render_ov.js c78 1 14 → python3 vid78.py
import vidgen
SRC = 'p78n/IMG_9951.mov'
EQ = 'saturation=0.85:brightness=-0.03'
for n in (1, 14):
    vidgen.make(SRC, f'p78/ov_{n:02d}.png', f'../c78_slide_{n:02d}.mp4', f'../c78_slide_{n:02d}.png', start=0.0, dur=3.5, eq=EQ, land=True)
    print('mp4', n)
