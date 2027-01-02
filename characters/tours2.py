"""11~20화 걸어 다니는 판. 시각은 전부 '몇 번째 대사의 시작(s)·끝(e)' 기준이라 목소리 길이가 바뀌어도 따라감.
뭉게=왼쪽(yaw + = 먹구 쪽), 먹구=오른쪽(yaw - = 뭉게 쪽). OFF=화면 밖(혼자 나오는 장면)"""
from tourkit import *
import tourprops as TP, candidates as K
from tour07 import hall
OFF = 14; X = None
LOOK['snow2'] = LOOK['snow']
def tm(e): L = EP[e]['talk']; return (lambda n, o=0: round(L[n-1][1]+o, 3)), (lambda n, o=0: round(L[n-1][1]+L[n-1][2]+.06+o, 3)), EP[e]['len']
def go(e, shots, places, paths, A, **k):
    ACT[e] = A; [A[w].sort(key=lambda q: q[0]) for w in 'pc']; return build(e, EP[e]['len'], EP[e]['talk'], shots, places, paths, A, **k)
P = lambda bg, look, set_=X, **k: dict(bg=bg, set=set_, look=look, **k)
ST = lambda x, y=0, h=0, t=0: [(t, x, y, h)]
def headpt(w, q, pose): return w.world(np.array([q], float), pose).reshape(-1)[:3]
def pup_f(): return dict(K.INFO)['f']   # 마지막에 만든 캐릭터(뭉게)의 얼굴 면
def show(o, loc, sc=1, rot_=None):
    o.hide_render = False
    for h in o.children_recursive: h.hide_render = False
    o.location = loc; o.scale = (sc,)*3
    if rot_ is not None: o.rotation_euler = rot_
def ep11():
    s, e, L = tm(11); a = e(1, .25); b = e(2, .2); c_ = e(3, .15); d = s(5, -.5)
    A = dict(p=[(0, dict(yaw=0)), (a, dict(yaw=-26, nod=4, roll=-6), .01), (s(2), dict(yaw=20, joy=.6, nod=0, roll=6)), (c_, dict(yaw=-30, nod=6, roll=-8, joy=0), .01), (s(4), dict(yaw=16, hop=.8, roll=8, nod=-3)), (d, dict(yaw=10, hop=0, roll=0, joy=.3), .01), (s(5), dict(yaw=18, joy=1, roll=-10, hap=1), .16), (e(5, .5), dict(joy=0, hap=0, roll=0, yaw=32)), (s(6), dict(roll=10, nod=-3)), (s(8), dict(yaw=36, roll=-8, nod=-4), .14), (e(9), dict(hap=1, yaw=16, joy=1, roll=10), .2), (e(9, 1.0), dict(joy=0, lean=8))],
             c=[(0, dict(yaw=-10)), (s(1), dict(yaw=-30)), (e(1), dict(yaw=8)), (b, dict(yaw=0, lid=.7), .01), (s(3), dict(yaw=-16, lid=1)), (e(3), dict(yaw=14, nod=4)), (d, dict(yaw=-6, nod=0), .01), (e(5, .15), dict(yaw=-22, lid=.55), .12), (e(5, .7), dict(lid=.6, blush=.6)), (s(7, -.2), dict(yaw=12, lid=1, blush=.8)), (s(9, -.2), dict(yaw=-24, blush=1.3)), (e(9, .5), dict(smile=1, yaw=-8, roll=-4))])
    return go(11, [(0, 0, 'cat', 1.35), (a, 1, 'pup', 1.3), (b, 0, 'cat', 1.55), (c_, 1, 'pup', 1.45), (d, 2, 'two', 1.05), (e(5, .2), 2, 'cat', 1.6), (s(6, -.25), 2, 'pup', 1.5), (s(7, -.25), 2, 'two', 1.15), (s(9, -.15), 2, 'cat', 1.65), (e(9, .6), 2, 'two', 1.2)],
        [P('07_hall', 'home', hall), P('09_bedroom', 'hday', bedroom), P('11_street', 'noon')],
        {0: dict(c=ST(.1), p=ST(-OFF)), 1: dict(c=ST(OFF), p=[(0, -.1, 0, 0), (c_, -.35, 0, -40), (c_+.5, .2, 0, -40), (s(4, .1), .25, 0, 20)]), 2: dict(c=ST(.82), p=[(d, -2.1, .2, 50), (s(5), -.85, 0, 30), (s(5, .4), -.85, 0, 0)])}, A)
