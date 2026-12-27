"""꾸벅이(곰) · 볼록이(햄스터) 3D 캐릭터 생성/렌더링.
사용법: python make_characters.py <bear|hamster|duo> <출력.png> [가로픽셀] [샘플수]
필요: pip install bpy numpy scipy scikit-image
"""
import sys, math, numpy as np, bpy
from mathutils import Vector
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree

LIDS = []  # 애니메이션용: (오브젝트, 눈 중심, 위쪽 방향)
rng = np.random.default_rng(7)
C = lambda h: np.array([((int(h[i:i+2], 16)/255+.055)/1.055)**2.4 for i in (0, 2, 4)])
V = lambda *a: np.array(a, float)

# ---------- 형태 (부드럽게 합친 거리함수) ----------
def rot(ax, ay, az):
    cx, sx, cy, sy, cz, sz = [f(math.radians(a)) for a in (ax, ay, az) for f in (math.cos, math.sin)]
    return (np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]) @ np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
            @ np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]))

def ell(p, c, r, R=None):
    q = p - V(*c)
    if R is not None: q = q @ R
    r = V(*r); k0 = np.linalg.norm(q/r, axis=1); k1 = np.linalg.norm(q/r**2, axis=1) + 1e-9
    return k0*(k0-1)/k1

def smin(a, b, k):
    h = np.clip(.5+.5*(b-a)/k, 0, 1)
    return b*(1-h)+a*h-k*h*(1-h)

def build(parts):
    def f(p):
        d = None
        for c, r, R, k in parts:
            e = ell(p, c, r, R)
            d = e if d is None else (smin(d, e, k) if k > 0 else -smin(-d, e, -k))
        return d
    return f

def mirror(c, r, R=(0,0,0), k=.08):
    return [((s*c[0], c[1], c[2]), r, rot(R[0], s*R[1], s*R[2]), k) for s in (1, -1)]

def grad(f, p, e=2e-3):
    g = np.stack([f(p+e*np.eye(3)[i])-f(p-e*np.eye(3)[i]) for i in range(3)], 1)
    return g/(np.linalg.norm(g, axis=1, keepdims=True)+1e-9)

def cast(f, o, d, n=90):
    p = np.array(o, float).reshape(-1, 3).copy(); d = np.broadcast_to(np.array(d, float), p.shape)
    for _ in range(n): p += d*f(p)[:, None]*.8
    return p

mask = lambda p, c, r, soft=.25: np.clip((1-np.linalg.norm((p-V(*c))/V(*r), axis=1))/soft+.5, 0, 1)
mask2 = lambda p, c, r, s=.25: np.maximum(mask(p, c, r, s), mask(p, (-c[0], c[1], c[2]), r, s))
mix = lambda a, b, t: a*(1-t[:, None])+b*t[:, None]

# ---------- Blender 도우미 ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def mat(name, col=None, rough=.6, attr=None, hair=False, emit=0, coat=0, bump=0, sheen=0, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear()
    out = N.new('ShaderNodeOutputMaterial')
    if hair:
        b = N.new('ShaderNodeBsdfHairPrincipled'); b.parametrization = 'COLOR'
        b.inputs['Roughness'].default_value = .42; b.inputs['Radial Roughness'].default_value = .65
        b.inputs['Random Roughness'].default_value = .2; ci = b.inputs['Color']
    else:
        b = N.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = rough
        b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .03
        b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.08, .03, .02)
        ci = b.inputs['Base Color']
        if emit:
            b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
        if bump:
            n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump; n.inputs['Detail'].default_value = 6
            t = N.new('ShaderNodeTexCoord'); nt.links.new(t.outputs['Object'], n.inputs['Vector'])
            u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .5; u.inputs['Distance'].default_value = .02
            nt.links.new(n.outputs[0], u.inputs['Height']); nt.links.new(u.outputs[0], b.inputs['Normal'])
    if attr:
        a = N.new('ShaderNodeAttribute'); a.attribute_name = attr; nt.links.new(a.outputs['Color'], ci)
    else: ci.default_value = (*col, 1)
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    return m

