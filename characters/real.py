"""실사 배경 합성: 이미 그린 프레임에서 캐릭터·소품과 그 그림자만 떼어 사진 같은 배경에 얹는다.
배경은 real_bg/<화>.jpg 한 장이고, 클로즈업은 카메라 위치에 맞춰 같은 사진을 잘라 쓴다. 투명도는 matte.py 참고."""
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter as G
A = lambda p, m='RGB': np.asarray(Image.open(p).convert(m)).astype('f4')/255
lin, enc = lambda x: np.clip(x, 0, None)**2.2, lambda x: np.clip(x, 0, 1)**(1/2.2)
def rs(x, w, h): return np.stack([np.asarray(Image.fromarray(x[..., k].astype('f4')).resize((w, h), 3)) for k in range(x.shape[2])], -1)
class Comp:
    def __init__(s, plate, bg, tint=(1, 1, 1), gain=1.0, shade=1.0, curve=True, size=(1080, 1920)):
        s.B = lin(A(plate)); s.bg = lin(np.asarray(bg.convert('RGB').resize(size, 3)).astype('f4')/255); s.k = np.array(tint, 'f4')*gain; s.sh = shade; s.cv = curve; s.W, s.H = size
    def __call__(s, full, a):   # full: 배경까지 채운 원래 프레임(0~1), a: 같은 크기 투명도
        I = lin(full); a = np.clip((a-.03)/.94, 0, 1); hard = (a > .96).astype('f4')   # 털끝 색은 안쪽 털에서 가져와 옛 배경색이 묻지 않게
        C, W = 0, 0
        for sg, k in ((1.2, 1), (3, .05), (8, .002)): C = C+k*G(I*hard[..., None], (sg, sg, 0)); W = W+k*G(hard, sg)
        a = a[..., None]; F = np.where(hard[..., None] > 0, I, a*C/(W[..., None]+1e-7))
        w = (1-a[..., 0])**3+1e-4; r = (I.mean(2)+.004)/(s.B.mean(2)+.004); r = np.clip(r, .25, 1.0); r = G(r*w, 2.2)/G(w, 2.2)   # 캐릭터가 소파에 드리운 그림자
        r = np.where(r > .97, 1, r/.97)**s.sh
        al = a[..., 0]; H = len(al); n = H/1137; q = lambda dy, sx, sy: np.roll(G(al, (sy*n, sx*n)), int(dy*n), 0)   # 앉은 자리 접촉 그림자
        c = np.clip(q(10, 14, 7), 0, 1)*.55; d = np.clip(q(26, 34, 22), 0, 1)*.4; r = r*(1-c)*(1-d)
        F, a, r = rs(F, s.W, s.H), np.clip(rs(a, s.W, s.H), 0, 1), rs(r[..., None], s.W, s.H)
        o = enc(F/np.maximum(a, 1e-4))
        if s.cv: o = np.interp(o, *XY); g = o @ np.array([.299, .587, .114]); o = g[..., None]+(o-g[..., None])*1.1   # 원래 영상의 색 보정을 캐릭터에만
        s.a = a[..., 0]; return Image.fromarray((enc(s.bg*r*(1-a)+lin(np.clip(o, 0, 1))*s.k*a)*255).round().astype('uint8'))
from scipy.interpolate import CubicSpline
_x = np.linspace(0, 1, 256); XY = _x, np.clip(CubicSpline([0, .25, .55, .8, 1], [0, .225, .575, .86, 1], bc_type='natural')(_x), 0, 1)
CAMS = dict(wide=((0, -8.3, 1.95), (0, 0, 1.38), 85), cat=((-.42, -8.3, 1.75), (-.5, 0, 1.52), 138), two=((.06, -8.3, 1.8), (.06, 0, 1.5), 112))
# 편마다 캐릭터에 입히는 빛: 색(r,g,b), 밝기, 그림자 세기
_d, _n = dict(tint=(1.02, 1, .96), gain=.84), dict(tint=(1.1, .98, .8), gain=.62)
LOOK = {**{e: _d for e in (1, 2, 3, 4, 5, 8, 9)}, 6: dict(tint=(.98, .97, .98), gain=.6), 7: dict(tint=(.93, .99, 1.1), gain=.68), 10: _n}
def crop(im, name, y=-.55):   # 넓은 화면 사진 -> 클로즈업 화면(앉은 자리 기준으로 맞춤)
    if name == 'wide': return im
    def cam(n):
        l, t, f = (np.array(v, float) for v in CAMS[n]); d = t-l; d /= np.linalg.norm(d); r = np.cross(d, (0, 0, 1)); r /= np.linalg.norm(r); return l, d, r, np.cross(r, d), f/36
    W, H = im.size; l, d, r, u, f = cam(name); L, D, R_, U, F = cam('wide'); S, T = [], []
    for x, z in ((0, 0), (1080, 0), (1080, 1920), (0, 1920)):
        v = d+r*((x-540)/1920/f)-u*((z-960)/1920/f); p = l+v*(y-l[1])/v[1]-L; k = p @ D; S.append((x, z)); T.append((W/2+p @ R_/k*F*H, H/2-p @ U/k*F*H))
    xs = [p for p, _ in T]; dx = max(0, 2-min(xs))-max(0, max(xs)-W+2); T = [(p+dx, q) for p, q in T]   # 사진 밖(검은 띠)이 나오지 않게 옆으로만 밀기
    A_ = []; [A_.extend([[x, z, 1, 0, 0, 0, -p*x, -p*z], [0, 0, 0, x, z, 1, -q*x, -q*z]]) for (x, z), (p, q) in zip(S, T)]
    o = im.convert('RGB').transform((1080, 1920), Image.PERSPECTIVE, np.linalg.solve(np.array(A_), np.array(T).ravel()), Image.BICUBIC)
    b = o.filter(ImageFilter.GaussianBlur(5)); m = np.clip((.84*1920-np.arange(1920))/150, 0, 1); return Image.composite(b, o, Image.fromarray(np.repeat((m*255).astype('uint8')[:, None], 1080, 1)))   # 뒤쪽은 초점이 살짝 나가게
def full(bgfull, z, off):   # 잘린 프레임을 전체 크기로
    o = bgfull.copy(); h = len(z); m = np.ones(h, 'f4'); m[:12] = np.linspace(0, 1, 12)
    if off+h < len(o)-8: m[-12:] = np.linspace(1, 0, 12)
    m = m[:, None, None]; o[off:off+h] = o[off:off+h]*(1-m)+z*m; return o