def phones(PR, AT): PR['phone'] = TP.phone(); PR['phone2'] = TP.phone('phone2', 'f2b8c6')
def ep12():
    s, e, L = tm(12); k1, k2, k3, k4, k5, k6, k7 = e(1, .2), e(2, .25), e(3, .18), e(4, .2), s(6, -.25), e(6, .2), e(7, .12); D = s(9, -.45)
    A = dict(p=[(0, dict(yaw=12, hap=1, roll=8)), (s(3, -.1), dict(hap=0, roll=-6, yaw=10)), (s(5), dict(nod=-3, hop=.6, roll=0)), (e(5, .1), dict(hop=0, hap=1, nod=6, roll=10)), (s(6, -.3), dict(hap=0, yaw=-8, nod=2)), (s(8), dict(yaw=30, nod=-5, roll=0), .12), (D, dict(yaw=24), .01), (s(9), dict(joy=1, yaw=30, nod=-3), .14), (e(9, .3), dict(joy=0, roll=10)), (e(10, .25), dict(hap=1, joy=.7)), (e(11, .2), dict(joy=0, lean=9, roll=14))],
             c=[(0, dict(yaw=-6)), (s(2), dict(yaw=-14)), (s(4), dict(yaw=10, nod=4)), (e(5, .1), dict(yaw=-10, nod=0)), (s(7, -.2), dict(yaw=-20, blush=.5)), (D, dict(yaw=-26, blush=.6), .01), (s(10), dict(yaw=8, blush=.9)), (e(10, .3), dict(yaw=-24)), (s(11), dict(blush=1.2)), (e(11, .3), dict(smile=1, yaw=-10))])
    return go(12, [(0, 0, 'pup', 1.3), (k1, 1, 'cat', 1.35), (k2, 0, 'pup', 1.55), (k3, 1, 'cat', 1.6), (k4, 0, 'pup', 1.35), (e(5, .2), 1, 'cat', 1.5), (k5, 0, 'pup', 1.55), (k6, 1, 'cat', 1.7), (k7, 0, 'pup', 1.65), (D, 2, 'two', 1.0), (s(10, -.2), 2, 'cat', 1.6), (e(10, .2), 2, 'two', 1.05), (s(11, -.15), 2, 'cat', 1.65), (e(11, .3), 2, 'two', 1.15)],
        [P('06_bedroom', 'bed', bedroom), P('12_street', 'nite'), P('12_door', 'nite')],
        {0: dict(c=ST(OFF), p=ST(-.1)), 1: dict(c=ST(.1), p=ST(-OFF)), 2: dict(c=ST(.62, 0, -14), p=[(D, -1.6, .7, 40), (s(9, .15), -.86, 0, 24), (e(9, .4), -.86, 0, 10)])}, A, props=phones,
        carry=[(0, D, 'p', 'phone2', ('ear', -1), 1.1), (0, s(11), 'c', 'phone', ('ear', 1), 1.1)], sfx=[(s(8, -.1), 'boing2')])
