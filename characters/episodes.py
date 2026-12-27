"""2~5화. 사용법: python episodes.py <화> <프레임폴더> [가로] [샘플] [프레임번호,쉼표로]
평소엔 1초 12장(인형 스톱모션 느낌), 빠른 동작 구간만 24장으로 렌더링. 만든 프레임은 건너뜀.
"""
import sys, os, time
LEN = {2: 7.0, 3: 6.5, 4: 6.5, 5: 6.5}
FAST = {2: [(0, .5), (2.1, 2.9), (4.4, 5.9)], 3: [(1.2, 1.7), (2.9, 3.7)], 4: [(2.0, 2.8)], 5: [(1.7, 2.3), (3.2, 3.7)]}
def frames(ep):
    """화면 프레임 번호 -> 실제 렌더링할 프레임 번호"""
    return [i if i % 2 == 0 or any(a <= i/24 < b for a, b in FAST[ep]) else i-1 for i in range(round(LEN[ep]*24))]

if __name__ == '__main__':
    import numpy as np
    from rig import *
    a = sys.argv; ep = int(a[1]); OUT = a[2]; W = int(a[3]) if len(a) > 3 else 720; SPP = int(a[4]) if len(a) > 4 else 8
    todo = [int(x) for x in a[5].split(',')] if len(a) > 5 else sorted(set(frames(ep))); os.makedirs(OUT, exist_ok=True)
    BX, HX = V(-.71, .12, .05), V(.8, -.14, .05)
    sin = lambda t, f: math.sin(t*2*math.pi*f)

    if ep == 2:   # 알람 끄는 법
        bear, ham = Char('bear', BX), Char('ham', HX)
        wall('e8d8c4', 'cfe6ff', 1.5, 'f3e3c8'); lights(DAY, ((.75, .8, .9), .55)); quad([(-9, -9, .0), (9, -9, .0), (9, 5, .0), (-9, 5, .0)], mat('bed', C('f4ece0'), .9))
        hb = mat('hb', C('8fa9a0'), .9, bump=60, sheen=.4)
        for i in range(-3, 4): cushion((i*.95, 1.75, 1.0), (.5, .22, 1.25), hb)
        pw = mat('pil', C('fffaf2'), .9, sheen=.3); cushion((-.85, .95, .95), (.95, .34, .7), pw, (-14, 0, 0)); cushion((.95, .85, .8), (.9, .34, .62), pw, (-14, 0, 0))
        n, m = 200, 170; X, Y = np.meshgrid(np.linspace(-3.4, 3.4, n), np.linspace(-5, -.38, m), indexing='ij')
        E = .58+.2*np.exp(-((X+.71)/.75)**2)-.05*np.exp(-((X-.05)/.2)**2); u = sm(Y, -1.9, -.55)
        Z = .3*(1-u)+E*u+.025*np.sin(X*5+Y*3)*(1-u*.6)+.018*np.sin(X*11-Y*5)*(1-u*.7)-.12*np.exp(-((X-.05)/.22)**2)*u
        def sheet(x, y): return float(Z[np.abs(X[:, 0]-x).argmin(), np.abs(Y[0]-y).argmin()])
        mesh('blanket', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(n-1) for j in range(m-1)], mat('blk', C('f0b99a'), .95, bump=45, sheen=.5))
        tube(np.c_[X[:, -1], Y[:, -1]-.05, Z[:, -1]+.02][::4], .075, mat('hem', C('fff6e9'), .95, bump=45, sheen=.4)); ck = clock(); c0 = V(.4, -1.12, 0); c0[2] = sheet(.4, -1.12)+.0
        def animate(t):
            b = dict(lid=1.72, roll=key(t, (0, 5), (5.6, 5), (6, 8)), nod=10, br=.018*sin(t, .42)); hold = V(-.02, -.8, .8)
            b['arm1'] = key(t, (0, bear.arm[1][1]), (5.55, bear.arm[1][1]), (5.75, (.8, -1.0, 1.2)), (5.92, (1.05, -.98, 1.0)), (7, (1.05, -.97, .98)))
            buz = key(t, (0, 0), (4.4, 0), (4.5, 1), (5.88, 1), (5.92, 0)); pressed = key(t, (0, 0), (5.84, 0), (5.96, 1), (7, 1))
            fr = round(t*24); jit = (1 if fr % 2 else -1)
            h = dict(br=.015*sin(t, .5)*(1-buz)); eat = key(t, (0, 0), (2.4, 0), (2.68, 1)); reach = key(t, (0, 0), (1.85, 0), (2.12, 1), (2.7, 1), (3.0, 0))
            h['lid-1'] = key(t, (0, 1.72), (1.0, 1.72), (1.2, .95), (2.2, .95), (2.35, .3), (2.9, .3), (3.3, 1.72)); h['lid1'] = key(t, (0, 1.72), (2.15, 1.72), (2.3, .3), (2.9, .3), (3.3, 1.72))
            h['shut'] = '⌒' if t > 3 else '‿'; h['angry'] = key(t, (0, 0), (1, 14), (2.2, 14), (2.4, 0))
            h['yaw'] = key(t, (0, 0), (1.1, 0), (1.35, -14), (2.1, -14), (2.4, 0)); h['nod'] = key(t, (0, 4), (1.8, 4), (2.1, 12), (2.35, -4), (2.8, 0), (3.4, 5))
            h['open'] = key(t, (0, 0), (2.2, 0), (2.38, 1.6), (2.6, 1.6), (2.72, 0)); h['cheek-1'] = key(t, (0, 0), (2.6, 0), (2.78, 1.9), (2.9, 1.45), (3.05, 1.6))+buz*jit*.3-pressed*.55
            h['cheek1'] = .25*h['cheek-1']; h['jx'] = buz*jit*.012; h['roll'] = buz*jit*1.6+key(t, (0, -2), (7, -2)); h['tw'] = 0
            hold = ham.mouth_world(h, V(0, -.16, -.22)); g = key(t, (0, c0), (2.1, c0), (2.4, hold), (2.68, ham.mouth_world(h, V(0, .12, -.02))))
            ring = t < 2.35; ck.location = g+V(jit*.012, 0, abs(sin(t, 3.2))*.07*(t < 2.05))*ring; ck.rotation_euler = (0, math.radians(jit*7)*ring, 0)
            k = 1.1*(1-.8*eat); ck.scale = (k, k, k)
            for o in ck.children: o.hide_render = bool(eat > .97)
            for sg in (1, -1):
                rest = V(sg*.15, -.74, .76); on = g-HX+V(sg*.2, .02, .16)*(1-.6*eat); h[f'arm{sg}'] = rest*(1-reach)+on*reach
            bear.pose(b); hb_ = head_ball(bear, b); sp = squish_ball(BX+V(*b['arm1'])+V(-.02, -.02, 0), (.15, .15, .15)) if t > 5.7 else None
            ham.pose(h, (lambda q: sp(hb_(q))) if sp else hb_)

    if ep == 3:   # 2027년엔 진짜 다이어트
        bear, ham = Char('bear', BX), Char('ham', HX)
        wall('f3efe6', 'd8ecff', 1.5, None); lights(DAY, ((.8, .84, .9), .55)); wood('b98556', 'dcae7c', 0.04, 1.6)
        sh = mat('shelf', C('c99a6a'), .5); box((-1.6, 3.9, 3.3), (1.2, .22, .05), sh); cols = ['e9785a', 'f4c95d', '7fb7a3', 'f7efe2', 'd98ca0']
        for i in range(5): cyl((-2.4+i*.42, 3.85, 3.35+.2+.03*(i % 3)), .14, .4+.06*(i % 3), mat(f'jar{i}', C(cols[i]), .4))
        cab = mat('cab', C('a9c2b4'), .5)
        for i in range(-4, 5): box((i*1.0, 3.7, .75), (.48, .3, .72), cab, .03)
        box((0, 3.7, 1.52), (5, .4, .05), mat('top', C('f7f2ea'), .3)); cyl((2.4, 3.6, 1.8), .2, .4, mat('pot', C('e08a62'), .6), r2=.25)
        for i in range(12): ball((2.4+.3*math.cos(i*2.4), 3.6, 2.2+.03*i), (.13, .05, .24), mat('pl', C('6fa35a'), .6), R=rot(0, 40*math.cos(i*2.4), 0), seg=16)
        sal = salad(); sal.location = (.86, -1.22, .05); d1, d2 = donut(), donut(True)
        flag = mat('flag', C('ff7d6b'), .7); tube([(.86, -1.2, .3), (.86, -1.2, .5), (.86, -1.2, .74)], .008, mat('st', C('f7efe2'), .6)); 
        mesh('fl', [(.86, -1.2, .74), (.86, -1.2, .6), (1.06, -1.2, .67)], [(0, 1, 2)], flag)
        ic = mat('ice', C('f27da6'), .22, coat=.6); q0 = next(d['q'] for d in ham.parts if d['o'].name.startswith('body')); g = np.random.default_rng(5); smear = []
        sp = [mat(f'cs{i}', C(h), .4) for i, h in enumerate(('fff3c4', '8fd6e8', 'ffd23f'))]
        def stick(x, z, sz, m, off, R=None):  # 볼록이 얼굴 표면에 붙이고 표정과 함께 움직이게 등록
            y = q0[np.hypot(q0[:, 0]-x, q0[:, 2]-z) < .035][:, 1].min()-off; o = ball((x, y, z), sz, m, ham.root, R, 20); o.name = 'body_icing'; q = pts(o)
            d = dict(o=o, q=q, arm=None, lid=None, eye=None, seed=False, w=np.ones(len(q)), b=np.zeros(len(q)))
            for sg in (1, -1): d['c', sg] = np.full(len(q), gauss(q, (sg*.42, -.3, .93), (.27, .3, .25)).mean())
            ham.parts.append(d); smear.append(o)
        for x, z, w, h in ((-.125, .985, .05, .036), (-.165, .945, .034, .03), (.115, .955, .042, .032), (.155, .985, .022, .02), (-.05, .895, .036, .024), (.03, .885, .026, .02)):
            stick(x, z, (w*1.25, .024, h*1.25), ic, .024)
            for _ in range(2 if w > .03 else 1): stick(x+g.uniform(-.5, .5)*w, z+g.uniform(-.4, .4)*h, (.014, .006, .006), sp[g.integers(3)], .052, rot(0, g.uniform(0, 180), 0))
        def animate(t):
            for o in smear: o.hide_render = bool(t < 3.28)
            take = key(t, (0, 0), (3.12, 0), (3.36, 1)); bite = key(t, (0, 0), (.95, 0), (1.3, 1), (1.5, 1), (1.85, 0)); ch = lambda a, b: key(t, (0, 0), (a, 0), (a+.15, 1), (b, 1), (b+.2, 0))
            b = dict(nod=key(t, (0, 4), (.95, 4), (1.3, 10), (1.6, 0), (4.0, 0), (4.35, 17), (4.9, 17), (5.2, 2)), yaw=key(t, (0, 0), (4.9, 0), (5.25, 28)), br=.012*sin(t, .5), chew=sin(t, 2.9)*ch(1.6, 3.6))
            b['lid'] = key(t, (0, .95), (1.7, .95), (2.3, 1.72), (3.75, 1.72), (3.95, .6)); b['shut'] = '⌒'; b['open'] = key(t, (0, 0), (1.05, 0), (1.25, 1.3), (1.42, 1.3), (1.52, 0)); b['cheek1'] = b['cheek-1'] = ch(1.55, 3.6)
            hp = V(0, -.98, .82); mth = bear.mouth_world(b, V(0, -.13, -.17))-BX; pos = hp*(1-bite)+mth*bite
            for sg in (1, -1): b[f'arm{sg}'] = pos+V(sg*.2, .06, -.04)
            h = dict(br=.012*sin(t+.4, .5), shut='‿'); grab = key(t, (0, 0), (2.95, 0), (3.12, 1), (3.22, 1), (3.42, 0))
            h['angry'] = key(t, (0, 16), (1.9, 16), (2.15, 0), (2.7, 0), (2.85, 16), (3.5, 16), (3.7, 0)); bl = 1.7*blink(t, 4.55, 5.85, 6.05)
            h['lid'] = max(bl, key(t, (0, .95), (1.9, .95), (2.1, .3), (2.65, .3), (2.8, .95), (3.0, .3))); h['yaw'] = key(t, (0, 0), (1.9, 0), (2.15, -32), (2.65, -32), (2.8, 0), (2.93, 0), (3.1, -30), (3.22, -30), (3.42, 0), (5.3, 0), (5.6, 4))
            h['lean'] = -17*grab; h['open'] = key(t, (0, 0), (3.0, 0), (3.12, 1.7), (3.3, 1.7), (3.42, 0)); h['cheek-1'] = key(t, (0, 0), (3.3, 0), (3.48, 1.75), (3.6, 1.3))+.1*sin(t, 2.6)*key(t, (0, 0), (5.3, 0), (5.4, 1), (6.5, 1)); h['cheek1'] = .3*h['cheek-1']
            h['nod'] = key(t, (0, 3), (3, 3), (3.5, -3))
            for sg in (1, -1): h[f'arm{sg}'] = V(sg*.13, -.73, .66)
            wp = (pos+BX)*(1-take)+ham.mouth_world(h, V(0, .05, 0))*take
            for d, on in ((d1, t < 1.44), (d2, 1.44 <= t)):
                d.location = wp; k = 1.15*(1-.65*take); d.scale = (k, k, k)
                for o in d.children: o.hide_render = bool(not on or take > .97)
            bear.pose(b); ham.pose(h, head_ball(bear, b))

    if ep == 4:   # "나 배 안 고파"라던 애
        bear, ham = Char('bear', BX), Char('ham', HX)
        wall('8fa3a8', '27304f', .55, 'd9b36a', True); lights(WARM, ((.32, .28, .28), .4)); so = mat('sofa', C('4f8a84'), .9, bump=70, sheen=.5)
        box((0, -.3, -.2), (2.3, 1.15, .245), so, .12)
        for x in (-1.12, 1.12): cushion((x, 1.05, .95), (1.18, .4, .95), so, (-8, 0, 0))
        for x in (-2.35, 2.35): box((x, -.1, .3), (.28, 1.2, .55), so, .2)
        ball((-1.9, 3.0, 2.7), (.42,)*3, mat('lamp', C('ffb765'), emit=7)); cushion((1.75, .6, .55), (.5, .2, .5), mat('cu', C('f2c25b'), .9, bump=60), (-12, 14, 0))
        wood('6b452c', '9a6a45', -.45)
        ct, st, one = fries()
        def animate(t):
            steal = key(t, (0, 0), (2.12, 0), (2.3, 1), (2.42, 1), (2.62, 0)); gone = t >= 2.36
            b = dict(br=.014*sin(t, .5), nod=key(t, (0, 12), (.7, 12), (1.1, 5), (1.7, 9), (2.75, 9), (3.0, 4), (3.35, 18), (3.95, 18), (4.25, 2)), yaw=key(t, (0, 0), (3.95, 0), (4.3, 28)))
            b['lid'] = key(t, (0, .8), (.8, .8), (1.7, 1.72), (2.75, 1.72), (2.95, .6), (4.4, .6), (4.9, 1.0)); b['shut'] = '‿'
            cp = V(0, -.9, .4)+V(0, 0, .03*sin(t, .5))
            for sg in (1, -1): b[f'arm{sg}'] = cp+V(sg*.23, .0, .14)
            h = dict(br=.012*sin(t+.3, .5), shut='⌒'); h['lean'] = -20*steal
            h['yaw'] = key(t, (0, 14), (.5, 14), (.8, -30), (1.4, -30), (1.6, 10), (1.95, 10), (2.15, -34), (2.42, -34), (2.62, 0), (4.2, 0), (4.5, 12))
            h['nod'] = key(t, (0, 0), (2.1, 0), (2.3, 14), (2.42, 14), (2.62, 0)); h['lid'] = max(1.7*blink(t, .5, 3.3, 3.55), key(t, (0, .0), (5.2, 0), (5.45, 1.72)))
            h['open'] = key(t, (0, 0), (2.12, 0), (2.26, 1.7), (2.42, 1.7), (2.55, .0)); c = key(t, (0, 0), (2.4, 0), (2.58, 1.75), (2.7, 1.35)); h['chew'] = sin(t, 3)*key(t, (0, 0), (4.5, 0), (4.65, 1.3), (6.2, 1.3), (6.4, 0)); h['cheek1'] = h['cheek-1'] = c
            for sg in (1, -1): h[f'arm{sg}'] = V(sg*.13, -.73, .64)
            for g in (ct, st): g.location = cp+BX+V(0, 0, -.02); g.scale = (1.08,)*3; g.rotation_euler = (math.radians(-6), 0, 0)
            for o in st.children: o.hide_render = bool(gone)
            suck = key(t, (0, 0), (4.5, 0), (5.2, 1)); rz = math.radians(h['yaw']+48); dr = V(-math.sin(rz), -math.cos(rz), 0)*V(-1, 1, 1); one.location = ham.mouth_world(h, V(0, .02, .02))+dr*(.2-.42*suck)+V(0, 0, -.03); one.rotation_euler = (math.radians(9), 0, rz); one.hide_render = bool(not gone or suck > .95); one.scale = (1.7, 1.35, 1.7)
            bear.pose(b); ham.pose(h, head_ball(bear, b))

    if ep == 5:   # 카메라 켜달라고 하면
        bear, ham = Char('bear', BX, mask_on=False), Char('ham', HX); mk = EyeMask(bear)
        wall('dfe3e0', 'd3e8fb', 1.4, None); lights(DAY+[((-.71, -1.9, .7), 14, (.6, .8, 1), .6)], ((.8, .84, .9), .5)); wood('c49a6c', 'e3c093', 0.04, 1.6)
        sh = mat('shelf', C('f5f0e6'), .5); g = np.random.default_rng(6); cs = ['e2725b', '5c8fa8', 'f0c05a', '86ac83', 'f3e9d8', '4a5a78', 'd99ab0']
        for z in (1.5, 2.9, 4.3):
            box((-1.75, 3.9, z), (1.6, .3, .05), sh); x = -3.2
            while x < -.4: w = g.uniform(.06, .13); k = g.uniform(.35, .55); box((x, 3.85, z+.05+k), (w, .2, k), mat('bk', C(cs[g.integers(7)]), .7), .01); x += 2*w+.02+(g.random() < .15)*.4
        lp = laptop(); lp.location = (-.71, -1.45, .05); mg = mug('f0a35c'); mg.location = (.42, -1.25, .05)
        def animate(t):
            nn = lambda a: key(t, (0, 0), (a, 0), (a+.18, 11), (a+.36, 0), (a+.54, 11), (a+.75, 0)); slip = key(t, (0, 0), (1.75, 0), (2.0, .55), (2.12, .5), (2.3, 1), (3.3, 1), (3.62, -.08), (3.75, 0))
            b = dict(lid=1.72, br=.016*sin(t, .45)); b['nod'] = nn(.25)+nn(4.9)+key(t, (0, 0), (1.3, 0), (2.0, 9), (3.3, 10), (3.62, 0)); b['roll'] = key(t, (0, 0), (1.5, 0), (2.2, -6), (3.3, -6), (3.62, 2), (3.8, 0))
            bear_eye = V(.42, -.72, 1.32)
            h = dict(br=.012*sin(t+.3, .5), shut='⌒'); re = key(t, (0, 0), (2.95, 0), (3.28, 1), (3.66, 1), (4.0, 0)); up = key(t, (0, 0), (3.3, 0), (3.62, 1), (7, 1))
            h['yaw'] = key(t, (0, 0), (2.3, 0), (2.55, -34), (3.75, -34), (4.05, 0)); h['lid'] = max(1.7*blink(t, .9, 2.5, 2.72), key(t, (0, 0), (4.1, 0), (4.25, 1.72), (5.6, 1.72), (5.8, 0))); h['jump'] = key(t, (0, 0), (2.42, 0), (2.52, .06), (2.64, 0)); h['lean'] = -19*re; h['open'] = key(t, (0, 0), (2.4, 0), (2.52, .9), (2.9, .7), (3.2, 0))
            tgt = bear.to_head(V(.6, -.62, 1.2+.28*float(up)), b)[0]+BX-HX; rest = V(-.13, -.73, .64); h['arm-1'] = rest*(1-re)+tgt*re; h['arm1'] = V(.13, -.73, .64)
            bear.pose(b); mk.pose(b, .02-.52*slip, .2*slip); ham.pose(h, head_ball(bear, b))

    camera(W=W, spp=SPP, ex=.35 if ep == 4 else -.15)
    for i in todo:
        f = os.path.join(OUT, f'{i:04d}.png')
        if os.path.exists(f): continue
        if not os.path.exists(OUT+'/bg.png') and len(a) <= 5: S.render.use_border = False; animate(0); S.render.filepath = OUT+'/bg.png'; bpy.ops.render.render(write_still=True)
        R = S.render; R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, .2, .74
        t0 = time.time(); animate(i/24); t1 = time.time(); R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} pose {t1-t0:.1f}s render {time.time()-t1:.1f}s', flush=True)
