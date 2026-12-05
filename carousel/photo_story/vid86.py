# #86 마지막 장(14)을 영상으로 (12/5 지훈님 밤거리 셀카 · 가로 1920×1080 · 앞 5초 · 소리 없음)
# python3 s83_90.py → node render66.js c86 → node render_ov.js c86 14 → python3 vid86.py
import vidgen
vidgen.make('p86n/IMG_0095.mov', 'p86/ov_14.png', '../c86_slide_14.mp4', '../c86_slide_14.png', start=0.5, dur=5.0,
            eq='saturation=0.9:brightness=0.0:contrast=1.0', land=True, xoff=-60)
print('mp4 14')
