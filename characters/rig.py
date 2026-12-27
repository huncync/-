"""움직이는 꾸벅이·볼록이 공통 뼈대, 배경, 소품. episodes.py 에서 사용."""
import math, os, time, numpy as np
import make_characters as M
from make_characters import V, C, bpy, S, rot, mat, mesh, ball, tube, empty, Vector
FPS = 24
sm = lambda x, a, b: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a), 0, 1))
def key(t, *ks):
    """(초, 값) 목록을 부드럽게 이어줌. 값은 숫자 또는 3차원 좌표"""
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t < t1:
            u = (t-t0)/(t1-t0); u = u*u*(3-2*u); return np.array(v0)*(1-u)+np.array(v1)*u if np.ndim(v0) else float(v0*(1-u)+v1*u)
    return ks[-1][1]
def blink(t, *at): return max([0]+[max(0, 1-abs(t-b)/.1) for b in at])

def pts(o):
    if o.type == 'MESH': n = len(o.data.vertices); at = o.data.vertices; k = 'co'
    elif o.type == 'CURVES': at = o.data.attributes['position'].data; n = len(at); k = 'vector'
    else: return np.array([p.co[:3] for p in o.data.splines[0].points])
    b = np.empty(n*3, 'f'); at.foreach_get(k, b); return b.reshape(-1, 3).astype(float)
def put(o, p):
    f = p.astype('f').ravel()
    if o.type == 'MESH': o.data.vertices.foreach_set('co', f); o.data.update()
    elif o.type == 'CURVES': o.data.attributes['position'].data.foreach_set('vector', f); o.data.update_tag()
    else: o.data.splines[0].points.foreach_set('co', np.c_[p, np.ones(len(p))].astype('f').ravel()); o.data.update_tag()
def lidwarp(q, c, up, s, ang=0):
    d = q-c; r = np.linalg.norm(d, axis=1, keepdims=True); d = d/r; ct = np.clip(d @ up, -1, 1); th = np.arccos(ct)*s
    ax = d-(d @ up)[:, None]*up; ax /= np.linalg.norm(ax, axis=1, keepdims=True)+1e-9
    return c+(r*(np.cos(th)[:, None]*up+np.sin(th)[:, None]*ax)) @ rot(0, ang, 0).T
gauss = lambda q, c, r: np.exp(-(((q-V(*c))/V(*r))**2).sum(1))

