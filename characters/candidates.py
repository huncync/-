"""새 캐릭터 후보. 사용법: python candidates.py <penguin|cat|puppy|panda> <출력.png> [가로] [샘플]"""
import sys
from rig import *
from make_characters import mirror, mask, mask2, mix, character, eye, front_curve, cast, grad, MOUTH, HAIR, build, fur
BOX = ((-1.5, -1.2, -.1), (1.5, 1, 2.6)); root = None; SPLIT = False; INFO = {}; STAND = None
def legs_of(arms, style, n):
    for sg in (1, -1):
        before = {o.name for o in root.children}; character([a for a in arms if a[0][0]*sg > 0], style, n, BOX, root)
        for o in root.children:
            if o.name not in before: o['arm'] = sg
base = lambda p, c, L: (np.tile(C(c), (len(p), 1)), np.full(len(p), L))
def near_eye(p, x, y, z, r): return np.clip((np.minimum(np.linalg.norm(p-V(x, y, z), axis=1), np.linalg.norm(p-V(-x, y, z), axis=1))-r*.6)/.18, .3, 1)
def surf(f, x, z): return cast(f, [[x, -3, z]], [0, 1, 0])[0]
def ringpts(f, z, off, tilt=0, n=60, half=np.pi):
    a = np.linspace(-half, half, n); d = np.c_[np.sin(a), -np.cos(a), np.zeros(n)]; z = z-tilt*np.cos(a)
    return cast(f, np.c_[d[:, 0]*2, d[:, 1]*2, z], -d)+d*off
def pad(p, c, r, s=.2): return mask2(p, c, r, s)

def curve_pts(f, pt, off): p = cast(f, [[x, -3, z] for x, z in pt], [0, 1, 0]); return p+grad(f, p)*off
def curve_obj(f, pt, rad, off): o = tube(curve_pts(f, pt, off), rad, MOUTH, root); return o

def penguin():
    P = [((0, 0, 1.38), (.58, .51, .49), None, .1)]+mirror((.26, -.2, 1.25), (.3, .3, .26), k=.12)+[((0, .04, .58), (.6, .54, .6), None, .12)]
    P += mirror((.6, -.12, .72), (.09, .19, .36), (-12, -24, 0), .05)
    def style(p):
        c, L = base(p, 'a9b2bd', .125); c = mix(c, C('eef0f2'), mask(p, (0, -.6, .5), (.46, .55, .5), .5))
        hd = sm(p[:, 2], 1.0, 1.12); c = mix(c, C('363c47'), hd); L = L*(1-.35*hd)
        fc = np.maximum(mask2(p, (.22, -.5, 1.37), (.27, .4, .27), .15), mask(p, (0, -.55, 1.18), (.34, .4, .17), .15)); c = mix(c, C('fffdf8'), fc*hd); L *= 1-.3*fc*hd
        c = mix(c, C('ff9d92'), mask2(p, (.36, -.45, 1.2), (.13, .3, .09), .9)*.75); fl = mask2(p, (.66, -.12, .7), (.17, .3, .42), .3)*(np.abs(p[:, 0]) > .5); c = mix(c, C('5b6472'), fl*(1-hd)); L *= 1-.4*fl
        return c, L*near_eye(p, .23, -.45, 1.4, .09)
    f = character(P, style, 430000, BOX, root); og = mat('og', C('f5a13c'), .4, coat=.3, sss=.1)
    for s in (1, -1): eye(f, s*.235, 1.4, .09, root)
    q = surf(f, 0, 1.27); ball(q+V(0, -.045, .012), (.085, .1, .036), og, root, rot(10, 0, 0)); ball(q+V(0, -.02, -.022), (.062, .07, .022), mat('og2', C('d97f28'), .5), root)
    for s in (1, -1):
        for a in (-24, 0, 24): ball((s*.25+.1*math.sin(math.radians(a+s*8)), -.62-.06*math.cos(math.radians(a)), .045), (.055, .13, .045), og, root, rot(0, 0, a+s*8))
    kn = mat('knit', C('e0483f'), .95, bump=38, sheen=.6); R = ringpts(build(P[:-2]), 1.0, .1, .05)
    for dz in (-.055, .055): tube(R*V(1.02, 1.02, 1)+V(0, 0, dz), .085, kn, root)
    e = surf(f, .24, .95)
    for i, x in enumerate((-.055, .055)): tube([e+V(x, -.12, .05), e+V(x+.03, -.17, -.15), e+V(x+.05, -.16, -.36)], .07, kn, root)
    for i in range(7): tube([e+V(-.06+.04*i, -.17, -.38), e+V(-.06+.043*i, -.18, -.5)], .013, mat('fr', C('fff0dc'), .9), root)

