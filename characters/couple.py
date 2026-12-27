"""먹구(고양이)·뭉게(강아지) 커플. 사용법: python couple.py <duo|1> <출력 png 또는 폴더> [가로] [샘플] [프레임,쉼표]"""
import sys, os, time
LEN = {1: 7.0}; FAST = {1: [(1.75, 2.35), (2.85, 3.0), (3.3, 3.75), (5.75, 6.3)]}
def frames(ep): return [i if i % 2 == 0 or any(a <= i/24 < b for a, b in FAST[ep]) else i-1 for i in range(round(LEN[ep]*24))]

if __name__ == '__main__':
    import candidates as K
    from rig import *
    class Pet(Char):
        def __init__(s, kind, loc, scale=1):
            n0 = len(M.LIDS); s.kind = kind; s.B = False; s.cl = (1.3, 1.31); s.root = K.root = empty(kind); K.SPLIT = True; K.INFO.clear(); getattr(K, kind)(); I = dict(K.INFO)
            s.root.location = loc; s.root.scale = (scale,)*3; cat = kind == 'cat'; s.eyes = I['eyes']; f = I['f']; lids = M.LIDS[n0:]; s.shut = {}
            ex, ez = (.27, 1.38) if cat else (.225, 1.39)
            for sg in (1, -1):
                for st, h, z in (('‿', -.05, ez-.01), ('⌒', .062, ez-.03)):
                    u = np.linspace(-1, 1, 9); o = tube(K.curve_pts(f, [(sg*ex+a*.1, z+h*(1-a*a)) for a in u], .075 if not cat else .06), .0135, M.MOUTH, s.root); s.shut[o.name] = (sg, st)
            s.mc = K.surf(f, 0, 1.12)+V(0, .0, 0); s.mouth = ball(s.mc, (.075, .045, .07), mat('open', C('7a2a2c'), .6), s.root); s.piv = V(0, .06, .98)
            s.arm = {sg: (V(sg*.24, -.4, .76), V(sg*.27, -.6, .1)) for sg in (1, -1)}; s.parts = []; s.blush = None; s.b0 = 0
            for o in s.root.children:
                q = pts(o); rt = np.repeat(q[::6], 6, 0) if o.type == 'CURVES' else q; big = o.name.startswith(('body', 'fur')); z, x = rt[:, 2], np.abs(rt[:, 0])
                d = dict(o=o, q=q, arm=o.get('arm'), lid=None, eye=None, seed=False)
                for L, c, up in lids:
                    if L == o: d['lid'] = (c, up); d['eye'] = 1 if c[0] > 0 else -1
                if o.type == 'MESH' and o.name.startswith('ball') and o is not s.mouth:
                    for c in s.eyes:
                        if np.linalg.norm(q-c, axis=1).max() < .17: d['eye'] = 1 if c[0] > 0 else -1
                w = sm(z, .92, 1.14)
                if not cat and big: w = np.maximum(w, sm(x, .47, .56)*sm(z, .84, .9)*(rt[:, 1] < .3))
                if not big and z.mean() > 1.06: w = np.ones(len(q))
                if d['arm'] is not None: w = np.zeros(len(q))
                d['w'] = w; d['b'] = gauss(rt, (0, -.1, .5), (.6, .6, .4))
                for sg in (1, -1): d['c', sg] = gauss(rt, (sg*.42, -.38, 1.17), (.27, .3, .22)) if big and d['arm'] is None else None
                d['ear'] = sm(x, .46, .6)*np.clip(1.62-z, 0, 1)*(z > .8) if not cat and big and d['arm'] is None else None
                d['tail'] = sm(rt[:, 1], .3, .5)*sm(z, .5, .8)*(rt[:, 0] > .3)*(z < 1.15) if not cat and big and d['arm'] is None else None
                d['mouth'] = o == I.get('mouth')
                if cat and o.type == 'CURVES' and big and d['arm'] is None:
                    at = o.data.attributes['col'].data; c = np.empty(len(at)*4, 'f'); at.foreach_get('color', c); c = c.reshape(-1, 4); r0 = q[::6]
                    m = M.mask2(r0, (.42, -.45, 1.17), (.2, .32, .13), .9)[:, None]*.8; c1 = c.copy(); c1[:, :3] = c[:, :3]*(1-m)+C('ff7f78')*m; s.blush = (at, c, c1, o)
                s.parts.append(d)
            s.smile = I.get('smile')
        def pose(s, p, squish=None):
            for d in s.parts:  # 먼저 귀·꼬리·입 모양을 바꾼 자세를 만들고 공통 동작을 얹음
                d.setdefault('q0', d['q']); q = d['q0']
                if d['ear'] is not None and p.get('ear'): q = q+(d['ear']*p['ear'])[:, None]*V(1, 0, .25)*np.sign(q[:, :1])
                if d['tail'] is not None and p.get('wag'): q = q+(d['tail']*p['wag'])[:, None]*V(1, 0, 0)
                if d['mouth']:
                    k = np.array([p.get('smL', 0)]*2+[(p.get('smL', 0)+p.get('smR', 0))/2]+[p.get('smR', 0)]*2)[:, None]; q = q*(1-k)+s.smile*k
                d['q'] = q
            if s.blush and p.get('blush', 0) != s.b0:
                at, c, c1, o = s.blush; s.b0 = p.get('blush', 0); at.foreach_set('color', (c*(1-s.b0)+c1*s.b0).ravel()); o.data.update_tag()
            sc = s.root.scale[0]; g = None
            if squish: L = V(*s.root.location); g = lambda q: (squish((q-L)*sc+L)-L)/sc+L
            Char.pose(s, p, g)
        def world(s, q, p): return s.to_head(q, p)[0]*s.root.scale[0]+V(*s.root.location)
        def local(s, w): return (np.asarray(w)-V(*s.root.location))/s.root.scale[0]
    a = sys.argv; ep, OUT = a[1], a[2]; W = int(a[3]) if len(a) > 3 else 720; SPP = int(a[4]) if len(a) > 4 else 8
    wall('f1dfcb', 'cfe6fb', 1.45, 'f7ecd9'); lights(DAY+[((1.6, -5.5, 1.6), 170, (1, .97, .93), 2)], ((.84, .84, .86), .6)); so = mat('sofa', C('6fa39b'), .9, bump=70, sheen=.5)
    box((0, -.3, -.2), (2.3, 1.15, .245), so, .12)
    for x in (-1.12, 1.12): cushion((x, 1.05, .95), (1.18, .4, .95), so, (-8, 0, 0))
    for x in (-2.35, 2.35): box((x, -.1, .3), (.28, 1.2, .55), so, .2)
    cushion((1.72, .6, .55), (.5, .2, .5), mat('cu', C('f08f6e'), .9, bump=60), (-12, 14, 0)); wood('a87a50', 'd3a574', -.45)
    pic = mat('pf', C('c99a6a'), .5); box((-1.5, 4.1, 3.6), (.62, .05, .8), pic, .02); box((-1.5, 4.04, 3.6), (.52, .04, .7), mat('pp', C('fbf3e4'), .8), .01)
    for x, z, r_, h in ((-1.62, 3.5, .2, '8f98a6'), (-1.4, 3.62, .22, 'e6eef5'), (-1.25, 3.5, .15, 'e6eef5')): ball((x, 3.98, z), (r_, .02, r_*.8), mat('cl'+str(x), C(h), .9))
    CX, PX = V(-.7, .08, .05), V(.76, -.08, .05); cat, pup = Pet('cat', CX), Pet('puppy', PX, .92); sin = lambda t, f: math.sin(t*2*math.pi*f)
    def bz(t, f): return abs(sin(t, f))
    def animate(t):   # 1화: 웃으라고 해도 안 웃는 남친
        joy = key(t, (0, 1), (.85, 1), (1.0, 0), (2.4, 0), (2.5, .6), (2.8, .6), (2.9, 0), (3.1, 1), (3.6, 1), (3.8, 0))
        p = dict(br=.012*sin(t, .5), wag=.13*sin(t, 3.6)*key(t, (0, 1), (.9, 1), (1.1, .2), (2.3, .2), (2.5, 1), (4.3, 1), (4.8, .4), (7, 1)), shut='⌒'); hop = joy*bz(t, 1.9)*.07; pup.root.location = PX+V(0, 0, hop); p['ear'] = joy*(.1-.22*bz(t+.1, 1.9))
        p['roll'] = joy*5*sin(t, .95)+key(t, (0, 0), (3.8, 0), (4.5, -15), (5.75, -15), (6.0, -7), (7, -2)); p['yaw'] = key(t, (0, 0), (.95, 0), (1.2, -36), (2.25, -36), (2.5, 0), (3.9, 0), (4.4, -8), (5.75, -8), (6.0, -34), (6.5, -34), (6.8, 0)); push = key(t, (0, 0), (1.75, 0), (2.08, 1), (3.3, 1), (3.62, 0))
        p['lean'] = -9*push+key(t, (0, 0), (3.8, 0), (4.5, -9), (5.75, -9), (6.1, -3), (7, 0)); p['lid'] = 1.72 if (2.45 < t < 3.1 or 4.15 < t < 5.8 or abs(t-1.5) < .05 or t < .0) else 0
        p['open'] = key(t, (0, 0), (1.15, 0), (1.3, .8), (1.6, .7), (1.8, 0), (5.8, 0), (5.95, .7), (6.4, .7), (6.6, 0)); p['nod'] = key(t, (0, 0), (5.8, 0), (6.0, -8), (6.5, -8), (6.8, 0))
        c = dict(br=.012*sin(t+.3, .4), lid=1.0); up = key(t, (0, 0), (1.98, 0), (2.16, 1), (3.3, 1), (3.42, .85), (3.52, -.15), (3.62, 0)); real = key(t, (0, 0), (4.95, 0), (5.45, 1), (5.88, 1), (5.98, -.1), (6.08, 0))
        c['smR'] = up*1.5+real*.95; c['smL'] = up*.9+real*.95; c['lid'] = 1.0-.12*up+real*.0; c['angry'] = -13*real; c['blush'] = round(float(key(t, (0, 0), (4.5, 0), (5.3, 1), (7, .45))), 2)
        if abs(t-.75) < .06 or abs(t-3.95) < .06 or abs(t-6.45) < .06: c['lid'] = 1.72
        if t > 5.1 and t < 5.86 and real > .8: c['lid'] = 1.72; c['shut'] = '⌒'
        c['yaw'] = key(t, (0, 0), (1.98, 0), (2.12, -9), (3.3, -9), (3.5, 0), (4.5, 0), (4.8, 24), (5.1, 24), (5.4, 6), (5.88, 6), (6.0, -10), (7, 0)); c['roll'] = key(t, (0, 0), (1.98, 0), (2.12, -6), (3.3, -6), (3.45, 2), (3.6, 0), (4.4, 0), (4.6, -2), (5.0, -2), (5.4, 5), (5.88, 5), (6.0, 0)); c['nod'] = key(t, (0, 0), (4.5, 0), (4.8, 6), (5.1, 6), (5.4, 0))
        p['thin'] = 1-.4*float(push); tw = cat.world(V(.5, -.66, 1.03), c); rest = pup.arm[-1][1]; tl = pup.local(tw); p['arm-1'] = rest*(1-push)+tl*push+V(0, -.12, .1)*float(math.sin(math.pi*push))
        cat.pose(c, squish_ball(tw+V(.03, .02, .0), (.13, .13, .12)) if push > .3 else None)
        R = rot(0, c.get('lean', 0), 0) @ cat.headxf(c); hb = squish_ball(cat.world(V(0, 0, 1.36), c), (.72, .59, .54), R); pup.pose(p, hb)
    if ep == 'duo':
        def animate(t): cat.pose(dict(lid=1.0, roll=-2)); pup.pose(dict(roll=-7, lean=-3, ear=.04), squish_ball(CX+V(0, 0, 1.36), (.72, .59, .54)))
    camera(W=W, spp=SPP, ex=-.05); S.cycles.max_bounces = S.cycles.transmission_bounces = 20; R = S.render
    if ep == 'duo': animate(0); R.filepath = OUT; bpy.ops.render.render(write_still=True); sys.exit()
    todo = [int(x) for x in a[5].split(',')] if len(a) > 5 else sorted(set(frames(int(ep)))); os.makedirs(OUT, exist_ok=True)
    for i in todo:
        f = os.path.join(OUT, f'{i:04d}.png')
        if os.path.exists(f): continue
        if not os.path.exists(OUT+'/bg.png') and len(a) <= 5: R.use_border = False; animate(0); R.filepath = OUT+'/bg.png'; bpy.ops.render.render(write_still=True)
        R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, .2, .76
        t0 = time.time(); animate(i/24); R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} {time.time()-t0:.1f}s', flush=True)