class Char:
    def __init__(s, kind, loc, **kw):
        s.kind = kind; B = s.B = kind == 'bear'; s.cl = (1.3, 1.66) if B else (1.15, 1.16); n0 = len(M.LIDS)
        s.root = M.bear(True, **kw) if B else M.hamster(True); s.root.location = loc
        ex, ez, er = (.29, 1.52, .13) if B else (.255, 1.17, .118)
        if not B:
            for c, x in zip(np.array(s.root['eyes']).reshape(2, 3), (1, -1)): M.eyelid(c, er, x, s.root, .2, C('f6bd8c'), 0)
        lids = M.LIDS[n0:]; s.eyes = [lids[0][1], lids[3][1]]
        body = next(o for o in s.root.children if o.name.startswith('body') and 'arm' not in o)
        q = pts(body); near = lambda x, z: q[(np.hypot(q[:, 0]-x, q[:, 2]-z) < .05)][:, 1].min()
        s.shut = {}
        y = near(ex, ez-.04)-.052
        for sg in (1, -1):
            for style, h, z in (('‿', -.055, ez-.02), ('⌒', .06, ez-.03)):
                u = np.linspace(-1, 1, 9); w = .115 if B else .095; x = sg*ex
                p = np.c_[x+u*w, y+.05*u**2+.03*u*sg, z+h*(1-u*u)]
                s.shut[tube(p, .0135, M.MOUTH, s.root).name] = (sg, style)
        s.mc = V(0, near(0, 1.235)+.03, 1.225) if B else V(0, -.612, .955)
        s.mouth = ball(s.mc, (.085, .05, .07) if B else (.07, .04, .065), mat('open', C('7a2a2c'), .6), s.root)
        s.piv = V(0, .05, 1.0) if B else V(0, .05, .74)
        # 팔: 어깨와 손끝
        c, r, R = ((.52, -.3, .74), .36, (-38, -20)) if B else ((.24, -.52, .6), .22, None)
        s.arm = {}
        for sg in (1, -1):
            c_ = V(sg*c[0], c[1], c[2])
            ax = rot(-38, -sg*20, 0) @ V(0, 0, 1) if B else rot(15, 0, -sg*48) @ V(0, 1, 0)
            s.arm[sg] = (c_+ax*r*.75, c_-ax*r*.75)
        s.parts = []
        for o in s.root.children:
            q = pts(o); root = np.repeat(q[::6], 6, 0) if o.type == 'CURVES' else q  # 털은 뿌리 기준으로 움직임
            d = dict(o=o, q=q, arm=o.get('arm'), lid=None, eye=None)
            for L, c, up in lids:
                if L == o: d['lid'] = (c, up); d['eye'] = 1 if c[0] > 0 else -1
            if o.type == 'MESH' and o.name.startswith('ball') and o is not s.mouth:
                for c in s.eyes:
                    if np.linalg.norm(q-c, axis=1).max() < .16: d['eye'] = 1 if c[0] > 0 else -1
            d['seed'] = o.name.startswith('seed'); big = o.name.startswith(('body', 'fur'))
            x = np.abs(root[:, 0]); z = root[:, 2]
            if B: d['w'] = sm(z, .92, 1.22)
            else: d['w'] = sm(z, .6, .86)
            if d['arm'] is not None: d['w'] = np.zeros(len(q))
            elif not big: d['w'] = np.ones(len(q)) if z.mean() > .75 else d['w']
            d['b'] = gauss(root, (0, -.1, .6 if B else .5), (.6, .6, .4))
            cz = (.42, -.3, .93) if not B else (.46, -.38, 1.28)
            for sg in (1, -1):
                d['c', sg] = gauss(root, (sg*cz[0], cz[1], cz[2]), (.27, .3, .25)) if d['arm'] is None and big else None
            if not B and big:
                rr = np.hypot((root[:, 0]+.36)*.8+(root[:, 1]+.42)*.45, root[:, 2]-.93)
                d['ring'] = np.exp(-((rr-.135)/.05)**2)*sm(-root[:, 1], .15, .35)*(root[:, 0] < 0)
            s.parts.append(d)
    def headxf(s, p): return rot(0, p.get('roll', 0), 0) @ rot(0, 0, p.get('yaw', 0)) @ rot(p.get('nod', 0), 0, 0)
    def to_head(s, q, p, w=1):
        """머리에 붙은 점의 현재 위치(캐릭터 좌표)"""
        q = np.atleast_2d(q); h = (q-s.piv) @ s.headxf(p).T+s.piv+V(p.get('jx', 0), 0, p.get('jump', 0)+p.get('br', 0)*.8)
        w = np.broadcast_to(w, len(q))[:, None]; q = q*(1-w)+h*w
        return q @ rot(0, p.get('lean', 0), 0).T
    def mouth_world(s, p, off=V(0, 0, 0)): return s.to_head(s.mc+off, p)[0]+V(*s.root.location)
    def pose(s, p, squish=None):
        MW = V(*s.root.location)
        for d in s.parts:
            o, q = d['o'], d['q']; big = o.name.startswith(('body', 'fur'))
            if d['seed']: o.hide_render = bool(not p.get('seed')); 
            if o.hide_render and d['seed']: continue
            if d['eye']:
                sg = d['eye']; L = p.get('lid1' if sg > 0 else 'lid-1', p.get('lid', 1.0 if s.B else 0))
                cl = float(sm(L, *s.cl)); o.hide_render = bool(cl > .75)
                if d['lid']:
                    if not s.B and L < .5: o.hide_render = bool(True)
                    if o.hide_render: continue
                    q = lidwarp(q, *d['lid'], max(L, .3), -p.get('angry', 0)*sg)
                q = q+V(0, .2, 0)*cl
            if o.name in s.shut:
                sg, st = s.shut[o.name]; L = p.get('lid1' if sg > 0 else 'lid-1', p.get('lid', 1.0 if s.B else 0))
                o.hide_render = bool(not (float(sm(L, *s.cl)) >= .75 and st == p.get('shut', '‿')))
            if o is s.mouth:
                k = float(p.get('open', 0)); o.hide_render = bool(k < .05); q = s.mc+(q-s.mc)*V(.7+.3*k, 1, max(k, .05))
            if o.hide_render: continue
            if d['arm'] is not None:
                sg = d['arm']; a, b = s.arm[sg]; tgt = p.get('arm1' if sg > 0 else 'arm-1')
                if tgt is not None:
                    v0, v1 = b-a, V(*tgt)-a; l0, l1 = np.linalg.norm(v0), np.linalg.norm(v1)
                    R = np.array(Vector(v0).rotation_difference(Vector(v1)).to_matrix())
                    u = np.clip((q-a) @ v0/l0**2, 0, 1); n0 = v0/l0; al = ((q-a) @ n0)[:, None]*n0; q = al+(q-a-al)*p.get('thin', 1); q = q @ R.T+a+u[:, None]*(v1/l1)*(l1-l0)
            else:
                if big or not s.B:
                    q = q+(q-V(0, .1, .6))*(d['b']*p.get('br', 0)*2.2)[:, None]
                if big:
                    for sg in (1, -1):
                        k = p.get('cheek1' if sg > 0 else 'cheek-1', 0)+.16*p.get('chew', 0)*sg
                        if k: q = q+(d['c', sg]*k)[:, None]*V(sg*.75, -.5, .05)*(.25 if not s.B else .1)
                    if p.get('ring') and 'ring' in d: q = q+(d['ring']*p['ring'])[:, None]*V(-.5, -.85, 0)*.2
                if p.get('chew'): q = q+(np.exp(-(((q-s.mc)/V(.2, .25, .07))**2).sum(1))*p['chew'])[:, None]*V(.012, 0, .014)
            q = s.to_head(q, p, d['w'])
            if squish: q = squish(q+MW)-MW
            put(o, q)

