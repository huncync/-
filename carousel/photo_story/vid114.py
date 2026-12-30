# #114 마지막 장(14)을 영상으로 (12/30 지훈님이 보낸 포켓3 길거리 영상 · 가로 1280×720 60fps · 소리 없음 · 위치 정보는 지움)
# 얼굴을 확대하지 않으려고 4:5로 자르지 않고, 가로 화면을 위쪽에 두고 아래는 같은 영상을 흐리게 깔아 글 자리로 써요
# python3 s114_120.py 114 → node render66.js c114 → node render_ov.js c114 14 → python3 vid114.py <원본 영상>   (영상 원본은 저장소에 올리지 않음)
import subprocess, sys
from PIL import Image
SRC = sys.argv[1]; T0, T1, SLOW = 5.56, 7.50, 0.5         # 옆을 보며 웃다가 카메라를 보는 2초 · 60fps라 절반 속도로 돌려도 부드러움
VW, VH, Y, X = 1600, 900, 150, 200                       # 영상 크기 · 화면에서의 위치 · 좌우 자르기
m = Image.new('L', (1080, VH), 255); px = m.load()
for y in range(VH):                                       # 위 · 아래를 부드럽게 녹임
    a = min(1, y / 70) * min(1, (VH - 1 - y) / 230)
    for x in range(1080): px[x, y] = int(255 * a)
m.save('p114/mask.png')
f = (f"[0:v]trim={T0}:{T1},setpts=(PTS-STARTPTS)/{SLOW},fps=30,split[a][b];"
     f"[a]scale=-2:1350,crop=1080:1350,gblur=sigma=46,eq=brightness=-0.14:saturation=0.8[bg];"
     f"[b]scale={VW}:{VH}:flags=lanczos,crop=1080:{VH}:{X}:0,eq=saturation=0.92:contrast=1.02,format=yuva420p[v];"
     f"[1:v]format=gray[m];[v][m]alphamerge[vm];[bg][vm]overlay=0:{Y}[c];[c][2:v]overlay=0:0,format=yuv420p[o]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-i', 'p114/mask.png', '-loop', '1', '-i', 'p114/ov_14.png', '-filter_complex', f, '-map', '[o]', '-an',
                '-map_metadata', '-1', '-t', f'{(T1 - T0) / SLOW:.2f}', '-r', '30', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', '../c114_slide_14.mp4'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.6', '-i', '../c114_slide_14.mp4', '-frames:v', '1', '../c114_slide_14.png'], check=True)
print('mp4 14')