def ep13():
    s, e, L = tm(13); a, b = e(3, .25), e(5, .35)
    A = dict(p=[(0, dict(yaw=-10, hop=.7, hap=0)), (.25, dict(yaw=14)), (e(1, .1), dict(yaw=-44, hop=.3)), (s(3), dict(yaw=10, hap=1)), (a, dict(yaw=6, hap=0, hop=0, nod=-4), .01), (s(4, .5), dict(yaw=36, nod=0)), (e(4, .15), dict(yaw=-24, nod=6)), (s(5), dict(yaw=-6, joy=.7, roll=-8)), (b, dict(yaw=0, hop=.7, joy=0, roll=0), .01), (s(6), dict(joy=1, hop=0), .15), (s(6, .48), dict(joy=0, yaw=-22, nod=-4, roll=6), .12), (e(7, .15), dict(sad=1, nod=10, yaw=-6, roll=0)), (s(8), dict(yaw=16, nod=8)), (s(9, .4), dict(sad=0, yaw=34, nod=-4), .15), (e(9), dict(joy=1, hap=1, yaw=14), .16)],
             c=[(0, dict(yaw=-44)), (s(2), dict(yaw=-22)), (e(2, .2), dict(yaw=-40, lid=.75)), (a, dict(yaw=-16, lid=1, up=0), .01), (s(4, -.2), dict(yaw=-26)), (e(4), dict(yaw=-20, lid=.7)), (b, dict(yaw=-12, lid=1), .01), (s(7, -.3), dict(yaw=-30)), (s(7, .2), dict(yaw=-14)), (e(8, .1), dict(yaw=-26, nod=4)), (s(9), dict(yaw=-16, blush=.7)), (e(9, .3), dict(smile=1, blush=1, nod=0))])
    return go(13, [(0, 0, 'two'), (e(1, .15), 0, 'cat', 1.55), (e(2, .1), 0, 'two', 1.1), (a, 1, 'two'), (s(4, .55), 1, 'cat', 1.5), (e(4, .15), 1, 'pup', 1.55), (b, 2, 'two'), (s(7, -.25), 2, 'cat', 1.6), (e(7, .2), 2, 'pup', 1.55), (s(9, -.2), 2, 'cat', 1.6), (e(9, .1), 2, 'two', 1.2)],
        [P('03_shops', 'noon', shops, mode='side', t0=0, t1=a), P('13_stairs', 'noon'), P('03_alley', 'gold', alley)],
        {0: dict(v=-1.0, c=ST(.86, .1, -44), p=ST(-.84, -.1, -44)), 1: dict(c=[(a, 1.9, .3, -44), (s(4), .85, .1, -14)], p=[(a, .2, 0, -44), (s(4, .1), -.82, 0, -14), (s(4, .6), -.82, 0, 8)]), 2: dict(c=[(b, .8, 3.0, 0), (s(6, .6), .8, .1, 0)], p=[(b, -.78, 2.6, 0), (s(6, .3), -.78, -.1, 0)])}, A, sfx=[(e(4, .1), 'boing')])
def ep14():
    s, e, L = tm(14); a = e(7, .15)
    A = dict(p=[(0, dict(yaw=10, hop=.6)), (s(1), dict(yaw=26, joy=.5)), (e(1, .2), dict(joy=0, hop=0, yaw=6, nod=10)), (e(2, .35), dict(chew=1, nod=3, hap=1)), (s(3, -.15), dict(chew=0, hap=0, nod=-2, shiver=1, yaw=12)), (e(3, .1), dict(shiver=2, yaw=-4, sad=1)), (s(5, -.1), dict(yaw=30, nod=-4)), (e(5, .1), dict(yaw=-16, nod=4)), (e(6), dict(yaw=34, sad=0, shiver=0, nod=0), .12), (s(7), dict(sad=1, nod=8, yaw=14, shiver=1)), (a, dict(yaw=14, shiver=.6), .01), (s(8, .3), dict(sad=0, nod=4)), (e(8, .1), dict(hap=1, shiver=0)), (s(9), dict(hap=0, yaw=30, nod=4, roll=8)), (e(10), dict(joy=.9, yaw=22, roll=0), .16)],
             c=[(0, dict(yaw=-14)), (s(2), dict(yaw=-28)), (e(2, .3), dict(yaw=-18, nod=4)), (e(3, .1), dict(yaw=-32, nod=0, lid=1.1)), (s(5, .2), dict(lid=.7)), (s(6, -.1), dict(yaw=-14, lid=1)), (e(6, .2), dict(yaw=-28)), (a, dict(yaw=-22), .01), (e(8), dict(yaw=-26, blush=.5)), (s(10), dict(yaw=-6, blush=.7)), (e(10, .2), dict(smile=1, yaw=-16))])
    def props(PR, AT): PR['bowl'] = TP.bowl(); PR['milk'] = TP.milk(); PR['tears'] = TP.tears()
    def post(t, cat, pup, c, p, PR):
        if s(3, .5) <= t < a+.3 and p['lid'] < 1:   # 눈물이 그렁그렁하다 흐름
            kids = list(PR['tears'].children); u = (t*.9) % 1
            for sg, o in zip((-1, 1), kids):
                z = 1.3-.17*((u+(sg > 0)*.5) % 1); o.location = headpt(pup, (sg*.235, float(K.surf(pup_f(), sg*.235, z)[1])-.045, z), p)
            PR['tears'].hide_render = False; PR['tears'].location = (0, 0, 0)
            for o in kids: o.hide_render = False
    return go(14, [(0, 0, 'two', 1.05), (s(2, -.15), 0, 'cat', 1.55), (e(2, .25), 0, 'pup', 1.5), (s(4, -.15), 0, 'two', 1.1), (s(5, .5), 0, 'pup', 1.6), (s(6, -.15), 0, 'cat', 1.6), (e(6, .15), 0, 'pup', 1.65), (a, 1, 'two', 1.05), (s(9, -.2), 1, 'pup', 1.55), (s(10, -.15), 1, 'cat', 1.6), (e(10, .2), 1, 'two', 1.2)],
        [P('14_bunsik', 'hday'), P('10_store', 'nite', store)], {0: dict(c=ST(.84, 0, -6), p=ST(-.82, 0, 6)), 1: dict(c=[(a, 2.0, .2, -44), (s(8), .84, 0, -24), (e(8), .84, 0, -8)], p=ST(-.8, 0, 8))}, A, props=props, post=post,
        carry=[(0, a, 'p', 'bowl', 'two', 1.15), (a, e(8, -.1), 'c', 'milk', 'two', 1.15), (e(8, -.1), 99, 'p', 'milk', 'two', 1.15)], sfx=[(e(3, .15), 'boing'), (e(8, .15), 'pop')])