def squish_ball(c, r, R=None, soft=.02):
    """둥근 물체에 닿은 부분을 밀어냄"""
    R = np.eye(3) if R is None else R
    def f(q):
        l = (q-c) @ R; d = M.ell(l, (0, 0, 0), r); k = np.clip(np.logaddexp(0, -d/soft)*soft, 0, .3); k[d > .12] = 0
        n = l/V(*r)**2; n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-9
        return q+(n*k[:, None]) @ R.T
    return f
def head_ball(c, p):
    R = rot(0, p.get('lean', 0), 0) @ c.headxf(p); ctr = c.to_head(V(0, 0, 1.52), p)[0]+V(*c.root.location)
    return squish_ball(ctr, (.76, .66, .64), R)

# ---------- 소품 ----------
def group(name, objs):
    e = empty(name)
    for o in objs: o.parent = e
    return e
def box(c, s, m, bev=.03, R=None):
    bpy.ops.mesh.primitive_cube_add(size=2); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False)
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; o.data.shade_smooth(); o.location = c
    if R is not None: o.rotation_euler = [math.radians(a) for a in R]
    o.data.materials.append(m); return o
def cyl(c, r, h, m, R=(0, 0, 0), r2=None, bev=.01):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, location=c, vertices=64, rotation=[math.radians(a) for a in R])
    o = bpy.context.object; b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'
    o.data.shade_smooth(); o.data.materials.append(m); return o