def cat():
    P = [((0, 0, 1.36), (.68, .55, .5), None, .1)]+mirror((.36, -.24, 1.2), (.33, .3, .26), k=.14)
    P += mirror((.42, .02, 1.78), (.2, .1, .18), (0, 22, 0), .06)+mirror((.5, .02, 1.95), (.1, .06, .23), (0, 20, 0), .07)
    P += mirror((.455, -.08, 1.83), (.095, .05, .17), (0, 20, 0), -.03)+mirror((.085, -.55, 1.16), (.13, .12, .1), k=.05)
    P += [((0, .05, .56), (.55, .5, .58), None, .14)]+mirror((.5, -.12, .28), (.24, .36, .28), k=.08); A = mirror((.22, -.46, .42), (.15, .17, .42), (6, 4, 0), .06)+mirror((.24, -.62, .1), (.17, .22, .12), k=.05)
    if not SPLIT: P += A
    P += [((.72, -.1, .13), (.2, .2, .12), None, .05), ((.76, -.4, .12), (.13, .24, .115), None, .08), ((.6, -.68, .115), (.2, .13, .11), rot(0, 0, 30), .08)]
    if STAND: P, A = STAND(P)
    def style(p):
        c, L = base(p, '8f98a6', .07); D = C('5c6472')
        for x, w in ((0, .035), (.13, .032), (-.13, .032)): c = mix(c, D, np.clip(1-np.abs(p[:, 0]-x*(1+.6*(p[:, 2]-1.6)))/w, 0, 1)*sm(p[:, 2], 1.56, 1.64)*(p[:, 1] < .2)*(np.abs(p[:, 0]) < .3))
        for z in (1.2, 1.32): c = mix(c, D, np.clip(1-np.abs(p[:, 2]-z-.12*(np.abs(p[:, 0])-.6))/.028, 0, 1)*sm(np.abs(p[:, 0]), .46, .54))
        for z in (.35, .55, .75): c = mix(c, D, np.clip(1-np.abs(p[:, 2]-z)/.035, 0, 1)*sm(np.abs(p[:, 0]), .4, .48)*(p[:, 0] < .66)*.8)
        c = mix(c, D, (np.sin((p[:, 1]*1.2-p[:, 0]*.6)*22) > .45)*(p[:, 2] < .27)*(p[:, 0] > .56)*(p[:, 1] < -.1)*.9)
        w = np.maximum.reduce([mask(p, (0, -.6, 1.13), (.27, .3, .16)), mask(p, (0, -.62, .72), (.24, .35, .3), .4), mask2(p, (.24, -.7, .1), (.22, .32, .16)), mask(p, (0, -.6, 1.32), (.06, .3, .22), .6)])
        c = mix(c, C('fffaf3'), w); ie = mask2(p, (.46, -.09, 1.84), (.11, .09, .19)); c = mix(c, C('f3a7a3'), ie*.9); L *= 1-.6*ie; L *= 1-.4*mask(p, (0, -.65, 1.16), (.24, .3, .14))
        c = mix(c, C('ef9d9a'), mask2(p, (.44, -.45, 1.15), (.13, .3, .08), .9)*.45)
        return c, L*near_eye(p, .27, -.5, 1.38, .125)
    f = character(P, style, 430000, BOX, root)
    if SPLIT: legs_of(A, style, 45000)
    INFO.update(style=style, f=f, eyes=[]); am, pu = mat('iris', C('e8b23a'), .05, coat=1), mat('pup', C('120c0a'), .05, coat=1); keep = M.EYE
    M.EYE = am
    for s in (1, -1):
        c = eye(f, s*.27, 1.38, .13, root, lid=.3, lidcol=C('858e9c'), tilt=-13); INFO['eyes'].append(c); d = V(-s*.03, -1, -.05); d /= np.linalg.norm(d); ball(c+d*.066, (.062, .072, .082), pu, root)
    M.EYE = keep; q = surf(f, 0, 1.235); ball(q+V(0, -.01, 0), (.045, .032, .03), mat('ns', C('e98a86'), .35, coat=.4), root)
    front_curve(f, [(0, 1.205), (0, 1.185), (0, 1.165)], .009, MOUTH, root, .03); INFO['mouth'] = curve_obj(f, [(-.12, 1.105), (-.07, 1.15), (0, 1.165), (.07, 1.15), (.12, 1.105)], .0105, .032)
    INFO['smile'] = curve_pts(f, [(-.14, 1.2), (-.085, 1.145), (0, 1.16), (.085, 1.145), (.14, 1.2)], .034)
    wh = mat('whk', C('ffffff'), .5)
    for s in (1, -1):
        for i, (z, dz) in enumerate(((1.2, .05), (1.165, 0), (1.13, -.05))): q = surf(f, s*.2, z); tube([q, q+V(s*.22, -.06, dz*.6), q+V(s*.44, .0, dz*1.6-.03)], .0042, wh, root)
    tube(ringpts(f, .97, .055, .05), .035, mat('col', C('d8433b'), .5, coat=.2), root); q = surf(f, 0, .9); gd = mat('gold', C('f0bd45'), .22); gd.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .85
    ball(q+V(0, -.1, -.02), (.075,)*3, gd, root); tube([q+V(-.05, -.165, -.03), q+V(0, -.178, -.03), q+V(.05, -.165, -.03)], .008, MOUTH, root)

