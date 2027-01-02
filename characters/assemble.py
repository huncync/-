"""렌더링한 프레임 + 효과음 + 자막 -> 릴스용 mp4 두 버전.
사용법: python assemble.py <화> <프레임폴더> <출력폴더> <글꼴.ttf>   (ffmpeg, pillow, scipy 필요)
"""
import sys, os, subprocess, tempfile, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import importlib, episodes, couple, sitcom, story
from acts import ACT
LOVE = sys.argv[1].startswith('love')  # love1 = 먹구·뭉게 1화
ep, SRC, DST, FONT = int(sys.argv[1].replace('love', '')), sys.argv[2], sys.argv[3], sys.argv[4]
SIT = LOVE and ep > 2; frames = sitcom.frames if SIT else couple.frames if LOVE else episodes.frames
CAP = story.EP[ep]['title'] if SIT else {1: '5분만 눈 붙인다던 애', 2: '알람 끄는 법', 3: '2027년엔 진짜 다이어트', 4: '"나 배 안 고파"라던 애', 5: '카메라 켜달라고 하면'}[ep] if not LOVE else {1: '웃으라 해도 안 웃는 남친', 2: '안 삐졌다는 여친 푸는 법'}[ep]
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
def auto_ev():   # 3~10화: 연기 지시에서 효과음을 뽑음
    o = []
    for t, d, *_ in ACT[ep]['p']:
        if t == 0: continue
        if d.get('joy', 0) >= .8: o += [(t+.05, tink(1318)), (t+.17, tink(1760)*.8)]
        if d.get('sad', 0) == 1: o.append((t+.05, boing(300)*.6))
        if (d.get('yaw', 0) >= 30 if ep < 11 else d.get('yaw', 0) <= -30): o.append((t, whoosh(.22)*.7))
        if d.get('chew', 0): o += [(t+.05, munch()), (t+.24, munch()*.7)]
        if d.get('reach', 0): o.append((t, squish()*.6))
        if d.get('doze', 0) == 1: o += [(t+.45, snore()*.55), (t+3.6, snore()*.4)]
    for t, d, *_ in ACT[ep]['c']:
        if t and .4 < d.get('lid', 1) <= .7: o.append((t, pop(520)*.6))
        if d.get('smile', 0): o += [(t+.1, tink(1318)*.7), (t+.32, tink(1760)*.7)]
        if d.get('blush', 0) >= 1.2: o.append((t, boing(330)*.6))
    return o+{4: [(11.3, slide_in()), (12.25, pop(360)*.7)], 5: [(12.9, slide_in()), (13.9, pop(360)*.7)], 10: [(12.0, pop(480)), (12.15, tink(2093)*.7)]}.get(ep, [])
