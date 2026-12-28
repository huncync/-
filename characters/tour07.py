"""7화 손 시리다는 여친 — 눈 오는 길 → 카페 앞 → 집 현관 → 거실"""
from tour import *
LEN = 15.8
TALK = __import__('story').EP[7]['talk']
def step(t): return 2 if t < 5.0 or 9.3 <= t < 11.1 or t > 12.6 else 2
sin = lambda t, f: math.sin(2*math.pi*f*t)
def flap(t, who): return max([0]+[(.35+.6*abs(math.sin((t-x[1])*2*math.pi*2.6+.6)))*sm(t, x[1]-.04, x[1]+.05)*(1-sm(t, x[1]+x[2]-.05, x[1]+x[2]+.08)) for x in TALK if x[3] == who])
# ---- 배경 밑그림 ----
def street():
    slab(-30, 30, -9, 60, -.1, 0, 'e9edf5'); slab(-30, 30, 2.6, 3.0, 0, .35, 'cfd6e2')
    for x in (-13, -1, 11): slab(x, x+9, 16, 20, 0, 22, 'b9a994'); [slab(x+.8+i*2, x+1.8+i*2, 15.8, 16, 1.5+j*2.6, 2.9+j*2.6, 'ffd58a' if (i*3+j*5+int(x)) % 4 == 0 else '5a6b86') for i in range(4) for j in range(7)]
    for x in (-5.2, 1.6, 8.0): slab(x-.06, x+.06, 4.2, 4.32, 0, 5.4, '3c4250'); ball((x, 4.2, 5.6), (.3, .3, .36), shade('ffe0a0'))
    for x in (-8.5, -3, 4.2, 11): slab(x-.15, x+.15, 7, 7.3, 0, 2.5, '5b4a3f'); ball((x, 7, 4), (1.7, 1.3, 1.9), shade('eef2fa'))
def cafe():
    slab(-20, 20, -9, 3, -.1, 0, 'dfe4ee'); slab(-9, 9, 3, 3.4, 0, 12, '6b4b3a'); slab(-2.6, 1.2, 2.9, 3, .9, 4.2, 'ffcf87'); slab(1.6, 3.2, 2.9, 3, 0, 4.2, 'd9a25e'); slab(-3, 3.6, 1.6, 3, 4.5, 4.9, '2f5146')
    for x in (-3.3,): slab(x-.35, x+.35, 2, 2.7, 0, .8, '7a5a44'); ball((x, 2.3, 1.5), (.6, .5, .9), shade('4a7a55'))
def hall():
    slab(-3, 3, -9, 9, -.1, 0, 'c79a66'); slab(-3.2, -2.6, -9, 9, 0, 8, 'f3eee6'); slab(2.6, 3.2, -9, 9, 0, 8, 'f3eee6'); slab(-3, 3, 9, 9.2, 0, 8, 'f3eee6'); slab(-1.1, 1.1, 8.8, 9, 0, 5.2, '6a7480'); slab(1.7, 2.6, 2.5, 7.5, 0, 5.6, 'e6d8c2'); slab(-2.6, -2.5, 3, 5, 2, 4.6, 'cfe0ea'); slab(-9, 9, -9, 12, 6.6, 6.8, 'ffffff')
def living():
    slab(-9, 9, -9, 7, -.1, 0, 'c79a66'); slab(-9, 9, 7, 7.2, 0, 9, 'f1e8da'); slab(-2.6, 2.6, 4, 6.4, 0, 1.0, 'b9a78f'); slab(-2.6, 2.6, 5.7, 6.5, 1, 2.2, 'b9a78f'); slab(.3, 4.4, 6.9, 7, 2.6, 7, '1f2c4a'); slab(-3.7, -3.6, 5, 5.1, 0, 3.9, '40342c'); ball((-3.6, 5, 4.1), (.55, .55, .45), shade('ffd48a')); slab(-2.6, 2.6, .8, 3.2, 0, .03, 'e8dccb'); slab(-1.9, -.7, 6.9, 7, 3.2, 4.8, 'c99a6a')