def puppy():
    P = [((0, 0, 1.36), (.6, .54, .53), None, .1)]+mirror((.26, -.25, 1.2), (.28, .28, .24), k=.12)+[((0, -.52, 1.18), (.2, .19, .14), None, .08)]
    P += mirror((.6, -.03, 1.27), (.13, .19, .36), (0, -10, 0), .06)+[((0, -.04, 2.07), (.1, .1, .15), None, .03)]
    P += [((0, .05, .56), (.53, .5, .55), None, .14)]+mirror((.47, -.15, .25), (.22, .34, .25), k=.08); A = mirror((.27, -.45, .4), (.15, .17, .36), (8, 5, 0), .06)+mirror((.3, -.6, .1), (.17, .23, .12), k=.05)
    if not SPLIT: P += A
    P += [((.56, .36, .72), (.15, .15, .27), rot(0, 38, 0), .08)]
    if STAND: P, A = STAND(P)
    def style(p):
        c, L = base(p, 'fffaf2', .15); er = mask2(p, (.63, -.05, 1.2), (.2, .3, .42), .4)*(np.abs(p[:, 0]) > .47); c = mix(c, C('f2d3a4'), er*.85)
        c = mix(c, C('ffa39a'), mask2(p, (.34, -.5, 1.2), (.12, .3, .08), .9)*.6); mz = mask(p, (0, -.65, 1.18), (.24, .28, .17), .5); L *= 1-.6*mz
        L *= 1-.75*np.exp(-((p[:, 2]-1.93)/.05)**2)*(np.hypot(p[:, 0], p[:, 1]+.03) < .24)
        return c, L*near_eye(p, .225, -.48, 1.39, .11)
    f = character(P, style, 480000, BOX, root)
    if SPLIT: legs_of(A, style, 45000)
    INFO.update(style=style, f=f, eyes=[eye(f, s*.225, 1.39, .108, root) for s in (1, -1)])
    q = surf(f, 0, 1.245); ball(q+V(0, -.02, .01), (.07, .05, .05), mat('ns', C('231815'), .2, coat=.7), root)
    front_curve(f, [(0, 1.2), (0, 1.175), (0, 1.15)], .01, MOUTH, root, .05); INFO['mouth'] = curve_obj(f, [(-.13, 1.165), (-.09, 1.13), (-.03, 1.13), (0, 1.15), (.03, 1.13), (.09, 1.13), (.13, 1.165)], .011, .055)
    INFO['smile'] = curve_pts(f, [(-.1, 1.085), (-.07, 1.118), (-.035, 1.138), (0, 1.145), (.035, 1.138), (.07, 1.118), (.1, 1.085)], .058)  # 삐진 입
    q = surf(f, 0, 1.09); INFO['tongue'] = ball(q+V(0, -.055, -.01), (.05, .028, .075), mat('tg', C('f3817f'), .3, coat=.4, sss=.3), root, rot(-14, 0, 0))
    rb = mat('bead', C('e8382f'), .12, coat=.8)  # 빨간 방울 머리끈
    for sg in (1, -1): ball((sg*.115, -.2, 1.965), (.088,)*3, rb, root)
    bl = mat('bib', C('ffc23c'), .9, bump=60, sheen=.5); R = ringpts(f, .95, .17, .04, half=1.05); tube(R, .06, bl, root)
    n = 30; v = []
    for i in range(n+1):
        for j in range(n+1): u, w = i/n*2-1, j/n; x = u*.34*(1-w); z = .95-.4*w; q = surf(f, x, z); v.append(q+V(0, -.2-.02*math.sin(u*6)*(1-w), 0))
    me = mesh('bandana', v, [(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)], bl, root); so = me.modifiers.new('s', 'SOLIDIFY'); so.thickness = .025