snore = lambda: (lambda t: flt(np.sign(np.sin(2*np.pi*46*t))*.5+g.normal(size=len(t))*.3, 420)*np.sin(np.pi*t/.75)**2*.35)(T(.75))
TOUR = importlib.import_module(f'tour{ep:02d}') if LOVE and os.environ.get('TOUR') else None   # TOUR=1: 걸어 다니며 장소가 바뀌는 판(tour.py)
crunch = lambda: (lambda t: flt(g.normal(size=len(t))*(g.random(len(t)) > .55), (900, 5200), 'band')*np.sin(np.pi*t/.15)**.7*.42)(T(.15))
tap = lambda: (lambda t: (np.sin(2*np.pi*150*t)*.5+flt(g.normal(size=len(t)), (300, 1500), 'band')*.5)*env(t, .003, .02)*.5)(T(.09))
TEV = {1: [(3.85, beep()*.6), (4.7, beep()*.6), (5.55, beep()*.6), (5.53, squish()), (6.43, shutter()), (9.75, tink(1318)*.7), (10.0, tink(1760)*.7), (10.72, boing(520, .25)*.8)], 2: [(2.6, whoosh(.22)*.7), (5.98, tink(1318)), (6.1, tink(1760)*.8), (11.3, boing(300)*.8), (14.3, tink(1318)*.7), (14.55, tink(1760)*.7)]}   # 걷는 판 1·2화 효과음
EV = TOUR.ev(crunch, tap, whoosh)+(auto_ev() if SIT else TEV[ep]) if TOUR else auto_ev() if SIT else {1: [], 2: [(0, ring(2.42)), (2.62, pop()), (4.42, flt(ring(1.5), 520)*2.6+np.sin(2*np.pi*70*T(1.5))*.12), (5.88, squish()), (6.3, tink(1318))],
      3: [(1.32, munch())]+[(1.7+.345*i, munch()*.7) for i in range(5)]+[(2.95, whoosh()), (3.32, pop()), (4.1, boing(260)), (5.0, whoosh(.3)*.6), (5.85, tink())],
      4: [(.8, boing(420, .25)*.6), (2.05, whoosh()), (2.38, pop(360)), (3.15, boing(240)), (4.5, slide())]+[(4.8+.33*i, munch()*.7) for i in range(5)]+[(5.45, tink())],
      5: [(1.75, slide()), (2.25, snore()), (2.45, boing(520, .25)), (3.05, snore()*.7), (3.3, whoosh()), (3.62, pop(500)), (4.2, tink())]}[ep] if not LOVE else {1: [(.3, beep()), (1.15, beep()), (2.0, beep()), (1.98, squish()), (2.88, shutter()), (3.46, boing(300)), (5.0, tink(1318)*.7), (5.25, tink(1760)*.7), (5.96, boing(520, .25)*.9)], 2: [(2.58, whoosh(.2)*.6), (3.3, whoosh(.22)*.7), (4.25, slide_in()), (5.4, pop(360)*.7), (5.98, tink(1318)), (6.1, tink(1760)*.8), (11.3, boing(300)*.8), (14.3, tink(1318)*.7), (14.55, tink(1760)*.7)]}[ep]
if TOUR and getattr(TOUR, 'SFX', 0):
    KIT = dict(shutter=shutter, tink=lambda: tink(1318), tink2=lambda: tink(1760)*.8, pop=pop, boing=lambda: boing(300)*.8, boing2=lambda: boing(520, .25)*.9, munch=munch, whoosh=whoosh, squish=squish, beep=beep, slide=slide, ding=lambda: tink(2093)*1.3)
    EV = EV+[(t, KIT[k]()*(v[0] if v else 1)) for t, k, *v in TOUR.SFX]
if TOUR and getattr(TOUR, 'RAIN', 0): EV = EV+[(a, (flt(g.normal(size=len(T(b-a))), (700, 6000), 'band')*.05+flt(g.normal(size=len(T(b-a))), 500)*.05)*np.minimum(1, np.minimum(T(b-a)/.15, (b-a-T(b-a))/.15))) for a, b in TOUR.RAIN]
if TOUR: import tour; frames = lambda e: tour.frames(TOUR)
seq = frames(ep) if ep > 1 or LOVE else list(range(10, 140))
tmp = tempfile.mkdtemp()
MT = os.environ.get('REAL')   # REAL=<투명도폴더>: 배경을 실사(real_bg/<화>.jpg)로 바꿈
SNOW = (ep == 7 and LOVE) if MT else SIT and os.path.exists(f'{SRC}/plateA_wide.png'); SUB = {}; PL = {}   # 7화: 배경에 박힌 멈춘 눈을 지우고 내리는 눈으로 바꿈
def unsnow(o, c):
    from scipy import ndimage as nd
    if c not in PL: PL[c] = [np.asarray(Image.open(f'{SRC}/plate{t}_{c}.png').convert('RGB')).astype(float) for t in 'AB']
    A, B = PL[c]; m = nd.binary_opening(np.abs(o-A).max(2) > 13, iterations=2); m = nd.binary_fill_holes(nd.binary_closing(m, iterations=4, border_value=0)); lb, n = nd.label(m); sz = np.bincount(lb.ravel()); sz[0] = 0; m = sz[lb] > 1500
    m = np.clip(nd.gaussian_filter(m.astype(float), 1.2), 0, 1); o = o+(B-A)*(1-m)[..., None]
    return o.clip(0, 255), Image.fromarray((m*255).astype('uint8')).resize((1080, 1920), 3)
