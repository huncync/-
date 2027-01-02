"""손에 들거나 바닥에 놓는 소품: 케이크, 떡볶이, 감자튀김, 팝콘, 하트 (앉은 판과 같은 모양)"""
from pets import *
def cake():
    wt, pk, ck, rd = mat('cream', C('fff8ee'), .45, sss=.3), mat('pinkc', C('f7a8b4'), .5, sss=.2), mat('sponge', C('eec27c'), .8, bump=40), mat('berry', C('e5303a'), .18, coat=.6, sss=.2)
    gn, pl = mat('leaf', C('6fae45'), .5), mat('plate', C('bfe0ea'), .2, coat=.5); L = [cyl((0, 0, .015), .33, .03, pl, bev=.012), cyl((0, 0, .075), .235, .09, ck), cyl((0, 0, .13), .24, .03, pk), cyl((0, 0, .185), .235, .08, ck), cyl((0, 0, .245), .247, .06, wt, bev=.025)]
    for i in range(10): b = 2*math.pi*i/10; L += [ball((.205*math.cos(b), .205*math.sin(b), .285), (.05, .05, .042), wt, seg=20), ball((.24*math.cos(b+.3), .24*math.sin(b+.3), .225), (.036, .02, .05), wt, R=rot(0, 0, math.degrees(b+.3)+90), seg=16)]
    for bx, by, k in ((0, -.085, 1), (-.09, .04, .9), (.09, .04, .95)):
        L.append(sdfmesh(lambda q: M.ell(q, (0, 0, .01), (.072, .072, .085))+.25*np.clip(-q[:, 2], 0, 1)*np.hypot(q[:, 0], q[:, 1]), (-.1, -.1, -.11), (.1, .1, .12), rd)); L[-1].location = (bx, by, .345); L[-1].rotation_euler = (math.pi, 0, 0); L[-1].scale = (k,)*3
        for h in range(5): b = h*1.257; L.append(ball((bx+.028*math.cos(b), by+.028*math.sin(b), .345+.078*k), (.03, .013, .008), gn, R=rot(0, 12, math.degrees(b)), seg=12))
    return group('cake', L)
def bowl():
    red, rc, eg, yk, pl = mat('sauce', C('a81406'), .16, coat=.6), mat('ricec', C('d9502c'), .3, coat=.4, sss=.2), mat('egg', C('fffaf0'), .35, sss=.2), mat('yolk', C('f79a10'), .5), mat('bowl4', C('f7f2e8'), .2, coat=.5); n = 40; pr = [(0, .02), (.2, .02), (.33, .1), (.4, .2), (.37, .2), (.3, .11), (0, .1)]
    L = [mesh('bw', [(r*math.cos(b), r*math.sin(b), z) for r, z in pr for b in np.linspace(0, 2*np.pi, n, False)], [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(pr)-1) for j in range(n)], pl), cyl((0, 0, .15), .345, .03, red)]; q = np.random.default_rng(6)
    for i in range(17):
        b, r, k = q.uniform(0, 6.28), .25*q.random()**.5, q.uniform(0, 3.14); c = V(r*math.cos(b), r*math.sin(b), .2+.02*(i % 4)); d = V(.08*math.cos(k), .08*math.sin(k), 0); L.append(tube([tuple(c-d), tuple(c+d)], .034, rc))
    for ex_, ey in ((-.1, -.14), (.13, -.06)): L += [ball((ex_, ey, .27), (.085, .07, .06), eg, seg=32), ball((ex_, ey-.025, .295), (.045, .04, .042), yk, seg=24)]
    for i in range(12): b, r = q.uniform(0, 6.28), .27*q.random()**.5; L.append(cyl((r*math.cos(b), r*math.sin(b), .3), .018, .02, mat('gnn', C('6fb043'), .5)))
    return group('bowl', L)