def add(ob, m, parent=None):
    S.collection.objects.link(ob); ob.data.materials.append(m)
    if parent: ob.parent = parent
    return ob

def mesh(name, v, f, m, parent=None, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(), [], np.asarray(f).tolist())
    me.shade_smooth()
    if col is not None:
        a = me.attributes.new('col', 'FLOAT_COLOR', 'POINT')
        a.data.foreach_set('color', np.c_[col, np.ones(len(col))].astype('f').ravel())
    return add(bpy.data.objects.new(name, me), m, parent)

def ball(c, r, m, parent=None, R=None, seg=48):
    u, w = np.meshgrid(np.linspace(0, 2*np.pi, seg, False), np.linspace(0, np.pi, seg//2+1))
    p = np.stack([np.sin(w)*np.cos(u), np.sin(w)*np.sin(u), np.cos(w)], -1).reshape(-1, 3)*V(*r)
    if R is not None: p = p @ R.T
    n = seg; f = [(i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n) for i in range(seg//2) for j in range(n)]
    return mesh('ball', p+V(*c), f, m, parent)

def tube(pts, r, m, parent=None):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    s = cu.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u = True; s.order_u = 3
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    return add(bpy.data.objects.new('t', cu), m, parent)

def fur(root, nrm, col, length, m, parent=None, comb=(0, .15, -1), droop=.55, frizz=.16, rad=.0026, clump=.45, npt=6):
    n = len(root); g = np.broadcast_to(V(*comb), root.shape)
    tan = g-(g*nrm).sum(1, keepdims=True)*nrm
    wav = np.stack([np.sin(root @ V(7, 3, 5)+i*2)+np.sin(root @ V(-4, 9, 6)+i) for i in range(3)], 1)*.12
    d0 = nrm+tan*droop*.45+wav+rng.normal(0, frizz, (n, 3)); d0 /= np.linalg.norm(d0, axis=1, keepdims=True)
    L = (length*rng.uniform(.65, 1.15, n))[:, None]
    t = np.linspace(0, 1, npt)[None, :, None]
    P = root[:, None]+d0[:, None]*L[:, None]*t+(tan*droop*.6+rng.normal(0, frizz*.7, (n, 3)))[:, None]*L[:, None]*t**2
    # 털끝이 조금씩 뭉치는 인형털 느낌
    ci = rng.choice(n, max(n//45, 1), False); _, k = cKDTree(root[ci]).query(root)
    P += (P[ci[k]]-P)*(clump*t**1.5)*rng.uniform(.3, 1, n)[:, None, None]
    h = bpy.data.hair_curves.new('fur'); h.add_curves([npt]*n)
    h.attributes['position'].data.foreach_set('vector', P.astype('f').ravel())
    a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT')
    a.data.foreach_set('value', np.tile(rad*np.linspace(1, .25, npt), n).astype('f'))
    c = np.clip(col*rng.uniform(.86, 1.1, (n, 1)), 0, .985)
    h.attributes.new('col', 'FLOAT_COLOR', 'CURVE').data.foreach_set('color', np.c_[c, np.ones(n)].astype('f').ravel())
    return add(bpy.data.objects.new('fur', h), m, parent)

HAIR = mat('hair', attr='col', hair=True); SKIN = mat('skin', attr='col', rough=.9)
EYE = mat('eye', C('140b08'), .04, coat=1); GLINT = mat('glint', V(1, 1, 1), emit=2.2)
MOUTH = mat('mouth', C('3a1f18'), .7)

def character(parts, style, n, box, parent, bare=None, step=.022):
    f = build(parts); lo, hi = V(*box[0]), V(*box[1])
    ax = [np.arange(lo[i], hi[i], step) for i in range(3)]
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); v = f(G.reshape(-1, 3)).reshape(G.shape[:3])
    vs, fs, _, _ = marching_cubes(v, 0, spacing=(step,)*3); vs = vs+lo
    mesh('body', vs, fs[:, ::-1], SKIN, parent, style(vs)[0])
    tri = vs[fs]; ar = np.linalg.norm(np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]), axis=1)
    k = rng.choice(len(fs), n, p=ar/ar.sum()); a, b = rng.random((2, n)); q = a+b > 1; a[q], b[q] = 1-a[q], 1-b[q]
    p = tri[k, 0]+(tri[k, 1]-tri[k, 0])*a[:, None]+(tri[k, 2]-tri[k, 0])*b[:, None]
    col, L = style(p); keep = L > .004
    if bare: keep &= ~bare(p)
    p, col, L = p[keep], col[keep], L[keep]
    fur(p, grad(f, p), col, L, HAIR, parent)
    return f

def eye(f, x, z, r, parent, lid=0, lidcol=None, tilt=0, look=(0, 0)):
    s = cast(f, [[x, -3, z]], [0, 1, 0]); nr = grad(f, s)[0]; c = s[0]-nr*r*.42
    ball(c, (r, r, r*1.06), EYE, parent)
    for dx, dz, k in ((-.34, .42, .2), (.3, -.32, .09)):
        d = V(dx+nr[0]*.8+look[0], -.86, dz+look[1]); d /= np.linalg.norm(d); ball(c+d*r*.97, (r*k,)*3, GLINT, parent, seg=20)
    if lid: eyelid(c, r, x, parent, lid, lidcol, tilt)
    return c

def eyelid(c, r, x, parent, lid, lidcol, tilt=0):
    """졸린 눈꺼풀: 눈보다 살짝 큰 껍질의 윗부분만 사용"""
    up = rot(0, tilt*np.sign(x), 0) @ V(0, .28, 1); up /= np.linalg.norm(up)
    u = rng.normal(size=(60000, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    u = u[(u @ up > lid) & (u[:, 1] < .35)]
    o = [fur(c+u*r*1.1, u, np.tile(lidcol, (len(u), 1)), np.full(len(u), .026), HAIR, parent, droop=.7, clump=.2)]
    R1 = Vector((0, 0, 1)).rotation_difference(Vector(up)); th = np.linspace(0, math.acos(lid), 14); ph = np.linspace(0, 2*np.pi, 48, False)
    T, H = np.meshgrid(th, ph, indexing='ij')
    P = np.stack([np.sin(T)*np.cos(H), np.sin(T)*np.sin(H), np.cos(T)], -1).reshape(-1, 3) @ np.array(R1.to_matrix()).T
    F = [(i*48+j, (i+1)*48+j, (i+1)*48+(j+1) % 48, i*48+(j+1) % 48) for i in range(13) for j in range(48)]
    o.append(mesh('lid', c+P*r*1.1, F, SKIN, parent, np.tile(lidcol*.8, (len(P), 1))))
    rim = P[-48:]; rim = rim[rim[:, 1] < .2]; rim = rim[np.argsort(rim[:, 0])]
    o.append(tube(c+rim*r*1.12, .011, MOUTH, parent))
    LIDS.extend((q, c, up) for q in o)

def front_curve(f, pts, r, m, parent, off=.012):
    p = cast(f, [[x, -3, z] for x, z in pts], [0, 1, 0]); tube(p+grad(f, p)*off, r, m, parent)

def empty(name):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); return e

# ---------- 캐릭터 1 : 꾸벅이 (겨울잠 못 잔 곰) ----------
def split_arms(arms, style, n, box, root):
    for a, sg in zip(arms, (1, -1)):
        k = len(root.children); before = {o.name for o in root.children}
        character([a], style, n, box, root)
        for o in root.children:
            if o.name not in before: o['arm'] = sg

def bear(split=False, mask_on=True):
    root = empty('bear')
    head = [((0, 0, 1.52), (.74, .62, .6), None, .1)]
    head += mirror((.34, -.28, 1.33), (.34, .3, .27), k=.15)
    parts = head + mirror((.53, .02, 2.03), (.215, .13, .215), (0, 18, 0), .07)
    parts += [((0, -.6, 1.33), (.235, .19, .165), None, .08)]
    parts += mirror((.545, -.13, 2.06), (.12, .06, .12), (0, 18, 0), -.05)
    parts += [((0, .05, .62), (.6, .52, .64), None, .1), ((0, -.12, .5), (.48, .46, .42), None, .12)]
    arms = mirror((.52, -.3, .74), (.165, .17, .36), (-38, -20, 0), .06)
    if not split: parts += arms
    parts += mirror((.4, -.62, .23), (.215, .25, .235), (8, 0, 12), .07)
    base, cream, dark, pink = C('96694c'), C('fbe6c8'), C('6b452f'), C('f58f80')
    def style(p):
        c = np.tile(base, (len(p), 1)); L = np.full(len(p), .085)
        c = mix(c, dark, .5*np.clip((p[:, 2]-1.75)*2, 0, 1)*(p[:, 1] > -.5))
        mz = mask(p, (0, -.68, 1.31), (.29, .3, .21)); c = mix(c, cream, mz); L = L*(1-.62*mz)
        be = mask(p, (0, -.55, .62), (.37, .4, .38)); c = mix(c, cream, be)
        ie = mask2(p, (.545, -.12, 2.06), (.13, .13, .13)); c = mix(c, cream, ie*.9); L *= 1-.55*ie
        bl = mask2(p, (.47, -.5, 1.3), (.15, .25, .1), .8); c = mix(c, pink, bl*.5)
        ft = np.zeros(len(p))
        for x, z, r in ((.43, .2, .115), (.33, .37, .043), (.44, .395, .045), (.55, .36, .043)):
            ft = np.maximum(ft, mask2(p, (x, -.88, z), (r, .2, r), .12))
        c = mix(c, C('d98f7c'), ft); L = L*(1-.8*ft)
        ec = np.minimum(np.linalg.norm(p-V(.29, -.55, 1.52), axis=1), np.linalg.norm(p-V(-.29, -.55, 1.52), axis=1))
        L *= np.clip((ec-.08)/.2, .3, 1)
        return c, L
    bx = ((-1.1, -1.15, -.1), (1.1, .85, 2.5)); f = character(parts, style, 420000, bx, root)
    if split: split_arms(arms, style, 50000, bx, root)
    for s in (1, -1): eye(f, s*.29, 1.52, .13, root, lid=.2, lidcol=base*.95, tilt=10)
    s = cast(f, [[0, -3, 1.405]], [0, 1, 0])[0]
    ball(s+V(0, .005, .01), (.085, .055, .058), mat('nose', C('2a1713'), .25, coat=.6), root)
    front_curve(f, [(0, 1.36), (0, 1.33), (0, 1.29)], .011, MOUTH, root, .035)
    front_curve(f, [(-.1, 1.262), (-.06, 1.245), (-.02, 1.262), (0, 1.29), (.02, 1.262), (.06, 1.245), (.1, 1.262)], .011, MOUTH, root, .035)
    if not mask_on: return root
    # 이마에 올려둔 수면안대
    hf = build(head); cen = V(0, 0, 1.52)
    def on(az, el, off):
        d = np.stack([np.sin(az)*np.cos(el), -np.cos(az)*np.cos(el), np.sin(el)], -1).reshape(-1, 3)
        return cast(hf, cen+d*2, -d)+d*np.asarray(off).reshape(-1, 1)
    navy = mat('mask', C('34508a'), .75, sheen=.6, bump=60); trim = mat('trim', C('f3dfae'), .7, bump=90)
    na, ne = 90, 30; a = np.linspace(-1, 1, na); b = np.linspace(-1, 1, ne); A, B = np.meshgrid(a, b, indexing='ij')
    hh = .225*np.sqrt(np.clip(1-np.abs(A)**3.2, 0, 1))*np.where(B < 0, 1-.42*np.exp(-(A/.2)**2), 1-.08*np.exp(-(A/.3)**2))
    e0 = .86; az, el = A*.86, e0-.12*A**2+B*hh
    puff = .075+.055*np.sqrt(np.clip(1-B**2, 0, 1))*np.sqrt(np.clip(1-A**4, 0, 1))
    top = on(az, el, puff); bot = on(az, el, np.full(A.shape, .03)); m = na*ne
    F = [(i*ne+j, (i+1)*ne+j, (i+1)*ne+j+1, i*ne+j+1) for i in range(na-1) for j in range(ne-1)]
    rim = [i*ne for i in range(na)]+[(na-1)*ne+j for j in range(1, ne)]+[i*ne+ne-1 for i in range(na-2, -1, -1)]+[j for j in range(ne-2, 0, -1)]
    F += [tuple(q+m for q in g[::-1]) for g in F]+[(rim[i-1], rim[i], rim[i]+m, rim[i-1]+m) for i in range(len(rim))]
    mesh('mask', np.r_[top, bot], F, navy, root)
    tube(np.r_[top[rim], top[rim[:2]]], .016, trim, root)
    for sg in (1, -1):  # 안대에 수놓은 감은 눈
        u = np.linspace(-1, 1, 11); tube(on(sg*.41+u*.17, .85-.07*(1-u**2), np.full(11, .137)), .012, trim, root)
        for q in (-.7, 0, .7):
            w = np.linspace(0, 1, 3); tube(on(sg*.41+q*(.17+.04*w), .85-.07*(1-q*q)-.055*w, np.full(3, .135)), .009, trim, root)
    az = np.linspace(.78, 2*np.pi-.78, 90); el = .1+.68*np.cos(az)
    q = np.stack([on(az, el+o, np.full(90, .085)) for o in (-.05, .05)], 1).reshape(-1, 3)
    mesh('strap', q, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(89)], navy, root)
    return root

# ---------- 캐릭터 2 : 볼록이 (볼에 다 저장하는 햄스터) ----------
def hamster(split=False):
    root = empty('hamster')
    head = [((0, 0, 1.13), (.62, .54, .5), None, .1)]
    head += mirror((.36, -.22, .94), (.36, .33, .29), k=.12)
    parts = head + mirror((.43, .03, 1.58), (.16, .09, .17), (0, 24, 0), .05)
    parts += mirror((.44, -.07, 1.6), (.095, .05, .1), (0, 24, 0), -.04)
    parts += [((0, -.5, 1.02), (.15, .11, .1), None, .1), ((0, .05, .5), (.6, .53, .52), None, .14)]
    arms = mirror((.24, -.52, .6), (.1, .22, .1), (15, 0, -48), .05)
    if not split: parts += arms
    parts += mirror((.29, -.54, .1), (.125, .2, .09), (0, 0, 14), .04)
    gold, white, pink = C('f3a868'), C('fffaf2'), C('ff8f8c')
    def style(p):
        c = np.tile(gold, (len(p), 1)); L = np.full(len(p), .08)
        w = np.maximum.reduce([mask2(p, (.36, -.42, .88), (.42, .5, .33)), mask(p, (0, -.6, .5), (.52, .6, .62)),
                               mask(p, (0, -.6, 1.2), (.1, .5, .36), .5), mask(p, (0, -.6, 1.0), (.3, .4, .2))])
        c = mix(c, white, w)
        c = mix(c, pink, mask2(p, (.43, -.5, .93), (.17, .3, .12), .9)*.75)
        ie = mask2(p, (.44, -.06, 1.6), (.115, .11, .12)); c = mix(c, pink, ie*.85); L *= 1-.7*ie
        hand = np.maximum(mask2(p, (.11, -.68, .64), (.105, .13, .13), .3), mask2(p, (.3, -.68, .08), (.17, .2, .13), .3))
        c = mix(c, C('f6b3a4'), hand); L = L*(1-.86*hand)
        L *= 1-.6*mask(p, (0, -.6, .98), (.2, .3, .16), .6)
        ec = np.minimum(np.linalg.norm(p-V(.255, -.46, 1.17), axis=1), np.linalg.norm(p-V(-.255, -.46, 1.17), axis=1))
        L *= np.clip((ec-.06)/.18, .3, 1)
        return c, L
    bx = ((-1, -1, -.1), (1, .8, 2)); f = character(parts, style, 380000, bx, root)
    if split: split_arms(arms, style, 26000, bx, root)
    root['eyes'] = [float(v) for s in (1, -1) for v in eye(f, s*.255, 1.17, .118, root)]
    s = cast(f, [[0, -3, 1.065]], [0, 1, 0])[0]
    ball(s+V(0, -.012, 0), (.043, .035, .03), mat('nose2', C('ee7f7c'), .3, coat=.5, sss=.3), root)
    front_curve(f, [(0, 1.035), (0, 1.015), (0, .995)], .008, MOUTH, root, .03)
    front_curve(f, [(-.075, .985), (-.045, .965), (-.015, .975), (0, .995), (.015, .975), (.045, .965), (.075, .985)], .009, MOUTH, root, .03)
    # 해바라기씨
    sd = mat('seed', C('241c1a'), .45); st = mat('stripe', C('efe6d6'), .6); c = V(0, -.75, .7)
    u, t = np.meshgrid(np.linspace(0, 2*np.pi, 40, False), np.linspace(0, 1, 30), indexing='ij')
    r = np.sin(np.pi*t**.8)**.8*(1-.25*t); P = np.stack([.095*r*np.cos(u), .055*r*np.sin(u), .3*(t-.45)], -1)
    idx = lambda i, j: (i % 40)*30+j
    Fs = [(idx(i, j), idx(i+1, j), idx(i+1, j+1), idx(i, j+1)) for i in range(40) for j in range(29)]
    mesh('seed', P.reshape(-1, 3)+c, Fs, sd, root)
    for k in (24, 27, 30, 33, 36): tube(P[k, 3:27]*V(1.02, 1.06, 1)+c, .0065, st, root).name = f'seedline{k}'
    # 귀 옆 해바라기 핀
    hf = build(head); d = V(.56, -.62, .72); d /= np.linalg.norm(d); o = cast(hf, [V(0, 0, 1.13)+d*2], -d)[0]+d*.1
    Q = np.array(Vector((0, 0, 1)).rotation_difference(Vector(d)).to_matrix())
    ye, y2 = mat('petal', C('ffc52e'), .7, bump=50, sheen=.4), mat('petal2', C('f5a81c'), .7, bump=50)
    for ring, (k, m, rr, h) in enumerate(((11, y2, .135, 0), (11, ye, .115, .022))):
        for i in range(k):
            a = 2*math.pi*(i+.5*ring)/k; R = Q @ rot(0, 0, math.degrees(a)) @ rot(0, -14, 0)
            ball(o+Q @ V(rr*math.cos(a), rr*math.sin(a), h), (.08, .036, .016), m, root, R, 20)
    ball(o+d*.03, (.078, .078, .045), mat('core', C('5b3218'), .9, bump=45), root, Q)
    return root

# ---------- 배경 : 밤, 따뜻한 방 ----------
def room():
    wood = mat('wood', C('8a5a38'), .38); nt = wood.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.35, 5, 1)
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3; n.inputs['Detail'].default_value = 8
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*C('5d3820'), 1); r.color_ramp.elements[1].color = (*C('a8744a'), 1)
    r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
    for x, y in ((t.outputs['Object'], mp.inputs[0]), (mp.outputs[0], n.inputs['Vector']), (n.outputs[0], r.inputs[0]), (r.outputs[0], b.inputs['Base Color'])): nt.links.new(x, y)
    q = lambda v, m: mesh('q', v, [(0, 1, 2, 3)], m)
    q([(-9, -9, 0), (9, -9, 0), (9, 5, 0), (-9, 5, 0)], wood)
    wall = mat('wall', C('b79a80'), .9); y = 4.2
    for x0, x1, z0, z1 in ((-9, .35, 0, 9), (3.2, 9, 0, 9), (.35, 3.2, 0, 1.5), (.35, 3.2, 5.6, 9)):
        q([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], wall)
    fr = mat('frame', C('e9dcc8'), .6)
    for c, s in (((1.77, y, 1.5), (1.55, .12, .07)), ((1.77, y, 3.5), (1.45, .06, .04)), ((1.77, y, 3.5), (.04, .06, 2.1)), ((.35, y, 3.5), (.06, .1, 2.1)), ((3.2, y, 3.5), (.06, .1, 2.1))):
        bpy.ops.mesh.primitive_cube_add(size=2, location=c); o = bpy.context.object; o.scale = s; o.data.materials.append(fr)
    q([(-14, 16, -4), (20, 16, -4), (20, 16, 16), (-14, 16, 16)], mat('sky', C('27304f'), emit=.55))
    L = [mat(f'l{i}', C(h), emit=e) for i, (h, e) in enumerate((('ffb45e', 9), ('ffd99a', 8), ('ff8a5a', 6), ('9fc4ff', 5)))]
    g = np.random.default_rng(3)
    for _ in range(60): ball((g.uniform(-1, 12), 14, g.uniform(0, 8.5)*g.random()**.5), (.07,)*3, L[g.integers(4)], seg=12)
    # 커튼
    x = np.linspace(-.55, .65, 120); Y = 3.95+.09*np.sin(x*32)+.03*np.sin(x*71)
    v = np.r_[np.c_[x, Y, np.full(120, .05)], np.c_[x, Y, np.full(120, 6.5)]]
    mesh('curtain', v, [(i, i+1, i+121, i+120) for i in range(119)], mat('cur', C('c98f4c'), .9, sheen=.3))
    # 스탠드 조명
    tb = mat('table', C('7a5038'), .5)
    ball((-1.75, 2.9, 1.75), (.42, .42, .42), mat('lamp', C('ffb765'), emit=7))
    for z, r, h in ((1.2, .8, .06), (.6, .09, 1.2), (.03, .45, .06), (1.29, .2, .12)):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(-1.75, 2.9, z), vertices=64); bpy.context.object.data.materials.append(tb)
    # 폭신한 러그
    n = 330000; a = rng.uniform(0, 2*np.pi, n); r = 2.7*np.sqrt(rng.random(n)); p = np.c_[r*np.cos(a), r*np.sin(a)*.8-.1, np.full(n, .0)]
    col = np.tile(C('eadfcd'), (n, 1)); fur(p, np.tile(V(0, 0, 1), (n, 1)), col, np.full(n, .13), HAIR, comb=(.2, -.4, 0), frizz=.38, rad=.0045, clump=.7, npt=5)