SG = np.random.default_rng(12); FL = [(SG.uniform(0, 1), SG.uniform(0, 1), z, SG.uniform(0, 6.28), SG.uniform(.25, .55)) for z in SG.uniform(.35, 1, 150)**1.3]
def snowfall(im, sub, t, c):
    a = np.zeros((1920, 1080)); k = 1.45 if c != 'wide' else 1
    for x, y, z, ph, f in FL:
        r = (3+6.5*z)*k; px = (x*1240-80+26*z*np.sin(ph+t*2*np.pi*f)+t*14*z) % 1240-80; py = (y*2000+t*(110+190*z)*k) % 2000-40; R_ = int(r*1.8)+2; x0, y0 = int(px), int(py); xs, ys = slice(max(x0-R_, 0), max(min(x0+R_, 1080), 0)), slice(max(y0-R_, 0), max(min(y0+R_, 1920), 0))
        if xs.stop <= xs.start or ys.stop <= ys.start: continue
        yy, xx = np.mgrid[ys, xs]; a[ys, xs] = np.maximum(a[ys, xs], np.clip((r-np.hypot(xx-px, yy-py))/(r*.55)+.3, 0, 1)*(.5+.42*z))
    a *= 1-np.asarray(sub)/255.; im = np.asarray(im).astype(float); return Image.fromarray((im*(1-a[..., None])+np.array([252, 253, 255.])*a[..., None]).round().astype('uint8'))
RV = os.environ.get('REVOICE')   # REVOICE=<폴더>: 그 폴더의 영상은 그대로 두고 소리만 새로 입힘 (몇 초면 끝남)
if RV: pics = {}; SNOW = False
elif TOUR: import tourmix; pics = tourmix.run(TOUR, ep, SRC, tmp, seq); SNOW = False
elif ep == 1 and not LOVE: pics = {i: f'{SRC}/{i:04d}.png' for i in seq}
elif MT:   # 실사 배경
    import real; pics = {}; BG = {}; bgp = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'real_bg', f'{ep:02d}.jpg')).convert('RGB')
    gm = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'real_bg', '07_glass.png')
    for i in sorted(set(seq)):
        c = story.cam(ep, i/24) if SIT else 'wide'; z = real.A(f'{SRC}/{i:04d}.png'); h = len(z)
        if c not in BG:
            p = f'{MT}/plate_{c}.png'; B = real.A(p); o0 = round(len(B)*(.24 if c == 'wide' and ep != 10 else .2)); off = min(range(o0-6, o0+7), key=lambda o: np.abs(B[o:o+h][:40]-z[:40]).mean() if o+h <= len(B) else 9); print('겹침 오차', c, off, len(B)-off-h, round(float(np.abs(B[off:off+40]-z[:40]).mean())*255, 2))
            BG[c] = B, off, real.Comp(p, real.crop(bgp, c), curve=SIT, **real.LOOK.get(ep, {})), 255-np.asarray(real.crop(Image.open(gm).convert('RGB').resize(bgp.size), c).resize((1080, 1920)).convert('L')).astype(float) if SNOW else None
        B, off, cp, gl = BG[c]; a_ = np.zeros(B.shape[:2], 'f4'); a_[off:off+h] = real.A(f'{MT}/{i:04d}.png', 'RGBA')[..., 3]
        pics[i] = f'{tmp}/c{i:04d}.png'; cp(real.full(B, z, off), a_).save(pics[i], compress_level=1)
        if SNOW: SUB[i] = Image.fromarray(np.maximum(cp.a*255, gl).clip(0, 255).astype('uint8'))
