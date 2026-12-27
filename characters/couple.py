"""먹구(고양이)·뭉게(강아지) 커플. 사용법: python couple.py <duo|1> <출력 png 또는 폴더> [가로] [샘플] [프레임,쉼표]"""
import sys, os, time
LEN = {1: 7.0, 2: 15.5}; FAST = {1: [(1.75, 2.35), (2.85, 3.0), (3.3, 3.75), (5.75, 6.3)], 2: [(2.55, 2.8), (3.3, 3.5)]}
# 2화 대사: (음성 번호, 시작 초, 길이, 말하는 쪽 p=뭉게 c=먹구, 자막)
TALK = {2: [('01', .5, .79, 'p', '나 안 삐졌거든?'), ('02', 1.85, .37, 'c', '...그래'), ('03', 2.72, .32, 'p', '그래?!'), ('04', 4.95, .6, 'c', '이거나 먹어'),
            ('05', 6.2, 1.88, 'p', '헐! 나 이거 먹고 싶었는데!'), ('06', 8.5, .99, 'c', '오다가 보이길래'), ('07', 9.95, 1.29, 'p', '여기 한 시간 줄 서야 되는데?'),
            ('08', 12.0, .84, 'c', '...식기 전에 먹어'), ('09', 13.15, .62, 'p', '케이크인데?')]}