def panda():
    P = [((0, 0, 1.36), (.68, .55, .5), None, .1)]+mirror((.38, -.2, 1.2), (.34, .3, .27), k=.14)+mirror((.5, .03, 1.8), (.2, .11, .2), (0, 24, 0), .06)+mirror((.52, -.08, 1.82), (.12, .055, .12), (0, 24, 0), -.04)
    P += [((0, -.52, 1.2), (.19, .17, .125), None, .07), ((0, .05, .56), (.55, .5, .56), None, .12)]+mirror((.76, -.2, 1.02), (.15, .16, .36), (-10, 38, 0), .07)
    P += mirror((.34, -.55, .2), (.19, .24, .21), (8, 0, 12), .07)
    T = [((.5, .3, .25), .2), ((.78, .22, .27), .21), ((1.0, .12, .42), .21), ((1.12, .06, .65), .19), ((1.13, .04, .86), .14)]; P += [(c, (r, r, r), None, .1) for c, r in T]
    def style(p):
        c, L = base(p, 'c1602c', .095); dk, wt = C('3b2420'), C('fff6ea'); tl = (p[:, 0] > .62)*(p[:, 1] > -.12)*(p[:, 2] < 1.02)*((p[:, 0] > .95) | (p[:, 2] < .6))
        be = mask(p, (0, -.45, .5), (.5, .55, .52), .3)*(1-tl); c = mix(c, dk, be)
        t = np.arctan2(p[:, 2]-.75, 1.0-p[:, 0]+.25); c = mix(c, C('f0b77e'), tl*(np.sin((p[:, 2]*1.1+p[:, 0]*.75)*17) > .15)); L = L*(1+.35*tl)
        am = mask2(p, (.76, -.2, 1.02), (.3, .3, .5), .2)*(np.abs(p[:, 0]) > .6)*(1-tl)*(p[:, 2] > .72)*(np.abs(p[:, 0])*.8+p[:, 2]*.3 > .84)
        c = mix(c, dk, am*(np.abs(p[:, 0]) > .66)); lg = mask2(p, (.34, -.6, .2), (.25, .34, .26), .3); c = mix(c, dk, lg)
        hd = p[:, 2] > 1.0; w = np.maximum.reduce([mask(p, (0, -.65, 1.17), (.24, .32, .15), .25), mask2(p, (.45, -.4, 1.2), (.17, .35, .17), .3), mask2(p, (.24, -.45, 1.6), (.12, .3, .065), .5), mask2(p, (.52, -.08, 1.84), (.19, .1, .19), .25)])*hd*(1-am)
        c = mix(c, wt, w); ie = mask2(p, (.52, -.05, 1.82), (.1, .1, .1), .3); c = mix(c, dk, ie); L *= 1-.5*ie
        tr = np.clip(1-np.abs(np.abs(p[:, 0])-(.27+.1*(1.38-p[:, 2])*2))/.055, 0, 1)*sm(-p[:, 2], -1.34, -1.24)*(p[:, 2] > 1.02)*(p[:, 1] < -.3); c = mix(c, C('8f3f1f'), tr*.95*hd)
        pdm = np.maximum(pad(p, (.93, -.38, 1.24), (.075, .14, .075)), np.maximum.reduce([pad(p, (.93+dx, -.36, 1.24+dz), (.035, .14, .035)) for dx, dz in ((-.06, .1), (.02, .125), (.095, .1))]))
        ft = np.maximum(pad(p, (.35, -.8, .18), (.1, .2, .095)), np.maximum.reduce([pad(p, (.35+dx, -.78, .18+dz), (.04, .2, .04)) for dx, dz in ((-.09, .12), (0, .155), (.09, .12))]))
        k = np.maximum(pdm, ft); c = mix(c, C('ef9c8f'), k); L = L*(1-.75*k); L *= 1-.5*mask(p, (0, -.65, 1.2), (.22, .3, .16))
        return c, L*near_eye(p, .25, -.5, 1.4, .115)
    f = character(P, style, 540000, BOX, root)
    for s in (1, -1): eye(f, s*.25, 1.4, .118, root)
    q = surf(f, 0, 1.265); ball(q+V(0, -.012, 0), (.062, .045, .042), mat('ns', C('231815'), .22, coat=.7), root)
    q = surf(f, 0, 1.13); ball(q+V(0, .0, .0), (.075, .045, .062), mat('om', C('7a2a2c'), .6), root); ball(q+V(0, -.022, -.03), (.045, .028, .026), mat('tg', C('f3817f'), .35, coat=.3), root)