DUSK = [((-3, -4, 5), 260, (.72, .84, 1), 4), ((3.5, -2, 3.2), 150, (1, .78, .5), 1.5), ((1.6, 3.2, 4.6), 260, (1, .76, .45), 1), ((-3, 3, 3), 90, (.6, .75, 1), 2)]
CAFE = [((-3, -4.5, 4), 170, (.75, .85, 1), 4), ((-.6, 2.6, 2.8), 330, (1, .7, .36), 2.4), ((3.4, -2.5, 3.6), 190, (1, .82, .58), 1.6)]
HOME = [((-1.8, -4, 5), 230, (1, .87, .7), 3), ((2.6, -1.5, 4.4), 150, (1, .85, .66), 2), ((0, 4, 5.4), 200, (1, .84, .62), 2)]
SC = [dict(t=0, bg='07_street', set=street, cam=dict(wide=2.5, y=-6.0, z=1.35, tz=1.75), pan=lambda t: -.62+1.24*t/5.0, light=DUSK, dy=-.08, push=lambda t: 1.1, tint=(.9, .94, 1.02), world=((.45, .56, .8), .55)),
      dict(t=5.0, bg='07_cafe', set=cafe, cam=dict(y=-5.4, z=1.4, tz=1.6), light=CAFE, dy=-.06, push=lambda t: 1.06+.06*sm(t, 5.8, 9.2), tint=(.94, .94, .96), world=((.42, .5, .72), .5)),
      dict(t=9.3, bg='07_hall', set=hall, cam=dict(y=-6.2, z=1.5, tz=1.7), dy=-.1, push=lambda t: 1.12, light=HOME, world=((.95, .86, .74), .5)),
      dict(t=11.1, bg='07_hall', set=hall, cam=dict(y=-6.2, z=1.5, tz=1.7), close=(.62, .05, 1.5, 1.75), light=HOME, world=((.95, .86, .74), .5)),
      dict(t=12.6, bg='07_living', set=living, cam=dict(y=-6.6, z=1.6, tz=1.6), dy=-.14, push=lambda t: 1.26, light=HOME, tint=(1, .95, .87), world=((.95, .84, .7), .45))]