elif SIT:   # 화면(컷)마다 배경이 따로 있음
    load = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float); pics = {}; BG = {}
    for i in sorted(set(seq)):
        c = story.cam(ep, i/24); z = load(f'{SRC}/{i:04d}.png'); h = len(z)
        if c not in BG:
            bg = load(f'{SRC}/bg_{c}.png'); o0 = round(len(bg)*(.24 if c == 'wide' and ep != 10 else .2)); off = min(range(o0-6, o0+7), key=lambda o: np.abs(bg[o:o+h][:40]-z[:40]).mean() if o+h <= len(bg) else 1e9)
            m = np.ones(h); m[:24] = np.linspace(0, 1, 24); m[-24:] = np.linspace(1, 0, 24) if off+h < len(bg)-8 else 1; BG[c] = bg, off, m[:, None, None]; print('겹침 오차', c, off, len(bg)-off-h, round(np.abs(bg[off:off+40]-z[:40]).mean(), 2))
        bg, off, m = BG[c]; o = bg.copy(); o[off:off+h] = o[off:off+h]*(1-m)+z*m
        if SNOW: o, SUB[i] = unsnow(o, c)
        pics[i] = f'{tmp}/c{i:04d}.png'; Image.fromarray(o.round().astype('uint8')).resize((1080, 1920), 3).save(pics[i], compress_level=1)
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
    for n, t0 in zip((1, 2, 3) if TOUR else (3, 2, 1), (.3, 1.15, 2.0)):   # 걷는 판은 뭉게가 하나, 둘, 셋을 셈
        u = (t-t0)/.8
        if 0 <= u < 1: k = 1.25-.25*min(u*5, 1); d.text((w/2, h*.302), str(n), font=ImageFont.truetype(FONT, int(76*k)), fill=(255, 255, 255, int(255*min(1, (1-u)*4))), anchor='mm', stroke_width=3, stroke_fill=(60, 40, 30, int(200*min(1, (1-u)*4))))
    im = Image.alpha_composite(im.convert('RGBA'), o); fl = max(0, 1-abs(t-2.93)/.05) if t < 2.93 else max(0, 1-(t-2.93)/.3)
    return Image.blend(im, Image.new('RGBA', im.size, 'white'), .95*fl).convert('RGB')
