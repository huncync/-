# R13 디자인판 (싸운 다음 날, 남자가 하는 말) · 챕터 바 · 흐린 배경 · 장면별 색 · 화면 전환 · 자막 팝 · 비교 카드 · 카톡 순서 등장 · 효과음
import json, os, sys, subprocess, wave, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
FONT = os.environ.get('FONT', '/tmp/claude-0/s/882268951603/scratchpad/fonts/samanco/BinggraeSamanco%s.ttf')
T = json.load(open('t.json')); SP = 1.0; FPS = 30; W, H = 1080, 1920; PW, PH = 1188, 668
TOTAL = T['total']; NF = int(round(TOTAL*FPS)); ST = T['ST']; TX = T['TX']
def at(x, n=0): return ST[[i for i, q in enumerate(TX) if q.startswith(x)][n]]
P = np.memmap('plate.yuv', np.uint8, 'r').reshape(-1, PH*3//2, PW); NS = len(P)
CUT = T['CLT']
BY, BH = 612, 608                     # 영상 띠
GOLD = (255, 205, 84); WHITE = (255, 255, 255)
CH = [('밥 먹었어', at('첫 번째')), ('피곤했어', at('두 번째')), ('괜찮지', at('세 번째,')), ('남자 입장', at('남자는', 1)), ('한 줄', at('그래서 이'))]; OUTRO = at('남자들은')
KEY = {TX.index(x) for x in ('제일 중요합니다.', '"밥 먹었어?"', '없는 겁니다.', '"내가 좀 심했어"', '"이제 괜찮지?"', '넘어가자는', '방법을 몰라서,', '넘어가지는', '마십시오.', '이따 어제 얘기', '잠깐 하자."', '나머지 절반은', '그래서 제가 합니다.', '팔로우하십시오.')}
BIG = {TX.index('이게 사과입니다.'): 1.1, TX.index('그대로 묻힙니다.'): 1.1}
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
def bubble(txt, me, fs=62):
    f = font(fs); w = int(f.getlength(txt)) + int(fs*1.25); h = int(fs*1.68)
    im = rrect(w, h, 28, (254, 229, 0, 255) if me else (255, 255, 255, 255)); put(im, txt, (w//2, h//2), fs, (24, 24, 24, 255)); return np.array(im)
def chip(txt):
    f = font(66); w = int(f.getlength(txt)) + 140; im = rrect(w, 108, 54, (18, 18, 22, 225), (120, 180, 255, 255))
    d = ImageDraw.Draw(im); d.line((40, 55, 56, 71, 86, 37), fill=(120, 180, 255, 255), width=8, joint='curve'); put(im, txt, (106, 54), 66, WHITE + (255,), anchor='lm'); return np.array(im)
def thought(txt, strike):
    f = font(70); w = int(f.getlength(txt)) + 100; im = rrect(w, 116, 58, (18, 18, 22, 225), (255, 255, 255, 90) if strike else GOLD + (255,))
    put(im, txt, (w//2, 58), 70, (255, 255, 255, 120) if strike else GOLD + (255,)); return np.array(im)
BLUE = (143, 190, 255)
def mean(txt, col=GOLD, tag='진짜 뜻'):   # 번역 카드: 색 꼬리표 + 뜻
    f = font(66, True); tw = 196; w = tw + int(f.getlength(txt)) + 70; h = 112; im = rrect(w, h, 26, (18, 18, 22, 235), col + (255,))
    t_ = rrect(tw-14, h-28, 16, col + (255,)); im.alpha_composite(t_, (14, 14)); put(im, tag, (14+(tw-14)//2, h//2), 46, (20, 20, 24, 255), True)
    put(im, txt, (tw+24, h//2), 66, col + (255,), True, anchor='lm'); return np.array(im)
def circ(n, on):
    im = rrect(150, 150, 75, GOLD + (255,) if on else (18, 18, 22, 215), GOLD + (255,) if on else (255, 255, 255, 110)); put(im, str(n), (75, 76), 92, (20, 20, 24, 255) if on else (255, 255, 255, 150), True); return np.array(im)
def half(on):   # 사과의 절반 / 나머지 절반
    w, h = 900, 120; im = rrect(w, h, 60, (18, 18, 22, 225), (255, 255, 255, 90)); put(im, '돌려 말한 사과', (w//4+8, h//2), 52, (255, 255, 255, 190))
    if on:
        g_ = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g_.paste(rrect(w, h, 60, GOLD + (255,)).crop((w//2, 0, w, h)), (w//2, 0)); im.alpha_composite(g_); put(im, '나머지 절반', (w*3//4-8, h//2), 56, (20, 20, 24, 255), True)
    else: ImageDraw.Draw(im).line((w//2, 22, w//2, h-22), fill=(255, 255, 255, 90), width=3); put(im, '?', (w*3//4-8, h//2), 66, (255, 255, 255, 150), True)
    return np.array(im)
# 자막: 따옴표 모양 맞추기
q = False; SUB = []
for i, x in enumerate(TX):
    o = ''
    for c in x:
        if c == '"': o += '”' if q else '“'; q = not q
        else: o += c
    fs = 150*BIG.get(i, 1); fs = min(fs, fs*990/max(1, font(fs, i in KEY or i in BIG).getlength(o)))
    SUB.append(sprite(o, fs, GOLD if i in KEY or i in BIG else WHITE, i in KEY or i in BIG))
TITLE = [sprite('싸운 다음 날,', 124), sprite('남자가 하는 말', 124)]
# 아래 칸 그림: (그림, x중심, y중심, 시작, 끝)
SX, SY = 540, 1508; G = []; LINES = []; RED = (255, 96, 96)
def add(sp, x, y, a, b): G.append((sp, x, y, a, b))
def left(sp, x=60): return x + sp.shape[1]//2
def right(sp, x=1000): return x - sp.shape[1]//2
# 첫마디: "미안해"를 쓰다가 지움 → 대신 이 세 마디
m0 = at('"미안해"'); m1 = at('이런 말을'); m2 = at('이거 모르고'); b0 = bubble('미안해', True, 84)
add(b0, SX, SY, m0, m1); LINES.append((SX-b0.shape[1]//2+34, SX+b0.shape[1]//2-34, SY+2, m0+.42, m1))
bs = [bubble(x, False, 60) for x in ('밥 먹었어?', '좀 피곤했어', '이제 괜찮지?')]; tot = sum(b.shape[1] for b in bs) + 2*22; x = (1080-tot)//2
for i, b in enumerate(bs): add(b, x+b.shape[1]//2, SY, m1+.02+.22*i, m2); x += b.shape[1] + 22
q0, q1 = at('같은 싸움을'), at('또 합니다'); c0 = at('세 번째가')
add(thought('같은 싸움', True), 330, SY, q0, c0-.05); add(thought('또 같은 싸움', False), 720, SY, q1, c0-.05); c1 = at('제일 중요')
for i in (0, 1): add(circ(i+1, False), 340+200*i, SY, c0-.02, CH[0][1]-.05)
add(circ(3, False), 740, SY, c0-.02, c1); add(circ(3, True), 740, SY, c1, CH[0][1]-.05)
# 1 · 2 · 3: 그의 말 → 진짜 뜻
def pair(q_, a, txt, b, e_, col=GOLD):
    s_ = bubble(q_, False); add(s_, left(s_, 90), 1470, a, e_); c = mean(txt, col); add(c, SX, 1590, b, e_)
pair('밥 먹었어?', at('"밥 먹었어?"'), '말 걸고 싶은데 할 말이 없다', at('할 문장이'), CH[1][1]-.05)
pair('어제는 내가 좀 피곤했어', at('"어제는'), '내가 좀 심했어', at('"내가 좀 심했어"'), CH[2][1]-.05)
y0_ = at('여기서'); pair('이제 괜찮지?', at('"이제 괜찮지?"'), '이제 그만 넘어가자', at('이제 그만'), CH[3][1]-.05)
o_ = bubble('응', True); add(o_, right(o_, 960), 1470, y0_+.42, CH[3][1]-.05)
c = mean('어제 얘기는 그대로 끝', RED, '그러면'); G = [g for g in G]; k = [i for i, g in enumerate(G) if abs(g[3]-at('이제 그만')) < .01][0]
z = at('어제 얘기는'); G[k] = G[k][:4] + (z,); add(c, SX, 1590, z, CH[3][1]-.05)
# 남자 입장: 사과를 안 한다(지움) → 방법을 모른다 → 똑 똑 똑
p0 = at('사과를 안'); p1 = at('방법을'); p2 = at('문을'); th = thought('사과를 안 한다', True)
add(thought('사과를 안 한다', False), SX, SY, p0, at('아니라')); add(th, SX, SY, at('아니라'), p1); LINES.append((SX-190, SX+190, SY+2, at('아니라'), p1))
add(thought('방법을 모른다', False), SX, SY, p1, p2); KNOCK = [p2+.30+.24*i for i in range(3)]
for i, k_ in enumerate(KNOCK): add(sprite('똑', 150, GOLD, True), 330+210*i, SY-6, k_, CH[4][1]-.05)
# 한 줄: 받아 주되 / 넘어가지는 말 것 → 카톡 → 나머지 절반
a1 = at('받아 주되'); a2 = at('넘어가지는'); a3 = at('"어, 밥'); c = chip('받아 주기'); add(c, left(c, 90), SY, a1, a3-.05)
n_ = thought('넘어가기', True); add(n_, right(n_, 990), SY, a2, a3-.05); LINES.append((990-n_.shape[1]+44, 990-44, SY+2, at('마십시오'), a3-.05))
g0 = at('그러면,'); g1 = at('하려던'); b1, b2, b3 = bubble('밥 먹었어?', False), bubble('어, 밥 먹었어.', True), bubble('이따 어제 얘기 잠깐 하자.', True)
add(b1, left(b1), 1462, a3, g1-.05); add(b2, right(b2, 1020), 1502, a3+.18, g1-.05); add(b3, right(b3, 1020), 1616, at('이따 어제'), g1-.05)
add(np.array(mean('저장해 두십시오', GOLD, '이 한 줄')), SX, 1152, at('잠깐 하자')+.2, g1-.05)
h1 = at('나머지'); add(half(False), SX, SY, g1, h1); add(half(True), SX, SY, h1, OUTRO-.05)
f0 = at('싸운 뒤'); f1 = at('팔로우'); c = mean('싸운 뒤 연락을 끊는 이유', GOLD, '다음 번역'); add(c, SX, SY, f0, f1-.02)
G += [(sprite('히즈모션', 84, GOLD, True), 540, 1478, f1+.1, 99), (sprite('@mszexc', 52), 540, 1560, f1+.25, 99)]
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
LOOK = {'hook': (1.06, .98, (1.03, 1.0, 1.0), 3, 1.42), '밥 먹었어': (1.04, 1.02, (.93, 1.0, 1.05), 4, 1.42), '피곤했어': (1.06, .72, (1.10, 1.01, .95), 4, 1.42),
        '괜찮지': (1.12, .62, (1.0, .99, 1.02), 2, 1.40), '남자 입장': (1.08, .45, (1.06, 1.0, .97), 3, 1.42), '한 줄': (1.04, 1.02, (.95, 1.0, 1.04), 4, 1.42), 'out': (1.05, .98, (.98, 1.0, 1.02), 3, 1.42)}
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
TR = {CH[0][1]: 'whip', CH[1][1]: 'whip', CH[2][1]: 'glitch', CH[3][1]: 'leak', CH[4][1]: 'whip', OUTRO: 'leak'}
HITS = [at('이게 사과'), at('그대로 묻힙')]; SHAKE = [(HITS[0], .30, 13), (HITS[1], .30, 13)] + [(k, .12, 7) for k in KNOCK]; GL = CH[2][1]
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
    if t < m0:   # 입력 중 …
        al = min(1, (m0-t)/.08); over(f, DOT, SX, SY, 1, al)
        for i_ in range(3): cv2.circle(f, (SX-44+44*i_, int(SY - 12*max(0, np.sin(t*9-i_*.9)))), 12, (24, 24, 24), -1, cv2.LINE_AA)
    for j, (sp, x, y, s, e_) in enumerate(G):
        if s <= t < e_:
            sc, al = (1, 1) if j in NOPOP and t-s > .1 else (1.05, 1) if j in NOPOP else pop(t-s); over(f, sp, x, y, sc, al*min(1, (e_-t)/.12 if (j not in ENDSWAP) else 1))
    for x0_, x1_, y_, s, e_ in LINES:
        if s <= t < e_: cv2.line(f, (x0_, y_), (int(x0_ + (x1_-x0_)*min(1, (t-s)/.18)), y_), (70, 70, 255), 9, cv2.LINE_AA)
    # 충격 번쩍임
    for h in HITS + [GL]:
        if 0 <= t-h < .16: q_ = 1-(t-h)/.16; f[BY:BY+BH] = cv2.addWeighted(f[BY:BY+BH], 1, np.full((BH, W, 3), 255, np.uint8), .34*q_, 0)
    return f
LAB = [(sprite(n, 48), sprite(n, 50, GOLD, True)) for n, _ in CH]
DOT = np.array(rrect(220, 141, 38, (254, 229, 0, 255)))
ENDSWAP = {i for i, g in enumerate(G) if any(abs(h[3]-g[4]) < .01 and h[1:3] == g[1:3] for h in G)}
def render(a, b, out):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '18M', '-bufsize', '36M',
        '-pix_fmt', 'yuv420p', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        ts = [float(x) for x in sys.argv[3:]]; ims = [cv2.resize(frame(int(round(x*30))), (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack((ims[i:i+6] + [np.zeros_like(ims[0])]*6)[:6]) for i in range(0, len(ims), 6)]), [1, 88])
    else: render(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