CALM = {1: [], 2: [(0, 2.5), (3.55, 4.0), (8.45, 13.7)]}  # 잔잔한 구간은 3프레임마다 새 그림
def frames(ep):
    out = []
    for i in range(round(LEN[ep]*24)):
        t = i/24; n = 1 if any(a <= t < b for a, b in FAST[ep]) else 3 if any(a <= t < b for a, b in CALM[ep]) else 2; out.append(i-i % n)
    return out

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
            s.brow = []; s.tongue = I.get('tongue')
            if not cat:
                for sg in (1, -1): s.brow.append(tube(K.curve_pts(f, [(sg*.165, 1.555), (sg*.21, 1.578), (sg*.26, 1.588)], .065), .014, M.MOUTH, s.root))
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
                    a_, b_ = p.get('smL', 0), p.get('smR', 0); k = (np.array([a_]*2+[(a_+b_)/2]+[b_]*2) if len(q) == 5 else np.full(len(q), a_))[:, None]; q = q*(1-k)+s.smile*k
                d['q'] = q
            if s.blush and p.get('blush', 0) != s.b0:
                at, c, c1, o = s.blush; s.b0 = p.get('blush', 0); at.foreach_set('color', (c*(1-s.b0)+c1*s.b0).ravel()); o.data.update_tag()
            for o in s.brow: o.hide_render = bool(p.get('pout', 0) < .5)
            if s.tongue: s.tongue.hide_render = bool(p.get('pout', 0) >= .5)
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
    if ep == '2':   # 2화: 안 삐졌다는 여친 푸는 법
        wt, pk, ck, rd = mat('cream', C('fff8ee'), .45, sss=.3), mat('pinkc', C('f7a8b4'), .5, sss=.2), mat('sponge', C('eec27c'), .8, bump=40), mat('berry', C('e5303a'), .18, coat=.6, sss=.2)
        gn, pl, sd = mat('leaf', C('6fae45'), .5), mat('plate', C('bfe0ea'), .2, coat=.5), mat('sdd', C('ffd98a'), .4)
        L = [cyl((0, 0, .015), .33, .03, pl, bev=.012), cyl((0, 0, .075), .235, .09, ck), cyl((0, 0, .13), .24, .03, pk), cyl((0, 0, .185), .235, .08, ck), cyl((0, 0, .245), .247, .06, wt, bev=.025)]
        for i in range(10):
            b = 2*math.pi*i/10; L.append(ball((.205*math.cos(b), .205*math.sin(b), .285), (.05, .05, .042), wt, seg=20)); L.append(ball((.24*math.cos(b+.3), .24*math.sin(b+.3), .225), (.036, .02, .05), wt, R=rot(0, 0, math.degrees(b+.3)+90), seg=16))
        for bx, by, k in ((0, -.085, 1), (-.09, .04, .9), (.09, .04, .95)):
            zc = .345; L.append(sdfmesh(lambda q: M.ell(q, (0, 0, .01), (.072, .072, .085))+.25*np.clip(-q[:, 2], 0, 1)*np.hypot(q[:, 0], q[:, 1]), (-.1, -.1, -.11), (.1, .1, .12), rd)); L[-1].location = (bx, by, zc); L[-1].rotation_euler = (math.pi, 0, 0); L[-1].scale = (k,)*3
            for h in range(9): d = V(math.cos(h*2.4)*.8, math.sin(h*2.4)*.8, -.5+h*.11); d /= np.linalg.norm(d); L.append(ball(V(bx, by, zc-.005)+d*V(.072, .072, .085)*k, (.006, .006, .009), sd, seg=8))
            for h in range(5): b = h*1.257; L.append(ball((bx+.028*math.cos(b), by+.028*math.sin(b), zc+.078*k), (.03, .013, .008), gn, R=rot(0, 12, math.degrees(b)), seg=12))
        cake = group('cake', L); pcol = [d for d in pup.parts if d['o'].type == 'CURVES' and d['arm'] is None]
        def flap(t, who): return max([0]+[(.35+.6*abs(math.sin((t-a)*2*math.pi*2.6+.6)))*sm(t, a-.04, a+.05)*(1-sm(t, a+d-.05, a+d+.08)) for _, a, d, w, _t in TALK[2] if w == who])
        def animate(t):
            blk = lambda *at: any(abs(t-b) < .07 for b in at); sad = key(t, (0, 1), (2.55, 1), (2.7, .9), (5.75, .9), (5.95, 0)); joy = key(t, (0, 0), (6.05, 0), (6.25, 1), (8.0, 1), (8.4, 0)); hap = key(t, (0, 0), (13.8, 0), (14.3, 1))
            hop = joy*bz(t, 1.7)*.085+.05*key(t, (0, 0), (2.62, 0), (2.72, 1), (2.9, 0)); pup.root.location = PX+V(0, 0, hop)
            p = dict(br=.012*sin(t, .5), shut='⌒', pout=1 if sad > .5 else 0, smL=1 if sad > .5 else 0, smR=0, ear=joy*(.1-.24*bz(t+.1, 1.7)), wag=.14*sin(t, 3.4)*max(joy, hap*.8, key(t, (0, 0), (8.4, .3), (13, .3)) if t > 8.4 else 0))
            p['cheek1'] = p['cheek-1'] = .55*sad*(1-.6*float(flap(t, 'p') > .05))
            p['yaw'] = key(t, (0, 31), (1.95, 31), (2.2, 26), (2.55, 26), (2.74, -36), (3.28, -36), (3.5, 35), (4.9, 35), (5.35, 12), (5.7, -4), (5.95, -6), (8.3, 0), (8.9, -20), (9.7, -30), (11.4, -36), (13.6, -32), (14.2, -10))
            p['nod'] = key(t, (0, -5), (2.55, -5), (2.74, 3), (3.28, 3), (3.5, -9), (4.9, -9), (5.5, 13), (6.0, 15), (6.25, -4), (8.0, -4), (8.6, 4), (9.9, 0)); p['roll'] = joy*6*sin(t, .85)+key(t, (0, 4), (2.5, 4), (2.74, 0), (3.5, 5), (5.2, 0), (9.6, 0), (10.0, -9), (11.5, -9), (12.9, -4), (13.1, 9), (13.7, 9), (14.3, -15))
            p['lean'] = key(t, (0, 5), (2.55, 5), (2.74, -5), (3.28, -5), (3.5, 6), (5.0, 6), (5.6, 0), (9.6, 0), (10.1, -4), (13.6, -3), (14.3, -9)); p['jump'] = 0
            p['lid'] = 1.72 if (6.95 < t < 7.75 or t > 13.95 or blk(1.6, 4.35, 5.62, 9.0, 11.55, 12.6)) else 0; p['open'] = max(flap(t, 'p'), .75*key(t, (0, 0), (5.95, 0), (6.05, 1), (6.3, 0)))
            real = key(t, (0, 0), (14.25, 0), (14.7, 1)); c = dict(br=.012*sin(t+.3, .4), angry=-13*real, smL=real*.95, smR=real*.95, open=flap(t, 'c')*.75)
            c['blush'] = round(float(key(t, (0, 0), (6.6, 0), (7.4, .35), (11.0, .35), (11.6, 1.35))), 2)
            c['lid'] = key(t, (0, 1.0), (2.62, 1.0), (2.74, .72), (3.2, .72), (3.4, 1.0), (11.15, 1.0), (11.3, .55), (11.9, .55), (12.1, .95), (13.2, .95), (13.35, .6), (13.8, .6), (14.0, 1.0))
            if blk(1.2, 3.75, 7.1, 9.3, 12.45) or real > .8: c['lid'] = 1.72; c['shut'] = '⌒'
            c['yaw'] = key(t, (0, 0), (2.62, 0), (2.76, -10), (3.4, -10), (3.7, 24), (4.05, 24), (4.3, -20), (4.65, -14), (5.2, 14), (5.7, 20), (7.9, 20), (8.4, -24), (9.9, -24), (10.6, -20), (11.2, -20), (11.35, 4), (11.75, 4), (12.0, -34), (13.2, -34), (13.4, -10), (13.8, -6), (14.5, 6)); c['roll'] = key(t, (0, 0), (2.62, 0), (2.76, -5), (3.3, 0), (4.1, 0), (4.35, -4), (4.9, 0), (14.2, 0), (14.6, 5)); c['nod'] = key(t, (0, 0), (4.0, 0), (4.3, 9), (5.3, 5), (5.8, 0), (11.8, 0), (12.1, -6), (13.3, -4), (13.6, 0))
            c['lean'] = key(t, (0, 0), (4.0, 0), (4.3, -7), (4.6, -5), (5.0, 2), (5.35, 5), (5.75, 0))
            x = key(t, (0, -2.35), (4.25, -2.35), (4.72, -.78), (4.92, -.72), (5.4, .2)); cake.location = (x, -1.06, .05); cake.rotation_euler = (0, 0, .5*x); cake.scale = (1.12,)*3
            g1 = key(t, (0, 0), (4.05, 0), (4.3, 1), (4.75, 1), (5.0, 0)); g2 = key(t, (0, 0), (4.72, 0), (4.95, 1), (5.42, 1), (5.75, 0)); c['thin'] = 1-.25*max(g1, g2)
            for sg, k, tx in ((-1, g1, max(x, -1.5)-.2), (1, g2, x-.33)):
                if k > .001: c['arm%d' % sg] = cat.arm[sg][1]*(1-k)+cat.local((tx, -.98, .27))*k+V(0, -.1, .18)*float(math.sin(math.pi*k))
            cat.pose(c); R = rot(0, c.get('lean', 0), 0) @ cat.headxf(c); pup.pose(p, squish_ball(cat.world(V(0, 0, 1.36), c), (.72, .59, .54), R))
    if ep == 'duo':
        def animate(t): cat.pose(dict(lid=1.0, roll=-2)); pup.pose(dict(roll=-7, lean=-3, ear=.04), squish_ball(CX+V(0, 0, 1.36), (.72, .59, .54)))
    camera(W=W, spp=SPP, ex=-.05 if ep in ('1', 'duo') else .12); S.cycles.max_bounces = S.cycles.transmission_bounces = 20 if ep == '1' else 26; R = S.render
    if ep == 'duo': animate(0); R.filepath = OUT; bpy.ops.render.render(write_still=True); sys.exit()
    todo = [int(x) for x in a[5].split(',')] if len(a) > 5 else sorted(set(frames(int(ep)))); os.makedirs(OUT, exist_ok=True)
    for i in todo:
        f = os.path.join(OUT, f'{i:04d}.png')
        if os.path.exists(f): continue
        if not os.path.exists(OUT+'/bg.png') and len(a) <= 5: R.use_border = False; animate(0); R.filepath = OUT+'/bg.png'; bpy.ops.render.render(write_still=True)
        R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, .2, .76
        t0 = time.time(); animate(i/24); R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} {time.time()-t0:.1f}s', flush=True)