def props(): pass
def act(cat, pup, t, k):
    blk = lambda *at: any(abs(t-b) < .07 for b in at); u = t-SC[k]['t']; W2 = 2*math.pi*1.75
    c = dict(lid=1.0, open=flap(t, 'c')*.75, br=.012*sin(t+.3, .4)); p = dict(open=flap(t, 'p'), br=.012*sin(t, .5), shut='⌒')
    if blk(1.4, 4.0, 6.2, 8.8, 12.2, 14.3): c['lid'] = 1.72
    if blk(.9, 3.2, 6.6, 10.0, 13.6): p['lid'] = 1.72
    if k == 0:      # 나란히 걷기. 뭉게는 손을 모아 호호
        x = SC[0]['pan'](t)*3.9*1.02; c = walk(W2*t, 1, c); p = walk(W2*t*1.12+.8, 1.05, p); shiver = .012*sin(t, 9)*(t < 3.6)
        for sg in (1, -1): h = key(t, (0, 1), (2.4, 1), (2.8, .35), (3.4, .35), (3.8, 0)); p[f'arm{sg}'] = pup.arm[sg][1]*(1-h)+V(sg*.14, -.62, .84)*h
        c['yaw'] = key(t, (0, -10), (1.4, -10), (1.65, -52), (2.3, -52), (2.6, -12), (3.6, -12), (3.9, -46), (4.8, -46), (5, -30)); p['yaw'] = key(t, (0, -14), (1.3, -14), (1.7, 10), (2.4, 10), (2.7, -12), (3.6, -12), (4.0, 12), (5, 0)); p['nod'] = key(t, (0, 9), (1.3, 6), (2.6, 0)); p['roll'] = 3*sin(t, .9)
        cat.place(x+.92, .12, 44, c['bob']); pup.place(x-.86+shiver, -.1, 44, p['bob'])
    elif k == 1:    # 카페 앞에 멈춰 섬. 먹구가 손을 내밈
        st = 1-sm(t, 5.35, 5.8); c = walk(W2*t, st, c); p = walk(W2*t*1.12+.8, st, p); g = key(t, (0, 0), (6.6, 0), (7.0, 1)); h = key(t, (0, 0), (7.35, 0), (7.75, 1)); joy = key(t, (0, 0), (7.8, 0), (8.0, 1), (9.1, 1)); hop = joy*abs(sin(t, 1.7))*.1
        cx, px = key(t, (5.0, .1), (5.8, .8)), key(t, (5.0, -1.5), (5.8, -.8)); c['yaw'] = key(t, (5, 0), (5.6, 0), (5.9, 26), (6.5, 26), (6.8, -16), (7.3, -8)); c['nod'] = key(t, (6.5, 0), (6.8, 5)); c['blush'] = round(float(key(t, (7.6, 0), (8.6, 1))), 2); c['roll'] = key(t, (7.7, 0), (8.2, -4))
        p['roll'] = joy*6*sin(t, .85)+key(t, (5.2, 0), (5.5, 8), (6.4, 8), (6.8, 0)); p['ear'] = joy*(.1-.22*abs(sin(t+.1, 1.7))); p['yaw'] = key(t, (5, 0), (5.5, 14), (6.8, 14), (7.3, 6)); p['wag'] = .12*sin(t, 3.6)*(.3+.7*joy)
        if joy > .5 and t < 8.9: p['lid'] = 1.72
        cat.place(cx, 0, key(t, (5, 40), (5.8, -26)), c.get('bob', 0)); pup.place(px, -.05, key(t, (5, 44), (5.8, 30)), p.get('bob', 0)+hop)
        c['arm-1'] = cat.arm[-1][1]*(1-g)+V(-.62, -.46, .74)*g if h <= 0 else None
        if c['arm-1'] is None: del c['arm-1']; hold(cat, pup, c, p, -1, 1, 1, V(0, -.12, .06+.05*joy*sin(t, 1.7))); q0 = V(-.62, -.46, .74); c['arm-1'] = q0*(1-h)+c['arm-1']*h; p['arm1'] = pup.arm[1][1]*(1-h)+p['arm1']*h
        elif g > 0: pass
    elif k in (2, 3):   # 현관에서 손잡고 걸어 들어옴
        st = 1-sm(t, 10.7, 11.05); y = key(t, (9.3, 3.4), (9.31, 3.4)) if t < 9.31 else 3.4-(min(t, 10.9)-9.31)*2.1; c = walk(W2*t, st, c); p = walk(W2*t+math.pi, st, p)
        c['blush'] = 1; c['yaw'] = key(t, (9.3, 0), (9.6, 18), (10.1, 18), (10.5, -20), (11.3, -20), (11.5, 6)); c['nod'] = key(t, (9.3, 0), (11.4, 0), (11.6, 7), (12.6, 7)); p['yaw'] = key(t, (9.3, 0), (9.6, 0), (10.0, 30)); p['roll'] = key(t, (9.9, 0), (10.2, 10), (11.1, 10)); p['wag'] = .1*sin(t, 3.4)
        cat.place(.78, y, 0, c['bob']); pup.place(-.76, y-.05, 0, p['bob']); hold(cat, pup, c, p, -1, 1, 1, V(0, -.08, .04+.04*st*sin(t, 1.75)))
    else:           # 거실: 말하고 나서 손잡은 채 창가로 걸어감
        g = sm(t, 13.75, 14.2); turn = 180*sm(t, 13.6, 14.15); y = -.2+max(0, t-14.0)*1.9; c = walk(W2*t, g, c); p = walk(W2*t+math.pi, g, p); sq = key(t, (12.9, 0), (13.05, 1), (13.5, 0))
        c['blush'] = 1; c['yaw'] = key(t, (12.6, -24), (13.5, -24), (13.8, 0), (14.6, 0), (15.0, 34)); p['yaw'] = key(t, (12.6, 24), (13.5, 24), (13.8, 0), (14.5, 0), (14.9, -36)); p['wag'] = .15*sin(t, 3.8); p['roll'] = key(t, (12.6, 6), (13.6, 6), (14.0, 0), (14.6, 0), (15.0, -10))
        if 13.05 < t < 13.7: p['lid'] = 1.72; c['smile'] = 1
        r = math.radians(turn); cat.place(.78*math.cos(r), y+.78*math.sin(r), turn, c['bob']); pup.place(-.76*math.cos(r), y-.76*math.sin(r), turn, p['bob']+.06*sq)
        hold(cat, pup, c, p, -1, 1, 1, V(0, 0, .05+.05*sin(t, 1.75)*g+.08*sq))
    if c.pop('smile', 0): c['smL'] = c['smR'] = .9; c['angry'] = -12
    cat.pose(c); pup.pose(p)

SIDE = dict(c=790, p=290)   # 말풍선 위치
SNOW = {0: 1, 1: .8}        # 눈 내리는 장면(양)
def ev(crunch, tap, whoosh):   # 발소리: 눈길은 뽀드득, 집은 톡톡
    o = [(i/3.5+.07, crunch()*(.8 if i % 2 else 1)) for i in range(int(5.5*3.5))]+[(i/3.5+.2, crunch()*.6) for i in range(int(5.3*3.5))]
    return o+[(9.35+i/3.5, tap()) for i in range(5)]+[(14.1+i/3.5, tap()) for i in range(5)]+[(9.05, whoosh())]
