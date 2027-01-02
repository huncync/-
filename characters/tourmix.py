"""tour.py가 그린 캐릭터(투명 배경)를 실사 배경 사진 위에 얹고 눈·초점을 더함. 배경은 tour_bg/<이름>.jpg"""
import os, numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageDraw
from scipy.ndimage import gaussian_filter as GF, distance_transform_edt, maximum_filter
from multiprocessing import Pool
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tour_bg'); G = np.random.default_rng(12); _c = {}
FL = [(G.uniform(0, 1), G.uniform(0, 1), z, G.uniform(0, 6.28), G.uniform(.25, .55)) for z in G.uniform(.3, 1, 260)**1.3]
def snow(t, n, front, dx):   # 내리는 눈의 투명도 그림
    a = np.zeros((1920, 1080), 'f4')
    for x, y, z, ph, f in (FL[:int(34*n)] if front else FL[34:34+int(200*n)]):
        z = z*.55+.75 if front else z*.7; r = 2.2+5*z+(3 if front else 0); px = (x*1300+26*z*np.sin(ph+t*2*np.pi*f)-dx*z*.9) % 1300-110; py = (y*2000+t*(130+210*z)) % 2000-40; R = int(r*1.8)+2; x0, y0 = int(px), int(py)
        xs, ys = slice(max(x0-R, 0), max(min(x0+R, 1080), 0)), slice(max(y0-R, 0), max(min(y0+R, 1920), 0))
        if xs.stop <= xs.start or ys.stop <= ys.start: continue
        yy, xx = np.mgrid[ys, xs]; a[ys, xs] = np.maximum(a[ys, xs], np.clip((r-np.hypot(xx-px, yy-py))/(r*(.9 if front else .6))+.2, 0, 1)*(.45 if front else .4+.4*z))
    return Image.fromarray((a*255).astype('uint8'))
RD = [(G.uniform(0, 1), G.uniform(0, 1), G.uniform(.3, 1)) for _ in range(330)]
def rain(t, front):   # 내리는 빗줄기와 바닥에 튀는 물방울
    im = Image.new('L', (1080, 1920)); d = ImageDraw.Draw(im)
    for x, y, z in (RD[:60] if front else RD[60:]):
        L = (120 if front else 64)*(.6+.6*z); v = (4300 if front else 3200)*(.75+.35*z); py = (y*2300+t*v) % 2300-200; px = (x*1300+t*v*.07) % 1300-110; d.line([(px, py), (px+L*.07, py+L)], fill=int((95 if front else 75)*(.5+.5*z)), width=3 if front else 2)
    if not front:
        q = np.random.default_rng(int(t*12))
        for _ in range(46): x, y = q.uniform(0, 1080), q.uniform(1180, 1900); r = 5+9*(y-1180)/720; d.ellipse([x-r*1.6, y-r*.45, x+r*1.6, y+r*.45], outline=90, width=2)
    return im.filter(ImageFilter.GaussianBlur(1.1))
def back(im, x, y, z):   # 사진 밖(검은 테두리)이 안 보이게 1배보다 넓게는 안 잡음
    z = max(z, 1); W, H = im.size; w = H*9/16; cx, cy = W/2+x*w, H/2-y*w; return im.transform((1080, 1920), Image.EXTENT, (cx-w/2/z, cy-H/2/z, cx+w/2/z, cy+H/2/z), Image.BICUBIC)