for k, i in enumerate([] if RV else seq):
    if TOUR and ep == 1: (viewfinder(Image.open(f'{tmp}/{k:04d}.png').convert('RGB'), k/24-3.55).save(f'{tmp}/{k:04d}.png', compress_level=1) if 3.55 <= k/24 < 6.85 else None)
    elif TOUR: pass
    elif LOVE and ep == 1: viewfinder(Image.open(pics[i]).convert('RGB'), k/24).convert('RGB').save(f'{tmp}/{k:04d}.png')
    elif SNOW: snowfall(Image.open(pics[i]), SUB[i], k/24, story.cam(ep, i/24)).save(f'{tmp}/{k:04d}.png', compress_level=1)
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
talk = [x[:5] for x in story.EP[ep]['talk']] if SIT else [x[:5] for x in story.TALK1] if TOUR and ep == 1 else couple.TALK.get(ep, []) if LOVE else []; vd = os.environ.get('VOICEDIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), f'voice{ep:02d}'); v = np.zeros(len(a))
MUTE = os.environ.get('VOICE') == 'none'; NAME += '_novoice' if MUTE else ''   # VOICE=none: 목소리만 뺀 판(캡컷 등에서 음성을 입힐 때)
for n, t, d, w, tx in ([] if MUTE else talk): x = wavfile.read(f'{vd}/{n}.wav')[1]/32768.; i = int(t*SR); rms = np.sqrt((x[np.abs(x) > .03]**2).mean()); v[i:i+len(x)] += x*.17/rms
fin = lambda x: wavfile.write(f'{tmp}/a.wav', SR, (np.tanh(x*1.1)*.8*32767).astype('int16'))
n = int(dur*SR); a = a[:n]*(.5 if talk else 1)+v[:n]; fin(a)
F = ImageFont.truetype(FONT, 78); xy = (540, 400); sh = Image.new('RGBA', (1080, 1920)); dk = (40, 20, 10, 205)
if talk or TOUR: xy = (540, 330)
ImageDraw.Draw(sh).text((540, xy[1]+4), CAP, font=F, fill=dk, anchor='mm', stroke_width=6, stroke_fill=dk); sh = sh.filter(ImageFilter.GaussianBlur(6))
ImageDraw.Draw(sh).text(xy, CAP, font=F, fill='white', anchor='mm', stroke_width=2, stroke_fill=(70, 40, 25, 255)); sh.save(f'{tmp}/cap.png')
V = 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.4'+(",curves=all='0/0 .25/.225 .55/.575 .8/.86 1/1',eq=saturation=1.1" if SIT and not MT and not TOUR else ''); enc = '-c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -movflags +faststart -r 24 -c:a aac -b:a 160k -shortest'.split()
base = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{tmp}/%04d.png']; au = ['-i', f'{tmp}/a.wav'] if EV else ['-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono']
revoice = lambda k: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{RV}/{NAME}_walk_{k}.mp4', '-i', f'{tmp}/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', f'{DST}/{NAME}_{k}.mp4'], check=True)
if RV: revoice('clean')
else: subprocess.run(base+au+['-vf', V]+enc+[f'{DST}/{NAME}_clean.mp4'], check=True)
def bubble(tx, who, p, close=False):   # 말풍선: 먹구는 회색, 뭉게는 연노랑
    f = ImageFont.truetype(FONT, 62); im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); w = d.textlength(tx, font=f)+84; cx = 540 if close else (TOUR.SIDE[who] if TOUR else 300 if who == 'c' else 790)
    x0 = min(max(cx-w/2, 50), 1030-w); y0, y1 = 480, 592; fill, ink = ((236, 240, 247, 255), (58, 66, 84, 255)) if who == 'c' else ((255, 246, 214, 255), (110, 62, 30, 255))
    def shape(d, c, o=0): d.rounded_rectangle([x0-o, y0-o, x0+w+o, y1+o], 54+o, fill=c); d.polygon([(cx-26-o, y1-6), (cx+26+o, y1-6), (cx+(8 if who == 'c' else -8), y1+44+o*1.5)], fill=c)
    s_ = Image.new('RGBA', im.size); shape(ImageDraw.Draw(s_), (60, 40, 20, 110), 5); im = Image.alpha_composite(im, s_.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(im); shape(d, fill); d.text((x0+w/2, (y0+y1)/2+2), tx, font=f, fill=ink, anchor='mm'); im.save(p)
fc = f'[0]{V}[a];[a][2]overlay[v0]'; ins = ['-i', f'{tmp}/cap.png']
nv = 0
for k, (n_, t, d, w, tx) in enumerate(talk):
    if not tx: continue
    end = min(max(t+d+.45, t+1.0), talk[k+1][1]-.04 if k+1 < len(talk) else 99)
    cuts = [t-.04]+([c['t'] for c in TOUR.SC if t+.05 < c['t'] < end-.05] if TOUR else [])+[end]   # 말하는 도중 장면이 바뀌면 말풍선도 새 위치로
    for j, (u0, u1) in enumerate(zip(cuts, cuts[1:])):
        m = TOUR.SC[tour.scene_at(TOUR, max(u0, t)+.01)].get('mid') if TOUR else 0
        p = f'{tmp}/b{k}_{j}.png'; bubble(tx, w, p, bool(m in (1, w)) or bool(SIT and not TOUR and story.cam(ep, t) == 'cat' and w == 'c')); ins += ['-i', p]
        fc += f";[v{nv}][{nv+3}]overlay=enable='gte(t,{u0:.3f})*lt(t,{u1:.3f})'[v{nv+1}]"; nv += 1
if talk or TOUR: fin(a+music(dur)[:len(a)]*.055)   # 자막 버전에만 배경음악
if RV: revoice('caption'); sys.exit()
subprocess.run(base+au+ins+['-filter_complex', fc, '-map', f'[v{nv}]', '-map', '1:a']+enc+[f'{DST}/{NAME}_caption.mp4'], check=True)