def sdfmesh(f, lo, hi, m, step=.008):
    ax = [np.arange(lo[i], hi[i], step) for i in range(3)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
    v, t, _, _ = M.marching_cubes(f(G.reshape(-1, 3)).reshape(G.shape[:3]), 0, spacing=(step,)*3); return mesh('prop', v+V(*lo), t[:, ::-1], m)

def clock():
    red, cream, steel, dark = mat('red', C('e2453a'), .3, coat=.6), mat('face', C('fff8ea'), .5), mat('steel', C('e8c27a'), .25), mat('dk', C('2b2320'), .5)
    o = [cyl((0, 0, .24), .2, .13, red, (90, 0, 0), bev=.03), cyl((0, -.062, .24), .165, .02, cream, (90, 0, 0))]
    for a in range(12):
        x, z = math.sin(a*math.pi/6)*.135, math.cos(a*math.pi/6)*.135; o.append(ball((x, -.075, .24+z), (.009, .006, .009) if a % 3 else (.015, .006, .015), dark, seg=12))
    o += [tube([(0, -.082, .24), (-.03, -.082, .28), (-.06, -.082, .32)], .011, dark), tube([(0, -.085, .24), (0, -.085, .3), (0, -.085, .355)], .008, dark)]
    for s in (1, -1):
        o += [ball((s*.12, 0, .47), (.085, .075, .065), steel, R=rot(0, s*28, 0), seg=32), tube([(s*.09, 0, .1), (s*.12, 0, .04), (s*.14, 0, .0)], .02, dark)]
    o.append(ball((0, 0, .5), (.022, .022, .04), dark, seg=16)); return group('clock', o)
def donut(bite=False, col='f59ab5'):
    ring = lambda q, r, y: np.hypot(np.hypot(q[:, 0], q[:, 2])-.15, (q[:, 1]-y)*1.05)-r
    cut = lambda q: np.minimum.reduce([np.linalg.norm(q-V(x, 0, z), axis=1)-.075 for x, z in ((-.07, .235), (.04, .245), (.12, .2))]) if bite else np.full(len(q), 9.)
    o = [sdfmesh(lambda q: np.maximum(ring(q, .085, 0), -cut(q)), (-.27, -.12, -.27), (.27, .12, .27), mat('dough', C('d99a55'), .7, bump=30)),
         sdfmesh(lambda q: np.maximum(np.maximum(ring(q, .092, -.004), q[:, 1]+.012+.018*np.sin(np.arctan2(q[:, 2], q[:, 0])*7)), -cut(q)), (-.27, -.12, -.27), (.27, .12, .27), mat('icing', C(col), .25, coat=.5))]
    g = np.random.default_rng(4); cs = [mat(f'sp{i}', C(h), .4) for i, h in enumerate(('fff3c4', '8fd6e8', 'ffffff', 'ffd23f'))]
    for i in range(26):
        a, r = g.uniform(0, 6.28), g.uniform(.1, .2); p = V(r*math.cos(a), 0, r*math.sin(a))
        if cut(p[None])[0] < .02: continue
        p[1] = -.004-math.sqrt(max(.092**2-(r-.15)**2, 0)); o.append(ball(p, (.018, .006, .006), cs[i % 4], R=rot(0, g.uniform(0, 180), 0), seg=10))
    return group('donut', o)
def salad():
    n = 40; prof = [(.0, .02), (.12, .02), (.22, .07), (.29, .16), (.32, .26), (.3, .26), (.27, .16), (.2, .1), (0, .07)]
    v = [(r*math.cos(a), r*math.sin(a), z) for r, z in prof for a in np.linspace(0, 2*np.pi, n, False)]
    o = [mesh('bowl', v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(prof)-1) for j in range(n)], mat('bowl', C('fbf4ea'), .2, coat=.4))]
    g = np.random.default_rng(2); gr = [mat(f'lf{i}', C(h), .45, sss=.2) for i, h in enumerate(('7fbf4a', '5da23a', 'a6d66a'))]
    for i in range(26):
        u, w = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 2*np.pi, 28)); r = .13*u*(1+.12*np.sin(w*7))
        L = np.stack([r*np.cos(w), r*np.sin(w), .05*u**2*np.sin(w*5+i)+.06*u**2], -1).reshape(-1, 3) @ rot(*g.uniform(-45, 45, 2), g.uniform(0, 360)).T
        a, rr = g.uniform(0, 6.28), .22*g.random()**.5
        o.append(mesh('leaf', L+V(rr*math.cos(a), rr*math.sin(a), .23+.1*(1-rr/.22)+g.uniform(0, .04)), [(k*9+j, k*9+j+1, (k+1)*9+j+1, (k+1)*9+j) for k in range(27) for j in range(8)], gr[i % 3]))
    for x, y in ((-.12, -.17), (.13, -.15), (.02, -.05)): o.append(ball((x, y, .33), (.055,)*3, mat('tom', C('e5432f'), .15, coat=.6), seg=24))
    for x, y in ((0, -.2), (-.2, -.06), (.2, -.03)): o.append(cyl((x, y, .33), .065, .02, mat('cuc', C('cfe8a0'), .4), (55, 0, 20)))
    return group('salad', o)