def one(a):
    import tour, importlib; ep, src, out, k, i = a; D = importlib.import_module(f'tour{ep:02d}'); t = k/24; n = tour.scene_at(D, i/24); s = D.SC[n]; f = s['bg']
    if f not in _c: b = Image.open(f'{BG}/{f}.jpg').convert('RGB'); _c[f] = b
    x, y, z = tour.window(s, t); b = back(_c[f], x, y, z)
    b = b.filter(ImageFilter.GaussianBlur(s.get('blur', 1.2)+3.4*(z-1)))
    fg = Image.open(f'{src}/{i:04d}.png').convert('RGBA'); p = np.asarray(fg).astype('f4'); al = p[..., 3:]/255; m = tuple(np.asarray(s.get('tint', (1, 1, 1)), 'f4')*255)
    p = p.copy(); sh = (p[..., :3].mean(2) < 7) & (p[..., 3] < 250); rows = np.where(p[..., 3].max(1) > 3)[0]; r1 = rows[-1] if len(rows) else len(p)-1   # 바닥 그림자: 전체로 깔린 어두움은 빼고 끝은 서서히
    e0 = p[max(r1-3, 0), :, 3]; e0 = e0[e0 > 0]; b0 = float(np.median(e0)) if len(e0) and r1 < len(p)-2 or len(e0) else 0; H_ = len(p); fd = np.clip((r1-np.arange(H_))/(.07*H_), 0, 1)[:, None]
    p[..., 3] = np.where(sh, np.clip(p[..., 3]-.75*b0, 0, None)*255/(255-b0)*fd*1.15, p[..., 3]).clip(0, 255); al = p[..., 3:]/255
    cols = np.where(al[..., 0].max(0) > .012)[0]; W0 = p.shape[1]
    if len(cols):   # 그린 영역의 좌우 끝도 네모 자국이 안 남게 서서히
        c0, c1 = cols[0], cols[-1]; X = np.arange(W0); fx = np.ones(W0, 'f4')
        if c0 > 1: fx = np.minimum(fx, np.clip((X-c0)/(.11*W0), 0, 1))
        if c1 < W0-2: fx = np.minimum(fx, np.clip((c1-X)/(.11*W0), 0, 1))
        fx = fx*fx*(3-2*fx); p[..., 3] = np.where(sh, p[..., 3]*fx, p[..., 3])
    A = p[..., 3]/255; hard = A > .97; hard &= p[..., :3].mean(2) > 6; dist = distance_transform_edt(~hard)
    far = (sh & (dist > 2.2)) | ((A < .004) & (dist > 2.2)); fw = GF(far.astype('f4'), 3); S_ = np.where(fw > 1e-4, GF(A*far, 3)/(fw+1e-6), 0)   # 바닥 그림자만의 어두움
    hf = hard.astype('f4'); N, D_ = GF(p[..., :3]*hf[..., None], (2, 2, 0)), GF(hf, 2); near = N/(D_[..., None]+1e-6)
    band = ~hard & (dist < 7) & (D_ > .0005); lum = p[..., :3].mean(2); dark = band & (lum < .8*near.mean(2)) & (maximum_filter(np.where(far, A, 0), 11) < .3); H1 = np.clip((A-S_)/(1-S_+1e-4), 0, 1)   # 털끝: 털 몫(옆 털 색) + 그림자 몫(검정)으로 나눠 검은 점 제거
    T = H1+S_*(1-H1); col = near*(H1/(T+1e-6))[..., None]; p[..., :3][dark] = col[dark]; p[..., 3][dark] = T[dark]*255; al = p[..., 3:]/255
    q = np.concatenate([p[..., :3]*al, p[..., 3:]], -1); up = lambda k: np.stack([np.asarray(Image.fromarray(q[..., j]).resize((1080, 1920), k)) for j in range(4)], -1).clip(0, 255)
    lo, hi = up(Image.BILINEAR), up(Image.BICUBIC); w = np.clip((lo[..., 3:]-245)/9, 0, 1); q = lo*(1-w)+hi*w   # 털끝에 검은 점이 생기지 않게 가장자리는 부드럽게
    sn = s.get('snow', 0); W_ = Image.new('RGB', (1080, 1920), (248, 250, 255))
    if sn: b = Image.composite(W_, b, snow(t, sn, False, x*1080))
    rn = s.get('rain', 0); WR = Image.new('RGB', (1080, 1920), (225, 234, 245))
    if rn: b = Image.composite(WR, b, rain(t, False))
    o = np.asarray(b).astype('f4')*(1-q[..., 3:]/255)+q[..., :3]*np.asarray(s.get('tint', (1, 1, 1)), 'f4'); o = Image.fromarray(o.clip(0, 255).round().astype('uint8'))
    if sn: o = Image.composite(W_, o, snow(t+3, sn, True, x*1080*1.3))
    if rn: o = Image.composite(WR, o, rain(t+5, True))
    o.save(f'{out}/{k:04d}.png', compress_level=1)
def run(D, ep, src, out, seq):
    with Pool(4) as p: p.map(one, [(ep, src, out, k, i) for k, i in enumerate(seq)], 4)
    return {}
