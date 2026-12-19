# 3만 이벤트(cev) 표지를 영상으로 (12/1 지훈님 우산 셀카 · 세로 1080×1920 · 앞 5초 · 얼굴이 글 상자 위에 오게 · 소리 없음)
# python3 event30k_v2.py → node render66.js cev → node render_ov.js cev 1 → python3 videv.py
import vidgen
SRC = 'pev/IMG_3437.mov'
vidgen.make(SRC, 'pev/ov_01.png', '../cev_slide_01.mp4', '../cev_slide_01.png', start=0.0, dur=5.0, yoff=150,
            eq='saturation=0.9:brightness=0.0:contrast=1.0')
print('mp4 1')