def ep15():
    s, e, L = tm(15); a, b = e(5, .3), e(7, .6)
    A = dict(p=[(0, dict(yaw=14, hop=.6)), (e(1, .1), dict(yaw=2, hap=1, roll=14, hop=0)), (e(2, .1), dict(hap=0, yaw=34, roll=0, nod=6)), (s(3), dict(sad=1, puff=.5, yaw=30)), (s(5, -.1), dict(puff=1, nod=-6, yaw=36), .12), (a, dict(sad=0, puff=0, nod=0, yaw=4, hap=1, roll=-14), .01), (s(6, .5), dict(roll=12)), (s(7), dict(hap=0, yaw=28, roll=0, hop=.5)), (e(7, .1), dict(hop=0, joy=1, hap=1, yaw=4), .15), (b, dict(joy=0, hap=0, nod=12, yaw=14), .01), (s(8), dict(joy=.8, nod=6)), (e(8, .1), dict(joy=0, yaw=26, nod=2)), (s(10), dict(yaw=34, roll=10, nod=-2)), (e(11, .1), dict(hap=1, yaw=16, joy=1, roll=0), .2), (e(11, .9), dict(joy=0, lean=9, roll=12))],
             c=[(0, dict(yaw=-44)), (s(2), dict(yaw=-44)), (e(2), dict(lid=.8)), (s(4, -.1), dict(yaw=-30, lid=1)), (s(5), dict(lid=.65, yaw=-22), .1), (a, dict(lid=.75, yaw=-44), .01), (s(6), dict(lid=.7, yaw=-30)), (b, dict(lid=1, yaw=-16, nod=6), .01), (s(9), dict(yaw=-14, nod=3)), (e(10), dict(yaw=12, nod=0, blush=.9)), (s(11), dict(yaw=-10, blush=1.3)), (e(11, .3), dict(smile=1))])
    return go(15, [(0, 0, 'two', 1.0), (s(2, -.45), 0, 'cat', 1.5), (e(2, .1), 0, 'pup', 1.5), (s(4, -.1), 0, 'cat', 1.6), (s(5, -.1), 0, 'pup', 1.7), (a, 1, 'two', 1.0), (s(6, -.1), 1, 'cat', 1.55), (e(6, .1), 1, 'pup', 1.45), (e(7, .1), 1, 'two', 1.05), (b, 2, 'two', 1.15), (s(9, -.15), 2, 'cat', 1.6), (s(10, -.15), 2, 'pup', 1.55), (s(11, -.2), 2, 'cat', 1.7), (e(11, .35), 2, 'two', 1.25)],
        [P('15_tulip', 'noon'), P('15_beach', 'noon'), P('17_cafe', 'hday')],
        {0: dict(c=ST(.95, -.15, -40), p=ST(-.8, .25, 0)), 1: dict(c=ST(.95, -.15, -40), p=ST(-.8, .25, 0)), 2: dict(c=ST(.78, 0, -8), p=ST(-.76, 0, 10))}, A, props=phones,
        carry=[(0, b, 'c', 'phone', 'two', 1.2), (b, 99, 'p', 'phone', 'two', 1.2)], sfx=[(s(2, -.35), 'shutter'), (s(6, -.25), 'shutter'), (a+.05, 'shutter', .7), (e(7, .3), 'shutter')])
