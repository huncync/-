"""렌더링한 프레임 + 효과음 + 자막 -> 릴스용 mp4 두 버전.
사용법: python assemble.py <화> <프레임폴더> <출력폴더> <글꼴.ttf>   (ffmpeg, pillow, scipy 필요)
"""
import sys, os, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import episodes, couple
LOVE = sys.argv[1].startswith('love')  # love1 = 먹구·뭉게 1화
frames = couple.frames if LOVE else episodes.frames
ep, SRC, DST, FONT = int(sys.argv[1].replace('love', '')), sys.argv[2], sys.argv[3], sys.argv[4]
CAP = {1: '5분만 눈 붙인다던 애', 2: '알람 끄는 법', 3: '2027년엔 진짜 다이어트', 4: '"나 배 안 고파"라던 애', 5: '카메라 켜달라고 하면'}[ep] if not LOVE else {1: '웃으라 해도 안 웃는 남친', 2: '안 삐졌다는 여친 푸는 법'}[ep]
NAME = f'love{ep:02d}' if LOVE else f'ep{ep:02d}'; SR = 44100; g = np.random.default_rng(1)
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
def beep(f=1046): t = T(.12); return np.sin(2*np.pi*f*t)*env(t, .004, .05)*.3
def shutter():
    x = np.zeros(int(.2*SR))
    for o in (0, .075): t = T(.05); i = int(o*SR); x[i:i+len(t)] += flt(g.normal(size=len(t)), (1200, 7000), 'band')*env(t, .001, .011)*1.3
    return x
def slide_in(): t = T(1.1); return flt(g.normal(size=len(t)), (300, 1300), 'band')*np.sin(np.pi*t/1.1)**2*.3
snore = lambda: (lambda t: flt(np.sign(np.sin(2*np.pi*46*t))*.5+g.normal(size=len(t))*.3, 420)*np.sin(np.pi*t/.75)**2*.35)(T(.75))
EV = {1: [], 2: [(0, ring(2.42)), (2.62, pop()), (4.42, flt(ring(1.5), 520)*2.6+np.sin(2*np.pi*70*T(1.5))*.12), (5.88, squish()), (6.3, tink(1318))],
      3: [(1.32, munch())]+[(1.7+.345*i, munch()*.7) for i in range(5)]+[(2.95, whoosh()), (3.32, pop()), (4.1, boing(260)), (5.0, whoosh(.3)*.6), (5.85, tink())],
      4: [(.8, boing(420, .25)*.6), (2.05, whoosh()), (2.38, pop(360)), (3.15, boing(240)), (4.5, slide())]+[(4.8+.33*i, munch()*.7) for i in range(5)]+[(5.45, tink())],
      5: [(1.75, slide()), (2.25, snore()), (2.45, boing(520, .25)), (3.05, snore()*.7), (3.3, whoosh()), (3.62, pop(500)), (4.2, tink())]}[ep] if not LOVE else {1: [(.3, beep()), (1.15, beep()), (2.0, beep()), (1.98, squish()), (2.88, shutter()), (3.46, boing(300)), (5.0, tink(1318)*.7), (5.25, tink(1760)*.7), (5.96, boing(520, .25)*.9)], 2: [(2.58, whoosh(.2)*.6), (3.3, whoosh(.22)*.7), (4.25, slide_in()), (5.4, pop(360)*.7), (5.98, tink(1318)), (6.1, tink(1760)*.8), (11.3, boing(300)*.8), (14.3, tink(1318)*.7), (14.55, tink(1760)*.7)]}[ep]
seq = frames(ep) if ep > 1 or LOVE else list(range(10, 140))
tmp = tempfile.mkdtemp()
if ep == 1 and not LOVE: pics = {i: f'{SRC}/{i:04d}.png' for i in seq}
else:       # 움직이는 영역을 배경 위에 겹침
    load = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float)
    bg = load(f'{SRC}/bg.png'); z = load(f'{SRC}/0000.png'); h = len(z); o0 = round(len(bg)*(.24 if LOVE else .26))
    off = min(range(o0-6, o0+7), key=lambda o: np.abs(bg[o:o+h]-z).mean()); print('겹침 오차', round(np.abs(bg[off:off+h]-z).mean(), 2))
    m = np.ones(h); m[:24] = np.linspace(0, 1, 24); m[-24:] = np.linspace(1, 0, 24); m = m[:, None, None]; pics = {}
    for i in set(seq):
        o = bg.copy(); o[off:off+h] = o[off:off+h]*(1-m)+load(f'{SRC}/{i:04d}.png')*m; pics[i] = f'{tmp}/c{i:04d}.png'; Image.fromarray(o.round().astype('uint8')).save(pics[i])
def viewfinder(im, t):
    """셀카 화면: 모서리 표시, 3·2·1, 찰칵 플래시"""
    if t > 3.25: return im
    o = Image.new('RGBA', im.size); d = ImageDraw.Draw(o); w, h = im.size; a = 235
    for x, sx in ((.06*w, 1), (.94*w, -1)):
        for y, sy in ((.27*h, 1), (.765*h, -1)): d.line([(x+sx*46, y), (x, y), (x, y+sy*46)], fill=(255, 255, 255, a), width=5, joint='curve')
    for n, t0 in ((3, .3), (2, 1.15), (1, 2.0)):
        u = (t-t0)/.8
        if 0 <= u < 1: k = 1.25-.25*min(u*5, 1); d.text((w/2, h*.302), str(n), font=ImageFont.truetype(FONT, int(76*k)), fill=(255, 255, 255, int(255*min(1, (1-u)*4))), anchor='mm', stroke_width=3, stroke_fill=(60, 40, 30, int(200*min(1, (1-u)*4))))
    im = Image.alpha_composite(im.convert('RGBA'), o); fl = max(0, 1-abs(t-2.93)/.05) if t < 2.93 else max(0, 1-(t-2.93)/.3)
    return Image.blend(im, Image.new('RGBA', im.size, 'white'), .95*fl).convert('RGB')