def light(kind, loc, tgt, e, col, size=1):
    l = bpy.data.lights.new('L', kind); l.energy = e; l.color = col; l.size = size
    o = bpy.data.objects.new('L', l); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def setup(SHOT, OUT, W=540, SPP=48):
    room(); b = h = None
    if SHOT != 'hamster': b = bear(); b.location = (0, 0, .05)
    if SHOT != 'bear': h = hamster(); h.location = (0, 0, .05)
    if SHOT == 'duo':
        b.location = (-.6, .12, .05); b.rotation_euler = (0, math.radians(3), math.radians(10))
        h.location = (.72, -.12, .05); h.rotation_euler = (0, math.radians(-3), math.radians(-12))
    z = {'bear': 1.2, 'hamster': .95, 'duo': 1.2}[SHOT]; D = {'bear': 7.4, 'hamster': 6.1, 'duo': 7.7}[SHOT]
    light('AREA', (-3.4, -3.6, 4.2), (0, 0, 1), 330, (1, .85, .68), 2.2)
    light('AREA', (3.8, -3.2, 2.2), (0, 0, 1), 150, (1, .9, .82), 3)
    light('AREA', (2.6, 2.8, 3.8), (0, 0, 1.2), 190, (.55, .7, 1), 1.4)
    light('AREA', (-2.6, 2.4, 2.6), (0, 0, 1.4), 170, (1, .62, .3), .9)
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .26, .24, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
    co.location = (0, -D, z+.75); co.rotation_euler = (Vector((0, 0, z+.18))-co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.sensor_fit = 'HORIZONTAL'; cam.lens = 85; cam.dof.use_dof = True; cam.dof.focus_distance = D-.55; cam.dof.aperture_fstop = .16*4
    S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SPP; S.cycles.use_denoising = True
    S.cycles.max_bounces = 18; S.cycles.transmission_bounces = 16; S.cycles.glossy_bounces = 16; S.cycles.sample_clamp_indirect = 4
    S.render.resolution_x = W; S.render.resolution_y = W*16//9; S.render.film_transparent = False
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .35
    S.render.image_settings.file_format = 'PNG'; S.render.filepath = OUT
    return b, h, co

if __name__ == '__main__':
    a = sys.argv
    setup(a[1], a[2], int(a[3]) if len(a) > 3 else 540, int(a[4]) if len(a) > 4 else 48)
    bpy.ops.render.render(write_still=True)