def ep16():
    s, e, L = tm(16); a, b = e(2, .35), e(6, .35)
    A = dict(p=[(0, dict(yaw=18, nod=-6)), (s(1), dict(yaw=32, nod=0, roll=6)), (e(2), dict(hap=1, yaw=20, roll=0, joy=.4)), (a, dict(hap=1, joy=0, yaw=14, roll=10, lean=4), .01), (e(3, .1), dict(hap=0)), (e(4), dict(yaw=36, roll=0, lean=0, nod=-3)), (s(5), dict(sad=1)), (e(6), dict(yaw=28)), (b, dict(sad=0, yaw=6, nod=10), .01), (s(7), dict(yaw=32, nod=0, roll=8)), (e(8, .05), dict(yaw=10, nod=10, roll=0)), (s(9), dict(yaw=34, nod=-4, roll=-8)), (e(10), dict(hap=1, joy=1, roll=0, yaw=20), .16), (e(10, .8), dict(joy=0, lean=9, roll=12))],
             c=[(0, dict(yaw=-10)), (s(2), dict(yaw=12)), (e(2, .1), dict(yaw=-14)), (a, dict(yaw=0), .01), (s(3, .5), dict(yaw=14, blush=.8)), (s(4), dict(yaw=10)), (s(5, .6), dict(yaw=-18, lid=.8)), (s(6), dict(yaw=16, lid=1)), (b, dict(yaw=-14, blush=0), .01), (s(7, .5), dict(lid=.6, yaw=-22), .12), (s(8, -.1), dict(yaw=22, lid=1, blush=.7)), (e(9), dict(yaw=10)), (s(10), dict(yaw=24, blush=1.3)), (e(10, .35), dict(yaw=-6, smile=1))])
    def props(PR, AT): PR['umb'] = TP.umbrella(); PR['umb2'] = TP.umbrella_shut()
    def post(t, cat, pup, c, p, PR):
        if a <= t < b: PR['umb'].rotation_euler = (math.radians(-3), math.radians(-13+1.2*sin(t, 1.1)), 0)
        if 0 <= t < a: PR['umb'].rotation_euler = (math.radians(-3), math.radians(-13), 0)
        if t >= b: q_ = np.array(pup.root.matrix_world)[:3, :3] @ V(-.1, -.24, .1); PR['umb2'].location = np.array(PR['umb2'].location)+q_; PR['umb2'].rotation_euler = (0, math.radians(8), pup.root.rotation_euler[2])
    return go(16, [(0, 0, 'two', 1.0), (s(2, -.15), 0, 'cat', 1.5), (a, 1, 'two', 1.0), (s(4, -.25), 1, 'cat', 1.45), (e(4, .2), 1, 'pup', 1.45), (s(6, -.15), 1, 'cat', 1.5), (b, 2, 'two', 1.05), (s(8, -.35), 2, 'cat', 1.6), (e(8, .1), 2, 'pup', 1.5), (s(10, -.35), 2, 'cat', 1.65), (e(10, .2), 2, 'two', 1.15)],
        [P('16_stop', 'rain'), P('16_street', 'rain', more=dict(rain=1)), P('07_hall', 'home', hall)],
        {0: dict(c=ST(.82, 0, -6), p=ST(-.82, 0, 6)), 1: dict(c=[(a, .66, 2.9, 0), (b, .66, .1, 0)], p=[(a, -.62, 2.85, 0), (b, -.62, .05, 0)]), 2: dict(c=ST(.84, 0, -6), p=ST(-.82, 0, 6))}, A, props=props, post=post, top=1.75,
        carry=[(a, b, 'c', 'umb', ('up', -1), .96), (b, 99, 'p', 'umb2', -1, 1.1)], sfx=[(a+.02, 'whoosh'), (s(7, -.1), 'pop')])
