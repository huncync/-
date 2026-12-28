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
    from pets import *
    a = sys.argv; ep, OUT = a[1], a[2]; W = int(a[3]) if len(a) > 3 else 720; SPP = int(a[4]) if len(a) > 4 else 8
    wall('f1dfcb', 'cfe6fb', 1.45, 'f7ecd9'); lights(DAY+[((1.6, -5.5, 1.6), 170, (1, .97, .93), 2)], ((.84, .84, .86), .6)); so = mat('sofa', C('6fa39b'), .9, bump=70, sheen=.5)
    box((0, -.3, -.2), (2.3, 1.15, .245), so, .12)
    for x in (-1.12, 1.12): cushion((x, 1.05, .95), (1.18, .4, .95), so, (-8, 0, 0))
    for x in (-2.35, 2.35): box((x, -.1, .3), (.28, 1.2, .55), so, .2)
    cushion((1.72, .6, .55), (.5, .2, .5), mat('cu', C('f08f6e'), .9, bump=60), (-12, 14, 0)); wood('a87a50', 'd3a574', -.45)
    pic = mat('pf', C('c99a6a'), .5); box((-1.5, 4.1, 3.6), (.62, .05, .8), pic, .02); box((-1.5, 4.04, 3.6), (.52, .04, .7), mat('pp', C('fbf3e4'), .8), .01)
    for x, z, r_, h in ((-1.62, 3.5, .2, '8f98a6'), (-1.4, 3.62, .22, 'e6eef5'), (-1.25, 3.5, .15, 'e6eef5')): ball((x, 3.98, z), (r_, .02, r_*.8), mat('cl'+str(x), C(h), .9))
    SET = {o.name for o in bpy.data.objects}; MT = os.environ.get('MATTE')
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
    if MT: import matte; animate(0); matte.plate(SET, R, OUT+'/plate_wide.png'); matte.arm(SET, S)
    for i in todo:
        f = os.path.join(OUT, f'{i:04d}.png')
        if os.path.exists(f): continue
        if not MT and not os.path.exists(OUT+'/bg.png') and len(a) <= 5: R.use_border = False; animate(0); R.filepath = OUT+'/bg.png'; bpy.ops.render.render(write_still=True)
        R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, .2, .76
        t0 = time.time(); animate(i/24); R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} {time.time()-t0:.1f}s', flush=True)
