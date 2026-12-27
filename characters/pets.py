"""먹구·뭉게 몸체와 표정 조종. couple.py, sitcom.py 에서 사용."""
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