def ep17():
    s, e, L = tm(17); a, b = e(4, .3), e(7, .45); hs = s(8, -.55)
    A = dict(p=[(0, dict(yaw=12, nod=10, sad=1)), (s(1), dict(yaw=32, nod=-2)), (s(3, -.1), dict(yaw=10, nod=10)), (s(3, 1.0), dict(yaw=34, nod=-3, puff=.6)), (e(4), dict(puff=1)), (a, dict(sad=0, puff=0, yaw=30, nod=0, hop=.5), .01), (e(6), dict(hop=0, sad=1, puff=1)), (s(7), dict(yaw=-34, nod=-4), .16), (b, dict(yaw=0, sad=0, puff=.3, nod=10), .01), (hs, dict(puff=0, nod=6)), (s(8), dict(nod=-4, joy=1), .14), (e(8, .2), dict(yaw=32, joy=.3)), (s(10), dict(joy=0, roll=10, yaw=34)), (e(11), dict(joy=1, hap=1, roll=0, yaw=18), .16), (e(11, 1.0), dict(joy=0, lean=9, roll=12))],
             c=[(0, dict(yaw=-10)), (s(2), dict(yaw=-24)), (s(3, .8), dict(yaw=-14, lid=.75)), (s(4), dict(yaw=-22, lid=1)), (a, dict(yaw=-18), .01), (s(6), dict(yaw=14)), (s(7, .1), dict(yaw=-24, lid=.7)), (b, dict(yaw=22, lid=1), .01), (s(8, .3), dict(blush=.7, yaw=26)), (s(9), dict(yaw=18)), (s(10, .3), dict(lid=.65), .12), (s(11, -.2), dict(lid=1, blush=1.3, yaw=8)), (e(11, .35), dict(smile=1, yaw=-8))])
    H = []; q = np.random.default_rng(4); R_ = [(q.uniform(-1, 1), q.uniform(-.25, .2), q.uniform(0, 1.9), q.uniform(.6, 1.1), q.uniform(0, 6)) for _ in range(26)]
    def props(PR, AT): phones(PR, AT); H.extend(TP.mini_hearts(26))
    def post(t, cat, pup, c, p, PR):
        for o, (x, y, d, k, f0) in zip(H, R_):
            o.hide_render = True
            for h in o.children_recursive: h.hide_render = True
            u = (t-hs-d)/1.5
            if t >= b and 0 < u < 1: w = PR['phone2'].location; show(o, (w[0]+(x*1.5+(.55 if x > 0 else -.55))*u**.5+.08*sin(t+f0, .8), w[1]-.1+y, w[2]+.25+2.3*u), .34*k*min(u*6, 1)*min((1-u)*5, 1), (0, .3*sin(t+f0, .7), .5*x))
    return go(17, [(0, 0, 'two', 1.05), (s(2, -.15), 0, 'cat', 1.55), (e(2, .15), 0, 'pup', 1.45), (s(4, -.25), 0, 'cat', 1.65), (a, 1, 'two', 1.05), (s(6, -.15), 1, 'cat', 1.6), (e(6, .1), 1, 'two', 1.15), (b, 2, 'pup', 1.2), (e(8, .15), 2, 'cat', 1.55), (s(10, -.12), 2, 'two', 1.1), (s(11, -.3), 2, 'cat', 1.65), (e(11, .35), 2, 'two', 1.2)],
        [P('08_platform', 'hday', platform), P('17_cafe', 'hday'), P('10_roof', 'nite', rooftop)], {0: dict(c=ST(.84, 0, -6), p=ST(-.82, 0, 6)), 1: dict(c=ST(.84, 0, -6), p=[(a, -.82, 0, 6), (s(7), -.82, 0, 6), (s(7, .35), -.95, 0, -50)]), 2: dict(c=ST(.84, 0, 0), p=ST(-.8, 0, 0))}, A, props=props, post=post, top=.9,
        carry=[(0, a, 'p', 'phone2', 'two', 1.2), (b, 99, 'p', 'phone2', 'two', 1.2)], sfx=[(hs-.15, 'ding'), (hs+.2, 'ding', .8)]+[(hs+.45+i*.13, 'pop', .35) for i in range(9)])