def fries():
    red, cream, gold = mat('ctn', C('e8553f'), .5), mat('ctn2', C('fff1d6'), .5), mat('fry', C('f6c24a'), .55, bump=25)
    t = np.linspace(-1, 1, 21); wall = []
    front = np.r_[[(x*.14, -.07-.02*(1-x*x), 0) for x in t], [(x*.2, -.1-.03*(1-x*x), .24+.07*x*x) for x in t]]
    back = front*V(1, -1, 1); back[21:, 2] = .38+.05*(1-t*t)
    F = [(i, i+1, i+22, i+21) for i in range(20)]
    v = np.r_[front, back]; f = F+[tuple(k+42 for k in q[::-1]) for q in F]+[(0, 21, 63, 42), (20, 62, 83, 41)]
    o = [mesh('ctn', v, f, red)]
    o.append(ball((0, -.115, .13), (.06, .01, .06), cream, seg=24)); g = np.random.default_rng(8); fr = []
    for i in range(24):
        x = g.uniform(-.15, .15); y = g.uniform(-.06, .06); h = g.uniform(.16, .27)
        fr.append(box((x, y, .2+h*.75+.03*(y > 0)), (.017, .017, h), gold, .006, (g.uniform(-7, 7), x*70+g.uniform(-5, 5), g.uniform(0, 40))))
    return group('fries', o), group('sticks', fr), box((0, 0, 0), (.017, .15, .017), gold, .006)
def laptop():
    al, dk = mat('alu', C('d9d6d2'), .3), mat('kb', C('3a3a40'), .5)
    return group('laptop', [box((0, .3, .02), (.52, .33, .02), al, .02), box((0, -.09, .33), (.52, .015, .32), al, .03, (14, 0, 0)), ball((0, -.115, .34), (.05, .008, .05), mat('logo', C('f0a35c'), .4), R=rot(14, 0, 0), seg=24)])
def mug(col):
    m = mat('mug', C(col), .3, coat=.4); return group('mug', [cyl((0, 0, .14), .11, .28, m, r2=.12, bev=.02), cyl((0, 0, .275), .1, .02, mat('cof', C('4a2c1a'), .2)), tube([(.1, 0, .22), (.2, 0, .22), (.2, 0, .08), (.1, 0, .08)], .02, m)])