for k, i in enumerate(seq):
    if LOVE and ep == 1: viewfinder(Image.open(pics[i]).convert('RGB'), k/24).convert('RGB').save(f'{tmp}/{k:04d}.png')
    else: os.symlink(os.path.abspath(pics[i]), f'{tmp}/{k:04d}.png')
dur = len(seq)/24; a = np.zeros(int(dur*SR)+SR)
for t, x in EV: i = int(t*SR); x = x[:len(a)-i]; a[i:i+len(x)] += x
def pluck(f, d=1.6):   # 우쿨렐레 느낌의 튕기는 소리
    t = T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.2+1.6*k))/k**1.4 for k in range(1, 7))*np.minimum(t/.003, 1)
def music(dur):
    x = np.zeros(int((dur+3)*SR)); b = 60/104/2; ch = [(261.6, 329.6, 392.0, 523.3), (246.9, 293.7, 392.0, 493.9), (220.0, 261.6, 329.6, 440.0), (220.0, 261.6, 349.2, 440.0)]; k = 0
    while k*b < dur:
        c = ch[k//8 % 4]; n = [0, 2, 1, 3, 2, 1, 3, 2][k % 8]; y = pluck(c[n])*(.9 if k % 4 == 0 else .6)
        if k % 8 == 0: y = y+pluck(c[0]/2)*.8
        i = int(k*b*SR); x[i:i+len(y)] += y; k += 1
    x = x[:int(dur*SR)]; t = np.arange(len(x))/SR; return x*np.minimum(t/.3, 1)*np.minimum((dur-t)/1.2, 1)
talk = couple.TALK.get(ep, []) if LOVE else []; vd = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'voice{ep:02d}'); v = np.zeros(len(a))
MUTE = os.environ.get('VOICE') == 'none'; NAME += '_novoice' if MUTE else ''   # VOICE=none: 목소리만 뺀 판(캡컷 등에서 음성을 입힐 때)
for n, t, d, w, tx in ([] if MUTE else talk): x = wavfile.read(f'{vd}/{n}.wav')[1]/32768.; i = int(t*SR); rms = np.sqrt((x[np.abs(x) > .03]**2).mean()); v[i:i+len(x)] += x*.17/rms
fin = lambda x: wavfile.write(f'{tmp}/a.wav', SR, (np.tanh(x*1.1)*.8*32767).astype('int16'))
n = int(dur*SR); a = a[:n]*(.5 if talk else 1)+v[:n]; fin(a)
F = ImageFont.truetype(FONT, 78); xy = (540, 400); sh = Image.new('RGBA', (1080, 1920)); dk = (40, 20, 10, 205)
if talk: xy = (540, 330)
ImageDraw.Draw(sh).text((540, xy[1]+4), CAP, font=F, fill=dk, anchor='mm', stroke_width=6, stroke_fill=dk); sh = sh.filter(ImageFilter.GaussianBlur(6))
ImageDraw.Draw(sh).text(xy, CAP, font=F, fill='white', anchor='mm', stroke_width=2, stroke_fill=(70, 40, 25, 255)); sh.save(f'{tmp}/cap.png')
V = 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.4'; enc = '-c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -movflags +faststart -r 24 -c:a aac -b:a 160k -shortest'.split()
base = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{tmp}/%04d.png']; au = ['-i', f'{tmp}/a.wav'] if EV else ['-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono']
subprocess.run(base+au+['-vf', V]+enc+[f'{DST}/{NAME}_clean.mp4'], check=True)
def bubble(tx, who, p):   # 말풍선: 먹구는 회색, 뭉게는 연노랑
    f = ImageFont.truetype(FONT, 62); im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); w = d.textlength(tx, font=f)+84; cx = 300 if who == 'c' else 790
    x0 = min(max(cx-w/2, 50), 1030-w); y0, y1 = 480, 592; fill, ink = ((236, 240, 247, 255), (58, 66, 84, 255)) if who == 'c' else ((255, 246, 214, 255), (110, 62, 30, 255))
    def shape(d, c, o=0): d.rounded_rectangle([x0-o, y0-o, x0+w+o, y1+o], 54+o, fill=c); d.polygon([(cx-26-o, y1-6), (cx+26+o, y1-6), (cx+(8 if who == 'c' else -8), y1+44+o*1.5)], fill=c)
    s_ = Image.new('RGBA', im.size); shape(ImageDraw.Draw(s_), (60, 40, 20, 110), 5); im = Image.alpha_composite(im, s_.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(im); shape(d, fill); d.text((x0+w/2, (y0+y1)/2+2), tx, font=f, fill=ink, anchor='mm'); im.save(p)
fc = f'[0]{V}[a];[a][2]overlay[v0]'; ins = ['-i', f'{tmp}/cap.png']
for k, (n_, t, d, w, tx) in enumerate(talk):
    p = f'{tmp}/b{k}.png'; bubble(tx, w, p); ins += ['-i', p]; end = min(max(t+d+.45, t+1.0), talk[k+1][1]-.04 if k+1 < len(talk) else 99); fc += f";[v{k}][{k+3}]overlay=enable='between(t,{t-.04:.2f},{end:.2f})'[v{k+1}]"
if talk: fin(a+music(dur)[:len(a)]*.055)   # 자막 버전에만 배경음악
subprocess.run(base+au+ins+['-filter_complex', fc, '-map', f'[v{len(talk)}]', '-map', '1:a']+enc+[f'{DST}/{NAME}_caption.mp4'], check=True)