def ep18():
    s, e, L = tm(18); a, b = e(4, .35), e(9, .4); n1, n2 = s(6), s(10)
    A = dict(p=[(0, dict(yaw=40, hop=.7)), (e(2), dict(hop=0, yaw=44)), (s(3), dict(hop=1, roll=10)), (e(4), dict(hop=0, roll=0, sad=1)), (a, dict(sad=1, yaw=30), .01), (e(5), dict(yaw=-30, puff=1, nod=-4), .2), (n1+.25, dict(yaw=36, sad=0, puff=0, nod=-5), .12), (s(7), dict(joy=1), .14), (e(8, .1), dict(joy=0, yaw=20)), (s(9, -.5), dict(sad=1, nod=8)), (b, dict(sad=1, yaw=-6, nod=10), .01), (n2+.2, dict(sad=0, yaw=36, nod=-5), .12), (s(11), dict(joy=1, hap=1, yaw=24, nod=0), .14), (e(11, .7), dict(joy=.5, lean=9))],
             c=[(0, dict(yaw=40)), (s(2), dict(yaw=10)), (e(2, .1), dict(yaw=44)), (s(4), dict(yaw=36, nod=4)), (a, dict(yaw=-10, nod=0), .01), (e(5), dict(yaw=-26, lid=.7)), (n1-.5, dict(yaw=12, lid=1, blush=.6)), (n1-.15, dict(yaw=-4, roll=10, blush=1.2, nod=4), .18), (e(6, .3), dict(roll=0, nod=0, yaw=22), .15), (s(8), dict(yaw=26)), (b, dict(yaw=-16, blush=0), .01), (n2-.6, dict(yaw=-22, blush=.6)), (n2-.15, dict(yaw=-10, roll=-12, blush=1.3, nod=4), .18), (e(10, .25), dict(smile=1))])
    def post(t, cat, pup, c, p, PR):   # 냥: 두 앞발을 볼 옆에 올리고 까딱
        h = max(key(t, (0, 0), (n1-.2, 0), (n1, 1), (e(6, .25), 1), (e(6, .45), 0)), key(t, (0, 0), (n2-.2, 0), (n2, 1), (L-.6, 1), (L-.3, 1)))
        if h > .01:
            for sg in (1, -1): c[f'arm{sg}'] = cat.arm[sg][1]*(1-h)+V(sg*.5, -.72, .98+.06*sin(t+sg*.1, 2.2))*h
    return go(18, [(0, 0, 'two', 1.0), (s(2, -.15), 0, 'cat', 1.55), (e(2, .1), 0, 'two', 1.05), (s(4, -.12), 0, 'cat', 1.6), (a, 1, 'two', 1.05), (n1-.45, 1, 'cat', 1.5), (e(6, .35), 1, 'two', 1.15), (s(8, -.15), 1, 'cat', 1.6), (s(9, -.4), 1, 'pup', 1.5), (b, 2, 'cat', 1.45), (s(11, -.05), 2, 'two', 1.15)],
        [P('05_park', 'noon', park, mode='side', t0=0, t1=a), P('18_play', 'nite'), P('07_living', 'home', livingday)], {0: dict(v=.95, c=ST(.86, .1, 42), p=ST(-.82, -.1, 42)), 1: dict(c=ST(.84, 0, -6), p=[(a, -.82, 0, 6), (e(5), -.82, 0, 6), (e(5, .35), -.95, 0, -44), (n1+.2, -.95, 0, -44), (n1+.6, -.82, 0, 10)]), 2: dict(c=ST(.82, 0, -4), p=ST(-.82, 0, 0))}, A, post=post,
        sfx=[(n1, 'tink'), (n1+.12, 'tink2'), (e(6, .3), 'boing2'), (n2, 'tink'), (n2+.12, 'tink2')])
def ep19():
    s, e, L = tm(19); a, b = e(3, .3), s(6, -.75)
    A = dict(p=[(0, dict(yaw=42, hop=.7)), (e(2, .05), dict(hop=0, yaw=44, nod=-4)), (s(3), dict(roll=8)), (a, dict(yaw=34, roll=0, hop=.4), .01), (e(4), dict(hop=0, sad=1, puff=1), .15), (s(5), dict(nod=-5)), (s(5, .5), dict(yaw=-34, nod=4)), (b, dict(yaw=-10, nod=8, sad=1, puff=.3), .01), (s(6, -.15), dict(sad=0, puff=0, yaw=30, nod=-5), .14), (e(7), dict(joy=1, yaw=32), .15), (s(8), dict(joy=0, sad=1, nod=2)), (e(9, .1), dict(sad=0, hap=1, nod=0)), (s(10), dict(hap=0, roll=10)), (e(11), dict(joy=1, hap=1, roll=0, yaw=20), .16), (e(11, 1.0), dict(joy=0, lean=8))],
             c=[(0, dict(yaw=40)), (s(2), dict(yaw=34)), (e(3), dict(yaw=24)), (a, dict(yaw=-10), .01), (s(4), dict(yaw=12, lid=.9)), (s(5, .1), dict(yaw=-22, lid=.6), .12), (e(5, .1), dict(yaw=14, lid=1, smile=.5)), (b, dict(yaw=-22, smile=0), .01), (s(7), dict(blush=.5, yaw=-26)), (s(9), dict(yaw=6, blush=.9)), (e(9, .2), dict(yaw=-22)), (s(11), dict(yaw=-8, lid=.8)), (e(11, .3), dict(smile=1, blush=1.2, lid=1))])
    def props(PR, AT): PR['cake'] = TP.cake()
    return go(19, [(0, 0, 'two', 1.0), (s(2, -.15), 0, 'cat', 1.55), (e(2, .1), 0, 'two', 1.05), (a, 1, 'cat', 1.6), (e(4, .1), 1, 'pup', 1.55), (e(5, .1), 1, 'cat', 1.6), (b, 2, 'two', 1.0), (s(7, -.2), 2, 'cat', 1.45), (e(7, .15), 2, 'pup', 1.5), (s(9, -.15), 2, 'cat', 1.55), (s(10, -.15), 2, 'pup', 1.5), (s(11, -.15), 2, 'cat', 1.6), (e(11, .25), 2, 'two', 1.15)],
        [P('08_campus', 'noon', campus, mode='side', t0=0, t1=a), P('02_bakery', 'noon', bakery), P('19_party', 'home')], {0: dict(v=.95, c=ST(.86, .1, 42), p=ST(-.82, -.1, 42)), 1: dict(c=ST(.84, 0, -6), p=[(a, -.82, 0, 6), (s(5, .45), -.82, 0, 6), (s(5, .8), -.95, 0, -50), (b, -2.6, 0, -50)]), 2: dict(c=ST(.84, 0, -14), p=[(b, -2.0, .2, 44), (s(6, -.05), -.84, 0, 24), (e(7), -.84, 0, 8)])}, A, props=props,
        carry=[(b, 99, 'c', 'cake', 'two', 1.15)], sfx=[(s(6, -.1), 'ding'), (e(4, .05), 'boing')])