class EyeMask:
    """눈 그림이 붙은 안대: el(높이), tilt(기울기)로 흘러내림"""
    def __init__(s, ch):
        s.ch = ch; s.f = M.build([((0, 0, 1.52), (.74, .62, .6), None, .1)]+M.mirror((.34, -.28, 1.33), (.34, .3, .27), k=.15)+[((0, -.6, 1.33), (.235, .19, .165), None, .08)])
        navy = mat('mask', C('34508a'), .75, sheen=.6, bump=60); trim = mat('trim', C('f3dfae'), .7, bump=90)
        na, ne = 90, 30; A, B = np.meshgrid(np.linspace(-1, 1, na), np.linspace(-1, 1, ne), indexing='ij'); s.A, s.shape = A, (na, ne)
        s.h = B*.29*np.sqrt(np.clip(1-np.abs(A)**3.2, 0, 1))*np.where(B < 0, 1-.5*np.exp(-(A/.22)**2), 1)
        s.puff = .085+.05*np.sqrt(np.clip(1-B**2, 0, 1))*np.sqrt(np.clip(1-A**4, 0, 1)); m = na*ne
        F = [(i*ne+j, (i+1)*ne+j, (i+1)*ne+j+1, i*ne+j+1) for i in range(na-1) for j in range(ne-1)]
        rim = [i*ne for i in range(na)]+[(na-1)*ne+j for j in range(1, ne)]+[i*ne+ne-1 for i in range(na-2, -1, -1)]+[j for j in range(ne-2, 0, -1)]
        F += [tuple(q+m for q in g[::-1]) for g in F]+[(rim[i-1], rim[i], rim[i]+m, rim[i-1]+m) for i in range(len(rim))]; s.rim = rim+rim[:2]
        z = np.zeros((2*m, 3)); r = ch.root; s.mask = mesh('mk', z, F, navy, r); s.trim = tube(np.zeros((len(s.rim), 3)), .016, trim, r)
        s.strap = mesh('st', np.zeros((180, 3)), [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(89)], navy, r)
        k, n = 12, 40; s.ph, s.rr = np.meshgrid(np.linspace(0, 2*np.pi, n, False), np.linspace(0, 1, k)); FF = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(k-1) for j in range(n)]
        s.discs = [(sg, dx, dz, w, h, off, mesh('ey', np.zeros((k*n, 3)), FF, mm, r)) for sg in (1, -1) for dx, dz, w, h, off, mm in
                   ((0, 0, .2, .2, .012, mat('wh', C('fffdf6'), .5)), (0, -.01, .125, .15, .02, mat('bk', C('1d1512'), .15, coat=.8)), (-.05, .07, .042, .045, .028, mat('gl', V(1, 1, 1), emit=1.5)))]
    def on(s, az, el, off, e0, tilt):
        az, el = np.ravel(az), np.ravel(el); c, k = math.cos(tilt), math.sin(tilt); az, el = az*c+el*k, -az*k+el*c; el = el+e0
        d = np.stack([np.sin(az)*np.cos(el), -np.cos(az)*np.cos(el), np.sin(el)], -1); ctr = V(0, 0, 1.52)
        return M.cast(s.f, ctr+d*2, -d, 45)+d*np.ravel(off)[:, None]
    def pose(s, p, e0, tilt):
        H = lambda q: s.ch.to_head(q, p); az = s.A*.92; el = -.1*s.A**2+s.h
        top = s.on(az, el, s.puff, e0, tilt); bot = s.on(az, el, np.full(s.A.shape, .02), e0, tilt); put(s.mask, H(np.r_[top, bot])); put(s.trim, H(top[s.rim]))
        a = np.linspace(.84, 2*np.pi-.84, 90); e = .12-.24*np.cos(a)*1.0; b = e0+.0
        d = lambda o: np.stack([np.sin(a)*np.cos(e+o), -np.cos(a)*np.cos(e+o), np.sin(e+o)+np.where(np.cos(a) > 0, (b)*np.cos(a), 0)], -1)
        P = []
        for o in (-.05, .05):
            v = d(o); v /= np.linalg.norm(v, axis=1, keepdims=True); P.append(M.cast(s.f, V(0, 0, 1.52)+v*2, -v, 45)+v*.085)
        put(s.strap, H(np.stack(P, 1).reshape(-1, 3)))
        for sg, dx, dz, w, h, off, o in s.discs:
            x = sg*.42+dx+w*s.rr*np.cos(s.ph); z = dz+h*s.rr*np.sin(s.ph)
            put(o, H(s.on(x, z, np.full(x.shape, .132+off)*1.0+.012*(1-s.rr**2), e0, tilt)))

# ---------- 배경 ----------
def quad(v, m): return mesh('q', v, [(0, 1, 2, 3)], m)
def wall(col, sky, skyE, cur, bokeh=False, y=4.2, win=(.35, 3.2, 1.5, 5.6)):
    w = mat('wall', C(col), .9); a, b, c, d = win
    for x0, x1, z0, z1 in ((-9, a, 0, 9), (b, 9, 0, 9), (a, b, 0, c), (a, b, d, 9)): quad([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], w)
    fr = mat('frame', C('f3eadb'), .6); mx, mz = (a+b)/2, (c+d)/2
    for ce, s in (((mx, y, c), (1.55, .12, .07)), ((mx, y, mz), (1.45, .06, .04)), ((mx, y, mz), (.04, .06, 2.1)), ((a, y, mz), (.06, .1, 2.1)), ((b, y, mz), (.06, .1, 2.1))): box(ce, s, fr, .01)
    quad([(-14, 16, -4), (20, 16, -4), (20, 16, 16), (-14, 16, 16)], mat('sky', C(sky), emit=skyE)); g = np.random.default_rng(3)
    if bokeh:
        L = [mat(f'l{i}', C(h), emit=e) for i, (h, e) in enumerate((('ffb45e', 9), ('ffd99a', 8), ('ff8a5a', 6), ('9fc4ff', 5)))]
        for _ in range(60): ball((g.uniform(-1, 12), 14, g.uniform(0, 8.5)*g.random()**.5), (.07,)*3, L[g.integers(4)], seg=12)
    else:
        gm = [mat(f't{i}', C(h), .9, emit=.35) for i, h in enumerate(('9cc58a', '86b57c', 'b4d49a'))]
        for _ in range(14): ball((g.uniform(-1, 12), 13+g.random(), g.uniform(-1, 1.6)), (g.uniform(.8, 1.5),)*3, gm[g.integers(3)], seg=20)
    if cur:
        x = np.linspace(a-.9, a+.3, 120); Y = y-.25+.09*np.sin(x*32)+.03*np.sin(x*71)
        mesh('curtain', np.r_[np.c_[x, Y, np.full(120, .05)], np.c_[x, Y, np.full(120, 6.5)]], [(i, i+1, i+121, i+120) for i in range(119)], mat('cur', C(cur), .9, sheen=.3))
