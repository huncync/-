"""먹구·뭉게 3~10화. 사용법: python sitcom.py <화> <출력폴더> [가로] [샘플] [프레임,쉼표]   대본 story.py, 연기 acts.py"""
import sys, os, time
from story import EP, cam
from acts import ACT
def frames(ep):   # 동작이 바뀌는 순간은 2프레임, 나머지는 3프레임마다 새 그림. 컷이 바뀌는 순간은 반드시 새 그림
    mv = [(k[0]-.02, k[0]+(k[2] if len(k) > 2 else .28)) for w in 'pc' for k in ACT[ep][w] if k[0] > 0]; cut = {round(a*24) for a, _ in EP[ep]['cuts']}; out = []; last = 0
    for i in range(round(EP[ep]['len']*24)):
        n = 2 if any(a <= i/24 < b for a, b in mv) else 3
        if i in cut or i-last >= n or i == 0: last = i
        out.append(last)
    return out
if __name__ == '__main__':
    import make_characters as M
    fur0 = M.fur
    def fur(root, nrm, col, length, m, parent=None, **k):   # 카메라에 안 보이는 뒤쪽 털은 만들지 않음
        z, y = root[:, 2], root[:, 1]; ok = y < M.np.where(z > .92, .32, .12); L = length[ok] if M.np.ndim(length) else length
        return fur0(root[ok], nrm[ok], col[ok], L, m, parent, **k)
    M.fur = fur
    import candidates as K; K.fur = fur
    from pets import *
    a = sys.argv; ep, OUT = int(a[1]), a[2]; W = int(a[3]) if len(a) > 3 else 640; SPP = int(a[4]) if len(a) > 4 else 6; E = EP[ep]; night = ep in (6, 10)
    PAL = {3: ('f4d9d3', 'e2a9a0', 'fff3ee', 'f6d58a'), 4: ('f3e2b8', '7fa3c4', 'fff6e0', 'f3a27a'), 5: ('ddd6ee', 'a895cf', 'f6f1ff', 'f7c6d3'), 6: ('5a628a', '47608f', '7d86b5', 'e8b06a'), 7: None, 8: ('dfe6d2', 'c98f73', 'f7f5ea', '8fb08a'), 9: ('cfe3ee', 'eac77a', 'f8fcff', 'ef9a86'), 10: ('b98d72', '8c5a52', 'e0bfa2', 'e7b85f')}[ep]
    if ep == 7:   # 눈 오는 저녁 공원 벤치
        g_ = np.random.default_rng(5); quad([(-14, 15, -4), (14, 15, -4), (14, 15, 14), (-14, 15, 14)], mat('sky7', C('7f97c9'), emit=.62)); sn, wd = mat('snow', C('f4f8ff'), .8, bump=30, sss=.2), mat('bench', C('9a6240'), .6)
        for i in range(9): x = -4.6+i*1.15+g_.uniform(-.2, .2); r_ = g_.uniform(.8, 1.2); cyl((x, 9+i % 3, .5), .1, 2, mat('trk', C('6b5145'), .9)); [ball((x+dx, 9+i % 3, 1.7+dz), (r_*k,)*3, mat('tr7', C('dfe9fb'), .9, bump=40), seg=24) for dx, dz, k in ((0, 0, 1), (.3, .8, .75), (-.1, 1.4, .5))]
        for _ in range(26): ball((g_.uniform(-3.4, 3.4), 7, g_.uniform(1.4, 5.8)), (.055,)*3, mat('bk7', C('ffd48a'), emit=9), seg=12)
        for _ in range(170): r_ = g_.uniform(.012, .026); ball((g_.uniform(-2.4, 2.4), g_.uniform(1.4, 5), g_.uniform(.6, 5.6)), (r_,)*3, mat('fl', V(1, 1, 1), emit=1.3), seg=8)
        for y in (-1.0, -.55, -.1, .35): box((0, y, -.02), (2.3, .2, .065), wd, .03)
        for z in (.55, .98, 1.41): box((0, .74+z*.06, z), (2.3, .06, .17), wd, .03, (-6, 0, 0))
        cushion((0, .84, 1.64), (2.3, .14, .1), sn); quad([(-9, -9, -.5), (9, -9, -.5), (9, 15, -.5), (-9, 15, -.5)], sn); lights([((-3.4, -3.8, 4), 330, (1, .88, .74), 2.4), ((3.8, -3.2, 2.4), 170, (.85, .92, 1), 3), ((2.6, 2.6, 4), 330, (.7, .82, 1), 1.4), ((1.6, -5.5, 1.6), 130, (1, .95, .9), 2)], ((.62, .7, .86), .55))
    else:
        w_, sf, cu, pl_ = PAL; wall(w_, '1b2550' if night else 'cfe6fb', .5 if night else 1.45, cu, bokeh=night); so = mat('sofa', C(sf), .9, bump=70, sheen=.5)
        lights(([((-3.4, -3.6, 4.2), 300, (1, .84, .66), 2.2), ((3.8, -3.2, 2.2), 150, (1, .9, .82), 3), ((2.6, 2.8, 3.8), 210, (.55, .7, 1), 1.4), ((1.2, -5.5, 1.2), 190 if ep == 6 else 130, (.72, .84, 1) if ep == 6 else (1, .93, .85), 2)] if night else DAY+[((1.7, -5.5, 1.7), 260, (1, .98, .95), 2)]), ((.6, .62, .76), .42) if night else ((.84, .84, .86), .6))
        box((0, -.3, -.2), (2.3, 1.15, .245), so, .12)
        for x in (-1.12, 1.12): cushion((x, 1.05, .95), (1.18, .4, .95), so, (-8, 0, 0))
        for x in (-2.35, 2.35): box((x, -.1, .3), (.28, 1.2, .55), so, .2)
        cushion((1.72, .6, .55), (.5, .2, .5), mat('cu', C(pl_), .9, bump=60), (-12, 14, 0)); wood('a87a50', 'd3a574', -.45)
        pic = mat('pf', C('c99a6a'), .5); box((-1.5, 4.1, 3.6), (.62, .05, .8), pic, .02); box((-1.5, 4.04, 3.6), (.52, .04, .7), mat('pp', C('fbf3e4'), .8), .01); ball((-1.5, 3.98, 3.5), (.26, .02, .26), mat('ppc', C(pl_), .9))
    SET = {o.name for o in bpy.data.objects}; MT = os.environ.get('MATTE')
    CX, PX = V(-.7, .08, .05), V(.76, -.08, .05); cat, pup = Pet('cat', CX), Pet('puppy', PX, .92); sin = lambda t, f_: math.sin(t*2*math.pi*f_)
    # ---- 소품 ----
    prop = {}
    if ep == 4:
        red, rc, eg, yk, pl = mat('sauce', C('a81406'), .16, coat=.6), mat('ricec', C('d9502c'), .3, coat=.4, sss=.2), mat('egg', C('fffaf0'), .35, sss=.2), mat('yolk', C('f79a10'), .5), mat('bowl4', C('f7f2e8'), .2, coat=.5); n = 40; pr = [(0, .02), (.2, .02), (.33, .1), (.4, .2), (.37, .2), (.3, .11), (0, .1)]
        L = [mesh('bw', [(r*math.cos(b), r*math.sin(b), z) for r, z in pr for b in np.linspace(0, 2*np.pi, n, False)], [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(pr)-1) for j in range(n)], pl), cyl((0, 0, .15), .345, .03, red)]; q = np.random.default_rng(6)
        for i in range(17): b, r = q.uniform(0, 6.28), .25*q.random()**.5; L.append(tube([(r*math.cos(b)-.08*math.cos(k), r*math.sin(b)-.08*math.sin(k), .2+.02*(i % 4)) if s_ else (r*math.cos(b)+.08*math.cos(k), r*math.sin(b)+.08*math.sin(k), .2+.02*(i % 4)) for k in [q.uniform(0, 3.14)] for s_ in (0, 1)], .034, rc))
        for ex_, ey in ((-.1, -.14), (.13, -.06)): L += [ball((ex_, ey, .27), (.085, .07, .06), eg, seg=32), ball((ex_, ey-.025, .295), (.045, .04, .042), yk, seg=24)]
        for i in range(12): b, r = q.uniform(0, 6.28), .27*q.random()**.5; L.append(cyl((r*math.cos(b), r*math.sin(b), .3), .018, .02, mat('gnn', C('6fb043'), .5)))
        prop['bowl'] = group('bowl', L)
    if ep == 5: prop['f1'], prop['s1'], x_ = fries(); x_.hide_render = True; prop['f2'], prop['s2'], x2 = fries(); x2.hide_render = True
    if ep == 6:
        wt, rd = mat('pw', C('fff3df'), .5), mat('prd', C('dc4436'), .5); L = [cyl((0, 0, .2), .17, .4, wt, r2=.23)]+[tube([(.172*math.cos(b), .172*math.sin(b), .01), (.231*math.cos(b), .231*math.sin(b), .39)], .022, rd) for b in np.linspace(0, 6.283, 13)[:-1]]; q = np.random.default_rng(1); pc = [mat('pop0', C('fff1cc'), .7, bump=60, sss=.2), mat('pop1', C('ffdf96'), .7, bump=60, sss=.2)]
        for i in range(60): b, r = q.uniform(0, 6.28), .2*q.random()**.5; L.append(ball((r*math.cos(b), r*math.sin(b), .42+.09*(1-(r/.2)**2)*q.random()), (.042, .038, .036), pc[i % 2], seg=12))
        prop['pop'] = group('pop', L)
    if ep == 10:
        hr = lambda q: M.smin(M.ell(q, (.1, 0, .03), (.13, .1, .21), rot(0, 38, 0)), M.ell(q, (-.1, 0, .03), (.13, .1, .21), rot(0, -38, 0)), .02); h_ = sdfmesh(hr, (-.4, -.16, -.32), (.4, .16, .36), mat('heart', C('d4122f'), .16, coat=.7, sss=.15)); prop['h'] = h_
    # ---- 연기 ----
    BASE = dict(p=dict(yaw=0, nod=0, roll=0, lean=0, sad=0, joy=0, hop=0, hap=0, doze=0, reach=0, chew=0, puff=0, shiver=0), c=dict(yaw=0, nod=0, roll=0, lean=0, lid=1., smile=0, blush=0, reach=0))
    def track(w, t):
        v = dict(BASE[w])
        for k in ACT[ep][w]:
            if t < k[0]: break
            u = 1 if k[0] == 0 else float(sm(t, k[0], k[0]+(k[2] if len(k) > 2 else .28)))
            for n_, q in k[1].items(): v[n_] = v[n_]*(1-u)+q*u
        return v
    def flap(t, who): return max([0]+[(.35+.6*abs(math.sin((t-b)*2*math.pi*2.6+.6)))*sm(t, b-.04, b+.05)*(1-sm(t, b+d-.05, b+d+.08)) for _, b, d, w, _t, _s in E['talk'] if w == who])
    blink_at = {w: [x for x in np.cumsum(np.random.default_rng(ep*7+(w == 'c')).uniform(1.5, 3.1, 14)) if x < E['len']] for w in 'pc'}
    CUT = [c for c, _ in E['cuts']]
    def blk(w, t): return any(0 <= t-b < .12 for b in blink_at[w])
    REACH = {4: (-1.15, -.98, .3), 5: (-1.1, -.98, .3), 7: (.03, -.98, .3)}; F1 = V(-.62, -1.12, .05)
    def animate(t):
        P, Q = track('p', t), track('c', t); hop = max(P['joy']*abs(sin(t, 1.7))*.085, P['hop']*abs(sin(t, 1.25))*.05); pup.root.location = PX+V(.012*P['shiver']*sin(t, 7.7), 0, hop)
        sad = P['sad'] > .5; fp, fc = flap(t, 'p'), flap(t, 'c'); joy = P['joy']; p = dict(br=.012*sin(t, .5), pout=int(sad), smL=int(sad), smR=0, ear=joy*(.1-.24*abs(sin(t+.1, 1.7))), wag=.13*sin(t, 3.4)*max(joy, P['hap']*.7, P['hop'], .15*(not sad)), jump=0)
        p.update({k: P[k] for k in ('yaw', 'nod', 'lean')}); p['roll'] = P['roll']+joy*5*sin(t, .85); p['cheek1'] = p['cheek-1'] = (.55*P['sad']+.9*P['puff'])*(1-.5*float(fp > .05)); p['chew'] = P['chew']*abs(sin(t, 3))*.8
        p['shut'] = '‿' if P['doze'] > .5 else '⌒'; p['lid'] = 1.72 if P['hap'] > .5 or P['doze'] > .5 or blk('p', t) else 0; p['open'] = fp*(.6 if P['doze'] > .5 else 1)
        s_ = Q['smile']; c = dict(br=.012*sin(t+.3, .4), angry=-13*s_, smL=s_*.95, smR=s_*.95, open=fc*.75, lid=Q['lid'], blush=round(Q['blush'], 2)); c.update({k: Q[k] for k in ('yaw', 'nod', 'roll', 'lean')})
        if blk('c', t): c['lid'] = 1.72; c['shut'] = '‿'
        if s_ > .8: c['lid'] = 1.72; c['shut'] = '⌒'
        def reach(ch, sg, r, tx, d, th=.22):
            if r > .001: d['arm%d' % sg] = ch.arm[sg][1]*(1-r)+ch.local(tx)*r+V(0, -.1, .16)*float(math.sin(math.pi*r)); d['thin'] = 1-th*r
        if ep == 4: x = key(t, (0, -2.5), (11.35, -2.5), (11.75, -.85), (12.2, .02)); prop['bowl'].location = (x, -1.12, .05); prop['bowl'].scale = (1.12, 1.12, 1.4); prop['bowl'].rotation_euler = (0, 0, .5*x); r = Q['reach']; reach(cat, -1 if t < 11.85 else 1, r, (max(x, -1.45)-.36, -1.0, .27), c)
        if ep == 5:
            left = 24 if t < 4.35 else 16 if t < 6.35 else 7 if t < 8.35 else 0; kids = sorted(prop['s1'].children, key=lambda o: o.name)
            for i, o in enumerate(kids): o.hide_render = i >= left
            prop['f1'].location = prop['s1'].location = F1; x = key(t, (0, -2.6), (12.95, -2.6), (13.4, -1.15), (13.9, .1)); prop['f2'].location = prop['s2'].location = (x, -1.3, .05)
            for n_ in ('f1', 's1', 'f2', 's2'): prop[n_].scale = (1.25,)*3
            if t > 12.6: k = key(t, (12.6, 0), (12.9, 1)); prop['f1'].location = prop['s1'].location = F1+V(-1.5*k, 0, 0)
            reach(pup, -1, P['reach'], (-.32, -1.05, .5), p, .4); reach(cat, -1, Q['reach'], (max(x, -1.45)-.3, -1.1, .3), c)
        if ep == 6: prop['pop'].location = (.06, -1.12, .05); prop['pop'].scale = (1.05,)*3
        if ep == 7: reach(cat, 1, Q['reach'], (-.02, -.95, .3), c); reach(pup, -1, P['reach'], (.08, -.97, .42), p, .2)
        if ep == 10: k = key(t, (0, 0), (12.0, 0), (12.25, 1.2), (12.4, 1)); prop['h'].hide_render = bool(k < .02); prop['h'].scale = (max(k, .01)*.8*(1+.05*sin(t, 1.6)),)*3; prop['h'].location = (.02, -.45, 2.42+.03*sin(t, .8)); prop['h'].rotation_euler = (0, 0, .35*sin(t, .5))
        cat.pose(c); pup.pose(p, squish_ball(cat.world(V(0, 0, 1.36), c), (.72, .59, .54), rot(0, c.get('lean', 0), 0) @ cat.headxf(c)))
        return cam(ep, t)
    camera(W=W, spp=SPP, ex=.24 if ep not in (6, 7, 10) else .34); S.cycles.max_bounces = S.cycles.transmission_bounces = 18; R = S.render; co = S.camera; co.data.dof.focus_distance = 7.75
    CAMS = dict(wide=((0, -8.3, 1.95), (0, 0, 1.38), 85, (.2, .76)), cat=((-.42, -8.3, 1.75), (-.5, 0, 1.52), 138, (.0, .8)), pup=((.5, -8.3, 1.75), (.56, 0, 1.5), 138, (.0, .8)), two=((.06, -8.3, 1.8), (.06, 0, 1.5), 112, (.08, .8)))
    if ep == 10: CAMS['wide'] = (*CAMS['wide'][:3], (.2, .8))
    def shoot(name):
        l, tg, lens, b = CAMS[name]; co.location = l; co.rotation_euler = (Vector(tg)-Vector(l)).to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens; w = W if name == 'wide' else round(W*.875/9)*9; R.resolution_x = w; R.resolution_y = w*16//9; return b
    os.makedirs(OUT, exist_ok=True); todo = [int(x) for x in a[5].split(',')] if len(a) > 5 else sorted(set(frames(ep)))
    if os.environ.get('PLATE'):   # 7화: 캐릭터 없는 배경 두 장(눈 있음 / 눈 없음). assemble.py가 멈춘 눈을 지우고 내리는 눈을 그림
        for name in sorted({cam(ep, i/24) for i in todo}):
            animate(0); shoot(name); cat.root.location = pup.root.location = (0, -60, 0); R.use_border = False; fl = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('fl')]; print('눈송이', len(fl))
            for tag in ('A', 'B'):
                for o in fl: o.hide_render = tag == 'B'
                R.filepath = f'{OUT}/plate{tag}_{name}.png'; bpy.ops.render.render(write_still=True)
        sys.exit()
    if MT:
        import matte
        for name in sorted({cam(ep, i/24) for i in todo}): animate(0); shoot(name); matte.plate(SET, R, f'{OUT}/plate_{name}.png')
        matte.arm(SET, S)
    for i in todo:
        f = os.path.join(OUT, f'{i:04d}.png')
        if os.path.exists(f): continue
        t0 = time.time(); name = animate(i/24); b = shoot(name); t1 = time.time(); bg = f'{OUT}/bg_{name}.png'
        if not MT and not os.path.exists(bg) and len(a) <= 5: R.use_border = False; R.filepath = bg; bpy.ops.render.render(write_still=True)
        R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, *b; R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} {name} {t1-t0:.1f}+{time.time()-t1:.1f}s', flush=True)