def ep20():
    s, e, L = tm(20); a, b, d = e(4, .35), e(6, .35), s(10, -.3)
    A = dict(p=[(0, dict(yaw=10, hop=.5)), (s(1), dict(yaw=24, joy=.4)), (e(2), dict(joy=0, hop=0, yaw=32)), (s(3), dict(roll=8)), (e(4), dict(hap=1, roll=0)), (a, dict(hap=0, yaw=24, nod=4), .01), (e(5, .1), dict(sad=1, nod=8)), (s(6, -.15), dict(sad=0, nod=-3, yaw=32), .14), (s(6, .1), dict(joy=1), .15), (b, dict(joy=.5, yaw=18), .01), (e(7), dict(joy=0, hap=1)), (e(7, .5), dict(hap=0, nod=6, yaw=20)), (e(8), dict(yaw=36, nod=-5), .12), (d, dict(yaw=22, hap=1, joy=.5, nod=0), .01), (e(10, .6), dict(joy=0, roll=12, lean=6))],
             c=[(0, dict(yaw=-10)), (s(2), dict(yaw=-20)), (e(3), dict(yaw=12)), (s(4), dict(yaw=14, blush=.5)), (a, dict(yaw=-20, blush=0), .01), (s(5), dict(yaw=-24)), (s(6, .7), dict(lid=.65), .12), (b, dict(lid=1, yaw=-16), .01), (e(7, .2), dict(yaw=12, nod=4)), (s(8), dict(yaw=-22, nod=0, blush=.9)), (d, dict(yaw=10, blush=1.1), .01), (e(10, .3), dict(smile=1, yaw=-8))])
    W = dict(more=dict(snow=1))
    return go(20, [(0, 0, 'two', 1.0), (s(2, -.15), 0, 'cat', 1.5), (s(3, -.15), 0, 'pup', 1.45), (s(4, -.2), 0, 'two', 1.15), (a, 1, 'two', 1.05), (e(5, .15), 1, 'pup', 1.5), (b, 2, 'two', 1.05), (e(7, .2), 2, 'cat', 1.6), (e(8, .1), 2, 'pup', 1.65), (d, 0, 'two', 1.0), (e(10, .2), 0, 'duo', 1.45)],
        [P('20_street', 'snow', **W), P('20_gate', 'snow', **W), P('20_his', 'snow', **W)],
        {0: dict(c=[(0, .78, 3.3, 0), (a, .78, .2, 0), (d, .78, 3.3, 0), (L+.5, .78, .8, 0)], p=[(0, -.74, 3.25, 0), (a, -.74, .15, 0), (d, -.74, 3.25, 0), (L+.5, -.74, .75, 0)]), 1: dict(c=ST(.84, 0, -10), p=ST(-.8, 0, 8)), 2: dict(c=ST(.84, 0, -6), p=ST(-.82, 0, 8))}, A, hold_=[(d, L+1)], sfx=[(e(8, .1), 'boing2')])
def load(n): return globals()[f'ep{n}']()
