# R21 디자인판: 챕터 바 · 흐린 배경 · 장면별 색 · 화면 전환 · 자막 팝 · 비교 카드 · 카톡 순서 등장 · 효과음
import json, os, sys, subprocess, wave, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
FONT = os.environ.get('FONT', '/tmp/claude-0/s/882268951603/scratchpad/fonts/samanco/BinggraeSamanco%s.ttf')
T = json.load(open('t.json')); SP = 1.1; FPS = 30; W, H = 1080, 1920; PW, PH = 1188, 668
TOTAL = T['total']; NF = int(round(TOTAL*FPS)); ST = T['ST']; TX = [c[1] for c in T['chunks']]
P = np.memmap('plate.yuv', np.uint8, 'r').reshape(-1, PH*3//2, PW); NS = len(P)
CUT = []; t = 0
for a, b in T['clips']: CUT.append(t/SP); t += b - a
CUT.append(t/SP)
BY, BH = 612, 608                     # 영상 띠
GOLD = (255, 205, 84); WHITE = (255, 255, 255)
CH = [('6개월', 13.61), ('계절', 25.42), ('1년', 37.48), ('구별법', 51.09), ('보낼 말', 62.67)]; OUTRO = 80.64
KEY = {3, 6, 14, 17, 28, 37, 43, 47, 52, 57, 60, 64, 70, 78, 81, 92, 97, 102}   # 금색 강조
BIG = {3: 1.22, 15: 1.42, 41: 1.42}                                        # 크게
# ── 글자 · 카드 그림 ──
def font(s, b=False): return ImageFont.truetype(FONT % ('-Bold' if b else ''), int(s))
def sprite(txt, size, col=WHITE, bold=False, shadow=True):
    f = font(size, bold); x0, y0, x1, y1 = f.getbbox(txt); m = 26; asc, desc = f.getmetrics()
    w, h = x1 - x0 + 2*m, asc + desc + 2*m; im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if shadow:
        s = Image.new('L', (w, h), 0); ImageDraw.Draw(s).text((m-x0, m+4), txt, font=f, fill=200)
        s = cv2.GaussianBlur(np.array(s), (0, 0), 8); im.putalpha(Image.fromarray(s))
    d = Image.new('RGBA', (w, h), col + (0,)); ImageDraw.Draw(d).text((m-x0, m), txt, font=f, fill=col + (255,))
    return np.array(Image.alpha_composite(im, d))
def rrect(w, h, r, fill, line=None, lw=3):
    k = 3; im = Image.new('RGBA', (w*k, h*k), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((lw, lw, w*k-lw-1, h*k-lw-1), r*k, fill=fill, outline=line, width=lw*k if line else 0)
    return im.resize((w, h), Image.LANCZOS)
def put(im, txt, xy, size, col, bold=False, anchor='mm'): ImageDraw.Draw(im).text(xy, txt, font=font(size, bold), fill=col, anchor=anchor)
def card(top, bot, on, col):
    w, h = 440, 222; im = rrect(w, h, 26, (18, 18, 22, 225), col + (255,) if on else (255, 255, 255, 70))
    lines = top.split('\n'); ys = [74] if len(lines) == 1 else [46, 102]
    for l, y in zip(lines, ys): put(im, l, (w//2, y), 66 if len(lines) == 1 else 54, WHITE + (255,))
    if on: put(im, bot, (w//2, 171), 51, col + (255,), True)
    return np.array(im)
def row(a, b, on, col):
    w, h = 890, 104; im = rrect(w, h, 24, (18, 18, 22, 225), col + (255,) if on else (255, 255, 255, 70))
    put(im, a, (36, 52), 57, WHITE + (255,), anchor='lm')
    if on: put(im, b, (w-36, 52), 57, col + (255,), True, anchor='rm')
    return np.array(im)
def bubble(txt, me):
    f = font(62); w = int(f.getlength(txt)) + 80; h = 104
    im = rrect(w, h, 28, (254, 229, 0, 255) if me else (255, 255, 255, 255)); put(im, txt, (w//2, h//2), 62, (24, 24, 24, 255)); return np.array(im)
def chip(txt):
    f = font(66); w = int(f.getlength(txt)) + 140; im = rrect(w, 108, 54, (18, 18, 22, 225), (120, 180, 255, 255))
    d = ImageDraw.Draw(im); d.line((40, 55, 56, 71, 86, 37), fill=(120, 180, 255, 255), width=8, joint='curve'); put(im, txt, (106, 54), 66, WHITE + (255,), anchor='lm'); return np.array(im)
def thought(txt, strike):
    f = font(70); w = int(f.getlength(txt)) + 100; im = rrect(w, 116, 58, (18, 18, 22, 225), (255, 255, 255, 90) if strike else GOLD + (255,))
    put(im, txt, (w//2, 58), 70, (255, 255, 255, 120) if strike else GOLD + (255,)); return np.array(im)
BLUE = (143, 190, 255)
# 자막: 따옴표 모양 맞추기
q = False; SUB = []
for i, x in enumerate(TX):
    o = ''
    for c in x:
        if c == '"': o += '”' if q else '“'; q = not q
        else: o += c
    SUB.append(sprite(o, 150*BIG.get(i, 1), GOLD if i in KEY or i in BIG else WHITE, i in KEY or i in BIG))
TITLE = [sprite('헤어지고 1년,', 124), sprite('남자 머릿속', 124)]
# 아래 칸 그림: (그림, x중심, y중심, 시작, 끝)
SX, SY = 540, 1508; G = []
cx = 170
for tx, s in (('일', 16.67), ('운동', 17.37), ('약속', 18.08)):
    c = chip(tx); G.append((c, cx + c.shape[1]//2, SY, s, 21.9)); cx += c.shape[1] + 26
shift = (1080 - (cx - 26 + 170))//2; G = [(c, x+shift, y, a, b) for c, x, y, a, b in G]
G += [(thought('보고 싶다', False), SX, SY, 39.79, 40.58), (thought('보고 싶다', True), SX, SY, 40.58, 41.27), (thought('그때 나는 왜 그랬지', False), SX, SY, 41.27, 47.9)]
STRIKE = (40.58, 41.27, 300)
A1, B1 = '“잘 지내?”', '지금 외로운 겁니다'; A2, B2 = '“그때 내가 이래서\n미안했어.”', '1년 동안 생각한 겁니다'
G += [(card(A1, B1, False, BLUE), 270, 1528, 53.85, 56.06), (card(A1, B1, True, BLUE), 270, 1528, 56.06, 62.6),
      (card(A2, B2, False, GOLD), 726, 1528, 57.30, 60.82), (card(A2, B2, True, GOLD), 726, 1528, 60.82, 62.6)]
b1, b2, b3 = bubble('잘 지내?', False), bubble('응, 잘 지내.', True), bubble('무슨 일 있어?', True)
G += [(b1, 60+b1.shape[1]//2, 1466, 63.09, 71.95), (b2, 940-b2.shape[1]//2, 1500, 67.30, 71.95), (b3, 940-b3.shape[1]//2, 1614, 68.24, 71.95)]
G += [(row('안부만 돌아오면', '더 답하지 않아도 됩니다', False, BLUE), 495, 1470, 72.03, 73.21), (row('안부만 돌아오면', '더 답하지 않아도 됩니다', True, BLUE), 495, 1470, 73.21, 80.6),
      (row('그때 얘기를 꺼내면', '천천히 정하십시오', False, GOLD), 495, 1586, 74.97, 76.42), (row('그때 얘기를 꺼내면', '천천히 정하십시오', True, GOLD), 495, 1586, 76.42, 80.6)]
G += [(sprite('히즈모션', 84, GOLD, True), 540, 1478, 87.97, 99), (sprite('@mszexc', 52), 540, 1560, 88.1, 99)]
NOPOP = {i for i, g in enumerate(G) if any(abs(h[4]-g[3]) < .01 and h[1:3] == g[1:3] for h in G)}   # 같은 자리에서 바뀌는 카드
def over(dst, sp, cx, cy, sc=1.0, al=1.0):
    if al <= 0: return
    if abs(sc-1) > .004: sp = cv2.resize(sp, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_LINEAR)
    h, w = sp.shape[:2]; x, y = int(round(cx-w/2)), int(round(cy-h/2)); x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+w), min(H, y+h)
    if x1 <= x0 or y1 <= y0: return
    s = sp[y0-y:y1-y, x0-x:x1-x]; a = s[..., 3:4].astype(np.float32)*(al/255); r = dst[y0:y1, x0:x1]
    r[:] = (r*(1-a) + s[..., 2::-1]*a + .5).astype(np.uint8)
def pop(dt, over_=1.07):   # 0.17초 동안 튀어나오기
    n = dt*FPS
    return (1, 1) if n >= 5 else ([(.80, .35), (.96, .8), (over_, 1), (1.03, 1), (1.01, 1)][int(max(0, n))])
# ── 색 (장면마다) : 대비, 채도, 색 곱(B,G,R), 검정 들어올림
LOOK = {'hook': (1.06, .98, (1.03, 1.0, 1.0), 2, 1.08), '6개월': (1.08, .68, (1.15, 1.02, .91), 4, 1.32), '계절': (1.02, 1.10, (.86, 1.0, 1.09), 8, 1.26),
        '1년': (1.14, .30, (1.04, 1.0, .99), 2, 1.16), '구별법': (1.06, .95, (1.04, 1.0, .99), 2, 1.12), '보낼 말': (1.05, 1.0, (.97, 1.0, 1.03), 3, 1.12), 'out': (1.05, .98, (.98, 1.0, 1.02), 3, 1.12)}
SEG = [('hook', 0)] + CH + [('out', OUTRO)]
def look(t):
    i = max(j for j, s in enumerate(SEG) if t >= s[1]); return LOOK[SEG[i][0]], SEG[i][0]
def grade(x, L):
    c, s, m, up, ex = L; x = 255*(x.astype(np.float32)/255)**(1/ex); g = (x @ np.array([.114, .587, .299], np.float32))[..., None]
    x = (g + (x-g)*s)*np.array(m, np.float32); return np.clip((x-70)*c + 70 + up, 0, 255)
yy, xx = np.mgrid[0:BH, 0:W].astype(np.float32); VIG = (1 - .24*np.clip(((xx/W-.5)**2*3.2 + (yy/BH-.5)**2*2.0), 0, 1))[..., None]
rng = np.random.default_rng(7); NOI = [rng.normal(0, 1.3, (H//2, W//2)).astype(np.float32) for _ in range(6)]
NOI = [(np.clip(n, 0, 30).repeat(2, 0).repeat(2, 1).astype(np.uint8), np.clip(-n, 0, 30).repeat(2, 0).repeat(2, 1).astype(np.uint8)) for n in NOI]
NOI = [(cv2.merge([a]*3), cv2.merge([b]*3)) for a, b in NOI]
DUST = rng.random((26, 5))
TR = {13.61: 'whip', 25.42: 'leak', 37.48: 'glitch', 51.09: 'whip', 62.67: 'whip', 80.64: 'leak'}
HITS = [1.45, 3.48]; SHAKE = [(3.48, .30, 13), (38.49, .25, 8)]
def leak(t0, t):
    d = (t-t0+.18)/.75
    if not 0 < d < 1: return None
    x = np.linspace(-.3, 1.3, 270, dtype=np.float32); y = np.linspace(0, 1, 480, dtype=np.float32)[:, None]
    v = np.exp(-((x + .25*y - 1.7*d + .35)/.46)**2)*np.sin(np.pi*d); return v[..., None]*np.array([60, 140, 255], np.float32)*.58
def frame(k):
    t = k/FPS; n = min(NS-1, int(k*SP + 1e-6)); im = cv2.cvtColor(np.asarray(P[n]), cv2.COLOR_YUV2BGR_I420)
    # 카메라: 조각마다 번갈아 아주 조금(최대 6%) · 위쪽 기준이라 머리가 더 잘리지 않음
    ci = max(i for i, c in enumerate(CUT) if t >= c-1e-6) if t < CUT[-1] else len(CUT)-2
    a, b = CUT[ci], CUT[ci+1]; z = 1 + (.035 if ci % 2 else 0) + .022*min(1, max(0, (t-a)/max(1.2, b-a)))
    if any(0 <= t-h < .2 for h in HITS): z += .03*(1-(t-[h for h in HITS if 0 <= t-h < .2][0])/.2)
    cw, ch = PW/z, PH/z; ox, oy = (PW-cw)/2, 0.0
    for s, d, amp in SHAKE:
        if 0 <= t-s < d: e = 1-(t-s)/d; ox += amp*e*np.sin((t-s)*95); oy += abs(amp*.6*e*np.cos((t-s)*80))
    ox = min(max(ox, 0), PW-cw); oy = min(max(oy, 0), PH-ch)
    M = np.array([[cw/W, 0, ox], [0, ch/BH, oy]], np.float32)
    v = cv2.warpAffine(im, M, (W, BH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    L, name = look(t); v = grade(v, L)*VIG
    lk = None
    for s, kind in TR.items():
        d = (t-s)*FPS
        if kind == 'whip' and -4 <= d < 5:
            e = (1-abs(d+.0)/5); kx = int(8 + 190*e) | 1; v = cv2.blur(v, (kx, 1)); v = cv2.warpAffine(v, np.float32([[1, 0, -(d+4 if d < 0 else d-5)*46], [0, 1, 0]]), (W, BH), borderMode=cv2.BORDER_REFLECT) + 26*e
        if kind == 'glitch' and -2 <= d < 7:
            e = int(16*(1-abs(d)/7)); v = np.dstack([np.roll(v[..., 0], e, 1), v[..., 1], np.roll(v[..., 2], -e, 1)])
            r2 = np.random.default_rng(k)
            for _ in range(3): y0 = r2.integers(0, BH-50); hh = r2.integers(8, 46); v[y0:y0+hh] = np.roll(v[y0:y0+hh], int(r2.integers(-70, 70)), 1)
        if kind == 'leak': lk = leak(s, t) if leak(s, t) is not None else lk
    v = np.clip(v, 0, 255).astype(np.uint8)
    # 배경: 같은 장면을 크게 흐리게 · 어둡게
    sm = cv2.resize(v, (96, 54), interpolation=cv2.INTER_AREA)[:, 33:63]; bg = cv2.GaussianBlur(cv2.resize(sm, (108, 192), interpolation=cv2.INTER_LINEAR), (0, 0), 9)
    bg = cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC); f = cv2.convertScaleAbs(bg, alpha=.46, beta=6)
    f[BY:BY+BH] = v
    if name == '계절':   # 떠다니는 빛 알갱이
        for x, y, s, r, p in DUST:
            X = int(((x + .012*(t-25)*(s+.4)*3) % 1)*W); Y = int(BY + ((y - .018*(t-25)*(r+.5)*2) % 1)*BH); al = .16 + .18*np.sin(t*2+p*6)
            R = int(4 + 12*r); y0, y1, x0, x1 = max(BY, Y-R*2), min(BY+BH, Y+R*2), max(0, X-R*2), min(W, X+R*2)
            if y1 > y0 and x1 > x0:
                gy, gx = np.mgrid[y0:y1, x0:x1]; q_ = np.exp(-((gx-X)**2+(gy-Y)**2)/(R*R*.7))[..., None]*max(0, al); f[y0:y1, x0:x1] = np.clip(f[y0:y1, x0:x1] + q_*np.array([150, 215, 255]), 0, 255)
    if lk is not None: f = cv2.add(f, cv2.resize(lk, (W, H)).clip(0, 255).astype(np.uint8))
    p_, m_ = NOI[k % 6]; f = cv2.subtract(cv2.add(f, p_), m_)
    # 챕터 바
    x0, gap, ww = 90, 14, (900-4*14)/5; E = [c[1] for c in CH] + [OUTRO]
    for i, (nm, s) in enumerate(CH):
        x = int(x0 + i*(ww+gap)); fr = min(1, max(0, (t-s)/(E[i+1]-s))); on = s <= t < E[i+1]
        r = f[262:272, x:int(x+ww)]; r[:] = (r*.55 + 255*.22).astype(np.uint8)
        if fr > 0: f[262:272, x:x+max(1, int(ww*fr))] = GOLD[::-1]
        over(f, LAB[i][1 if on else 0], x+ww/2, 306, 1, 1 if on else .7)
    # 제목 (첫 0.2초에 자리 잡음 · 첫 화면부터 보임)
    e = max(0, 1-t/.2)
    over(f, TITLE[0], 540, 418 - 14*e); over(f, TITLE[1], 540, 541 + 14*e)
    # 자막
    i = max(j for j, s in enumerate(ST) if t >= s-1e-6); sc, al = pop(t-ST[i], 1.16 if i in BIG else 1.06) if i else (1, 1)
    over(f, SUB[i], 540, 1330 if i in BIG else 1318, sc, al)
    # 0일 → 365일 세기
    if t < 1.78:
        d = min(365, int(365*min(1, t/1.40)**1.6)); hit = t >= 1.40; sc = 1 + (.14*max(0, 1-(t-1.40)/.2) if hit else 0); al = min(1, (1.78-t)/.12)
        over(f, sprite(f'{d}일', 150, GOLD if hit else WHITE, True), 540, SY, sc, al)
    for j, (sp, x, y, s, e_) in enumerate(G):
        if s <= t < e_:
            sc, al = (1, 1) if j in NOPOP and t-s > .1 else (1.05, 1) if j in NOPOP else pop(t-s); over(f, sp, x, y, sc, al*min(1, (e_-t)/.12 if (j not in ENDSWAP) else 1))
    s, e_, hw = STRIKE
    if s <= t < e_: L_ = int(hw*min(1, (t-s)/.18)); cv2.line(f, (SX-hw//2, SY+2), (SX-hw//2+L_, SY+2), (90, 90, 255), 8, cv2.LINE_AA)
    # 충격 번쩍임
    for h in HITS + [37.48]:
        if 0 <= t-h < .16: q_ = 1-(t-h)/.16; f[BY:BY+BH] = cv2.addWeighted(f[BY:BY+BH], 1, np.full((BH, W, 3), 255, np.uint8), .34*q_, 0)
    return f
LAB = [(sprite(n, 48), sprite(n, 50, GOLD, True)) for n, _ in CH]
ENDSWAP = {i for i, g in enumerate(G) if any(abs(h[3]-g[4]) < .01 and h[1:3] == g[1:3] for h in G)}
def render(a, b, out):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '10M', '-bufsize', '20M',
        '-pix_fmt', 'yuv420p', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        ts = [float(x) for x in sys.argv[3:]]; ims = [cv2.resize(frame(int(round(x*30))), (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack((ims[i:i+6] + [np.zeros_like(ims[0])]*6)[:6]) for i in range(0, len(ims), 6)]), [1, 88])
    else: render(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
