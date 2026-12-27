"""렌더링한 프레임 + 효과음 + 자막 -> 릴스용 mp4 두 버전.
사용법: python assemble.py <화> <프레임폴더> <출력폴더> <글꼴.ttf>   (ffmpeg, pillow, scipy 필요)
"""
import sys, os, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from episodes import frames
ep, SRC, DST, FONT = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
CAP = {1: '5분만 눈 붙인다던 애', 2: '알람 끄는 법', 3: '2027년엔 진짜 다이어트', 4: '"나 배 안 고파"라던 애', 5: '카메라 켜달라고 하면'}[ep]
SR = 44100; g = np.random.default_rng(1)
T = lambda d: np.arange(int(d*SR))/SR
flt = lambda x, f, k='low': sosfilt(butter(4, f, k, fs=SR, output='sos'), x)
env = lambda t, a, r: np.minimum(t/a, 1)*np.exp(-np.maximum(t-a, 0)/r)
def ring(d):
    t = T(d); hit = (t*22) % 1; x = sum(np.sin(2*np.pi*f*t)*w for f, w in ((2093, 1), (2637, .7), (4310, .35), (5870, .2)))
    return x*np.exp(-hit*2.2)*.16*np.minimum(1, (d-t)*60)
def pop(f=420): t = T(.13); return np.sin(2*np.pi*np.cumsum(f*(1+2.2*t/.13))/SR)*env(t, .004, .035)*.7
def boing(f=300, d=.35): t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*14*t)*np.exp(-t*7)))/SR)*env(t, .006, .11)*.35
def squish(): t = T(.22); return flt(g.normal(size=len(t)), (250, 1100), 'band')*env(t, .03, .06)*1.1+np.sin(2*np.pi*(190-400*t)*t)*env(t, .01, .06)*.4
def munch(): t = T(.1); return flt(g.normal(size=len(t)), (500, 2600), 'band')*env(t, .006, .022)*.5
def whoosh(d=.28): t = T(d); return flt(g.normal(size=len(t)), (500, 2400), 'band')*np.sin(np.pi*t/d)**2*.45
def slide(): t = T(.5); return np.sin(2*np.pi*np.cumsum(880-900*t)/SR)*np.sin(np.pi*t/.5)*.16
def tink(f=1568): t = T(.6); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*env(t, .003, .16)*.22
snore = lambda: (lambda t: flt(np.sign(np.sin(2*np.pi*46*t))*.5+g.normal(size=len(t))*.3, 420)*np.sin(np.pi*t/.75)**2*.35)(T(.75))
EV = {1: [], 2: [(0, ring(2.42)), (2.62, pop()), (4.42, flt(ring(1.5), 520)*2.6+np.sin(2*np.pi*70*T(1.5))*.12), (5.88, squish()), (6.3, tink(1318))],
      3: [(1.32, munch())]+[(1.7+.345*i, munch()*.7) for i in range(5)]+[(2.95, whoosh()), (3.32, pop()), (4.1, boing(260)), (5.0, whoosh(.3)*.6), (5.85, tink())],
      4: [(.8, boing(420, .25)*.6), (2.05, whoosh()), (2.38, pop(360)), (3.15, boing(240)), (4.5, slide())]+[(4.8+.33*i, munch()*.7) for i in range(5)]+[(5.45, tink())],
      5: [(1.75, slide()), (2.25, snore()), (2.45, boing(520, .25)), (3.05, snore()*.7), (3.3, whoosh()), (3.62, pop(500)), (4.2, tink())]}[ep]
seq = frames(ep) if ep > 1 else list(range(10, 140))
tmp = tempfile.mkdtemp()
if ep == 1: pics = {i: f'{SRC}/{i:04d}.png' for i in seq}
else:       # 움직이는 영역을 배경 위에 겹침
    load = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float)
    bg = load(f'{SRC}/bg.png'); z = load(f'{SRC}/0000.png'); h = len(z); o0 = round(len(bg)*.26)
    off = min(range(o0-6, o0+7), key=lambda o: np.abs(bg[o:o+h]-z).mean()); print('겹침 오차', round(np.abs(bg[off:off+h]-z).mean(), 2))
    m = np.ones(h); m[:24] = np.linspace(0, 1, 24); m[-24:] = np.linspace(1, 0, 24); m = m[:, None, None]; pics = {}
    for i in set(seq):
        o = bg.copy(); o[off:off+h] = o[off:off+h]*(1-m)+load(f'{SRC}/{i:04d}.png')*m; pics[i] = f'{tmp}/c{i:04d}.png'; Image.fromarray(o.round().astype('uint8')).save(pics[i])
for k, i in enumerate(seq): os.symlink(os.path.abspath(pics[i]), f'{tmp}/{k:04d}.png')
dur = len(seq)/24; a = np.zeros(int(dur*SR)+SR)
for t, x in EV: i = int(t*SR); x = x[:len(a)-i]; a[i:i+len(x)] += x
a = np.tanh(a[:int(dur*SR)]*1.1)*.8; wavfile.write(f'{tmp}/a.wav', SR, (a*32767).astype('int16'))
F = ImageFont.truetype(FONT, 78); xy = (540, 400); sh = Image.new('RGBA', (1080, 1920)); dk = (40, 20, 10, 205)
ImageDraw.Draw(sh).text((540, 404), CAP, font=F, fill=dk, anchor='mm', stroke_width=6, stroke_fill=dk); sh = sh.filter(ImageFilter.GaussianBlur(6))
ImageDraw.Draw(sh).text(xy, CAP, font=F, fill='white', anchor='mm', stroke_width=2, stroke_fill=(70, 40, 25, 255)); sh.save(f'{tmp}/cap.png')
V = 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.4'; enc = '-c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -movflags +faststart -r 24 -c:a aac -b:a 160k -shortest'.split()
base = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{tmp}/%04d.png']; au = ['-i', f'{tmp}/a.wav'] if EV else ['-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono']
subprocess.run(base+au+['-vf', V]+enc+[f'{DST}/ep{ep:02d}_clean.mp4'], check=True)
subprocess.run(base+au+['-i', f'{tmp}/cap.png', '-filter_complex', f'[0]{V}[a];[a][2]overlay[v]', '-map', '[v]', '-map', '1:a']+enc+[f'{DST}/ep{ep:02d}_caption.mp4'], check=True)
