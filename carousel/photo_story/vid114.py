# #114 · #115 마지막 장(14)을 영상으로 (지훈님이 보낸 포켓3 길거리 영상 · 가로 1280×720 60fps · 소리 없음 · 위치 정보는 지움)
# 얼굴을 확대하지 않으려고 4:5로 자르지 않고, 가로 화면을 위쪽에 두고 아래는 같은 영상을 흐리게 깔아 글 자리로 써요
# python3 s114_120.py 114 → node render66.js c114 → node render_ov.js c114 14 → python3 vid114.py 114 <원본 영상>   (영상 원본은 저장소에 올리지 않음)
import subprocess, sys
from PIL import Image
CUT = {
 # 옆을 보며 웃다가 카메라를 보는 2초 · 60fps라 절반 속도로 돌려도 부드러움
 '114': dict(t=(5.56, 7.50), slow=0.5, fps=30, size=(1600, 900), y=150, x=200, fade=(70, 230), look='eq=saturation=0.92:contrast=1.02'),
 # 위를 보다가 카메라를 보는 1.45초 · 말하지 않는 구간 · 뒤가 돌벽이라 간판이 거의 없음 · 역광이라 화면 전체를 조금 밝게
 '115': dict(t=(1.97, 3.42), slow=0.4, fps=24, size=(1440, 810), y=160, x=185, fade=(60, 210), look='eq=saturation=0.94:contrast=1.03:gamma=1.12', still=1.83),
}
NO, SRC = sys.argv[1], sys.argv[2]; c = CUT[NO]; (T0, T1), (VW, VH), Y, X = c['t'], c['size'], c['y'], c['x']
m = Image.new('L', (1080, VH), 255); px = m.load()
for y in range(VH):                                       # 위 · 아래를 부드럽게 녹임
    a = min(1, y / c['fade'][0]) * min(1, (VH - 1 - y) / c['fade'][1])
    for x in range(1080): px[x, y] = int(255 * a)
m.save(f'p{NO}/mask.png')
f = (f"[0:v]trim={T0}:{T1},setpts=(PTS-STARTPTS)/{c['slow']},fps={c['fps']},split[a][b];"
     f"[a]scale=-2:1350,crop=1080:1350,gblur=sigma=46,eq=brightness=-0.14:saturation=0.8[bg];"
     f"[b]scale={VW}:{VH}:flags=lanczos,crop=1080:{VH}:{X}:0,{c['look']},format=yuva420p[v];"
     f"[1:v]format=gray[m];[v][m]alphamerge[vm];[bg][vm]overlay=0:{Y}[c];[c][2:v]overlay=0:0,format=yuv420p[o]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-i', f'p{NO}/mask.png', '-loop', '1', '-i', f'p{NO}/ov_14.png', '-filter_complex', f, '-map', '[o]', '-an',
                '-map_metadata', '-1', '-t', f'{(T1 - T0) / c["slow"]:.2f}', '-r', str(c['fps']), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', f'../c{NO}_slide_14.mp4'], check=True)
at = ['-ss', str(c['still'])] if 'still' in c else ['-sseof', '-0.6']     # 표지 사진으로 쓸 순간
subprocess.run(['ffmpeg', '-v', 'error', '-y', *at, '-i', f'../c{NO}_slide_14.mp4', '-frames:v', '1', f'../c{NO}_slide_14.png'], check=True)
print('mp4', NO, 14)