def fry(times=()):   # times: 감자가 줄어드는 시각들
    a, s, x = fries(); x.hide_render = True; x.location = (0, 90, 0); K_ = list(s.children)
    for i, o in enumerate(K_): o.parent = a; o['eaten'] = float(times[min(i*len(times)//len(K_), len(times)-1)]) if times else 0.
    return a
def popcorn():
    wt, rd = mat('pw', C('fff3df'), .5), mat('prd', C('dc4436'), .5); L = [cyl((0, 0, .2), .17, .4, wt, r2=.23)]+[tube([(.172*math.cos(b), .172*math.sin(b), .01), (.231*math.cos(b), .231*math.sin(b), .39)], .022, rd) for b in np.linspace(0, 6.283, 13)[:-1]]; q = np.random.default_rng(1); pc = [mat('pop0', C('fff1cc'), .7, bump=60, sss=.2), mat('pop1', C('ffdf96'), .7, bump=60, sss=.2)]
    for i in range(60): b, r = q.uniform(0, 6.28), .2*q.random()**.5; L.append(ball((r*math.cos(b), r*math.sin(b), .42+.09*(1-(r/.2)**2)*q.random()), (.042, .038, .036), pc[i % 2], seg=12))
    return group('pop', L)
def heart():
    hr = lambda q: M.smin(M.ell(q, (.1, 0, .03), (.13, .1, .21), rot(0, 38, 0)), M.ell(q, (-.1, 0, .03), (.13, .1, .21), rot(0, -38, 0)), .02); return group('heart', [sdfmesh(hr, (-.4, -.16, -.32), (.4, .16, .36), mat('heart', C('d4122f'), .16, coat=.7, sss=.15))])
# ---- 11~20화 소품 ----
def phone(name='phone', col='2b2f3a', screen='cfe6ff'):   # 화면은 드는 쪽(뒤)을 향함
    a, b, k = mat('ph'+col, C(col), .25, coat=.6), mat('scr'+screen, C(screen), .3, emit=1.1), mat('lens', C('0c0e14'), .1, coat=.8); return group(name, [box((0, 0, .2), (.115, .018, .23), a, .03), box((0, .02, .2), (.1, .004, .205), b, .01), box((-.055, -.02, .36), (.042, .01, .042), a, .012), ball((-.055, -.03, .375), (.02, .01, .02), k, seg=16), ball((-.055, -.03, .335), (.018, .01, .018), k, seg=16)])
def umbrella(name='umb', col='26406e'):
    cl, st, wd = mat('um'+col, C(col), .55, sheen=.4), mat('ust', C('d5d9de'), .25, coat=.5), mat('uwd', C('8a5a34'), .4, coat=.4); n, R, H = 64, 1.72, .72; v, f_ = [], []
    for i in range(13):
        u = i/12
        for j in range(n): a = 2*math.pi*j/n; w = abs(math.sin(4*a)); r = R*math.sin(u*1.32)/math.sin(1.32)*(1-.035*u*w); v.append((r*math.cos(a), r*math.sin(a), 2.28+H*math.cos(u*1.32)-H*math.cos(1.32)+.06*u*u*w))
    for i in range(12):
        for j in range(n): f_.append((i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j))
    return group(name, [mesh('canopy', v, f_, cl), cyl((0, 0, 1.35), .022, 2.9, st), cyl((0, 0, -.02), .05, .34, wd), cyl((0, 0, 2.88), .03, .16, st)])
def umbrella_shut(name='umb2', col='c9483f'):
    cl, st, wd = mat('um'+col, C(col), .55, sheen=.4), mat('ust', C('d5d9de'), .25, coat=.5), mat('uwd', C('8a5a34'), .4, coat=.4); return group(name, [cyl((0, 0, .1), .1, .95, cl, r2=.05), cyl((0, 0, -.5), .02, .3, st), cyl((0, 0, .62), .022, .2, st), cyl((0, 0, .78), .05, .24, wd), box((0, -.085, .2), (.05, .03, .03), wd, .01)])
def milk():
    w, b = mat('milkw', C('fbfaf4'), .4, coat=.3), mat('milkb', C('5aa7e0'), .4, coat=.3); return group('milk', [box((0, 0, .2), (.14, .14, .2), w, .015), box((0, 0, .16), (.143, .143, .075), b, .012), mesh('gable', [(-.14, -.14, .4), (.14, -.14, .4), (.14, .14, .4), (-.14, .14, .4), (-.14, 0, .53), (.14, 0, .53)], [(0, 1, 5), (0, 5, 4), (2, 3, 4), (2, 4, 5), (1, 2, 5), (3, 0, 4)], w), box((0, 0, .55), (.14, .012, .035), b, .006)])
def tears(): return group('tears', [ball((x, 0, z), (.035, .03, .05), mat('tearm', C('bfe6ff'), .05, coat=1, sss=.1), seg=20) for x, z in ((-.29, 0), (.29, -.06))])
def mini_hearts(n=26):
    hr = lambda q: M.smin(M.ell(q, (.1, 0, .03), (.13, .1, .21), rot(0, 38, 0)), M.ell(q, (-.1, 0, .03), (.13, .1, .21), rot(0, -38, 0)), .02); m = [mat('hrt'+c, C(c), .2, coat=.7, sss=.15) for c in ('d4122f', 'f0567a', 'ff8fae')]
    return [group(f'mh{i}', [sdfmesh(hr, (-.4, -.16, -.32), (.4, .16, .36), m[i % 3], .02)]) for i in range(n)]
