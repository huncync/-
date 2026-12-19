# #86 표지(1) · 마지막 장(14)을 영상으로 (12/5 지훈님 밤거리 셀카 · 가로 1920×1080 · 소리 없음 · 표지는 앞 5초, 마지막 장은 뒤 5초)
# python3 s83_90.py → node render66.js c86 → node render_ov.js c86 1 14 → python3 vid86.py
import vidgen
EQ = 'saturation=0.9:brightness=0.0:contrast=1.0'
vidgen.make('p86n/IMG_0095.mov', 'p86/ov_01.png', '../c86_slide_01.mp4', '../c86_slide_01.png', start=0.5, dur=5.0, eq=EQ, land=True, xoff=-60)
vidgen.make('p86n/IMG_0095.mov', 'p86/ov_14.png', '../c86_slide_14.mp4', '../c86_slide_14.png', start=6.0, dur=5.0, eq=EQ, land=True, xoff=-60)
print('mp4 1 14')