if __name__ == '__main__':
    KIND, OUT = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 540; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 24; root = empty(KIND)
    dict(penguin=penguin, cat=cat, puppy=puppy, panda=panda)[KIND]()
    bg = {'penguin': 'a9cbe6', 'cat': 'f2bfa0', 'puppy': 'f7c56b', 'panda': 'a9cfa3'}[KIND]
    n = 24; t = np.linspace(0, np.pi/2, n); y = np.r_[-9, 4.6+1.4*np.sin(t), 6]; z = np.r_[0, 1.4-1.4*np.cos(t), 9]  # 이음새 없는 스튜디오 배경
    mesh('bg', [(x, a, b) for a, b in zip(y, z) for x in (-9, 9)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(y)-1)], mat('bgm', C(bg), .95))
    lights([((-3.4, -3.8, 4.2), 300, (1, .94, .86), 2.6), ((3.8, -3.2, 2.4), 150, (1, .95, .9), 3), ((2.8, 3.6, 4.6), 420, (1, .9, .75), 1.2), ((-3, 3.4, 3.8), 260, (.9, .95, 1), 1.2)], ((.85, .87, .9), .45))
    root.rotation_euler = (0, 0, math.radians(-5 if KIND == 'cat' else 4)); camera(y=-7.4, z=1.6, tz=1.03, W=W, spp=SPP, ex=.3 if KIND == 'puppy' else -.05); S.render.resolution_y = W*4//3; S.cycles.max_bounces = S.cycles.transmission_bounces = 28; S.render.filepath = OUT; bpy.ops.render.render(write_still=True)