def wood(c1, c2, z=0, y1=5, rough=.4):
    m = mat('wood', C(c1), rough); nt = m.node_tree; N = nt.nodes; b = N['Principled BSDF']; t = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.35, 5, 1)
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3; n.inputs['Detail'].default_value = 8; r = N.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (*C(c1), 1); r.color_ramp.elements[1].color = (*C(c2), 1); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
    for x, w in ((t.outputs['Object'], mp.inputs[0]), (mp.outputs[0], n.inputs['Vector']), (n.outputs[0], r.inputs[0]), (r.outputs[0], b.inputs['Base Color'])): nt.links.new(x, w)
    if y1 > 4: return quad([(-9, -9, z), (9, -9, z), (9, y1, z), (-9, y1, z)], m)
    return box((0, y1-3, z-.06), (3.2, 3, .06), m, .03)
def cushion(c, r, m, R=(0, 0, 0), n=80):
    u, w = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n), indexing='ij'); t = ((1-u**4)*(1-w**4)).clip(0)**.45
    x = u*(1-.06*w*w); z = w*(1-.06*u*u); wr = .015*np.sin(u*9+w*4)*t; F = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(n-1) for j in range(n-1)]
    for sg in (1, -1): mesh('cush', (np.stack([x, sg*(t+wr), z], -1).reshape(-1, 3)*V(*r)) @ rot(*R).T+V(*c), F if sg < 0 else [f[::-1] for f in F], m)
def lights(L, w):
    for loc, e, col, size in L: M.light('AREA', loc, (0, 0, 1), e, col, size)
    W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; b = W.node_tree.nodes['Background']; b.inputs[0].default_value = (*w[0], 1); b.inputs[1].default_value = w[1]
WARM = [((-3.4, -3.6, 4.2), 330, (1, .85, .68), 2.2), ((3.8, -3.2, 2.2), 150, (1, .9, .82), 3), ((2.6, 2.8, 3.8), 190, (.55, .7, 1), 1.4), ((-2.6, 2.4, 2.6), 170, (1, .62, .3), .9)]
DAY = [((-3.6, -3.8, 4.2), 330, (1, .95, .88), 2.6), ((3.8, -3.2, 2.4), 190, (1, .95, .9), 3), ((2.8, 2.9, 4), 420, (1, .88, .66), 1.2), ((-2.8, 2.4, 3), 120, (.85, .92, 1), 1.2)]
def camera(y=-8.3, z=1.95, tz=1.38, W=720, spp=8, ex=.35):
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
    co.location = (0, y, z); co.rotation_euler = (Vector((0, 0, tz))-co.location).to_track_quat('-Z', 'Y').to_euler()
    cam.sensor_fit = 'HORIZONTAL'; cam.lens = 85; cam.dof.use_dof = True; cam.dof.focus_distance = -y-.55; cam.dof.aperture_fstop = .64
    S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = spp; c.use_denoising = True; c.seed = 5; c.max_bounces = 12; c.transmission_bounces = 11; c.glossy_bounces = 10
    c.sample_clamp_indirect = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .04
    R = S.render; R.resolution_x = W; R.resolution_y = W*16//9; R.use_persistent_data = True; R.image_settings.file_format = 'PNG'
    v = S.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; v.exposure = ex
