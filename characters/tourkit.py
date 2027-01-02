"""걸어 다니는 판의 공용 도구: 장소 밑그림(실제 크기: 1 = 22cm), 조명, 걷기·연기·소품. 화별 내용은 tours.py"""
from tour import *
import numpy as np
from story import EP
from acts import ACT
sin = lambda t, f: math.sin(2*math.pi*f*t)
EYE = dict(y=-5.4, z=1.1, tz=1.5); FW = 3.89
def ground(c, y1=90, w=60): slab(-w, w, -9, y1, -.1, 0, c)
def tree(x, y, h, leaf=None, tr='5b4a3f'):
    slab(x-.4, x+.4, y-.4, y+.4, 0, h, tr); [slab(min(x, x+q), max(x, x+q), y-.1, y+.1, h*.55+abs(q), h*.55+.2+abs(q), tr) for q in (-3.5, -2, 2.6, 4)]
    if leaf: [ball((x+dx, y+.3, h+dz), (r, r*.8, r*.7), shade(leaf)) for dx, dz, r in ((-2.4, -.6, 2.6), (2.2, -.2, 2.8), (0, 1.8, 3.0))]
def bench(x, y, c='8a5f3c'): slab(x-3.4, x+3.4, y, y+1.4, 1.95, 2.15, c); slab(x-3.4, x+3.4, y+1.3, y+1.45, 2.6, 3.9, c); [slab(x+q-.12, x+q+.12, y+.1, y+1.3, 0, 1.95, '2c3038') for q in (-2.8, 2.8)]
def lamp(x, y, c='ffe0a0'): slab(x-.2, x+.2, y, y+.4, 0, 13, '2c3038'); ball((x, y+.2, 13.5), (.9, .9, 1), shade(c))
def towers(y, xs, c, h=70, win='8fb0d0'):
    for x in xs: slab(x, x+22, y, y+10, 0, h+(x*7 % 23), c); [slab(x+2+i*5, x+5+i*5, y-.5, y, 6+j*8, 11+j*8, win) for i in range(4) for j in range(8)]
def rail(y, c='5d6670', h=5): slab(-40, 40, y, y+.2, h-.25, h, c); slab(-40, 40, y, y+.15, h*.5, h*.5+.12, c); [slab(x-.12, x+.12, y, y+.2, 0, h, c) for x in range(-40, 41, 3)]
def water(y0, c, far, sky): slab(-200, 200, y0, 260, -3, -2.9, c); slab(-300, 300, 262, 264, -3, 7, far); [slab(x, x+9, 255, 262, -3, 14+(x*13 % 31), far) for x in range(-200, 200, 14)]; slab(-200, 200, 140, 143, 9, 11, 'aab0b8'); [slab(x-1.5, x+1.5, 140, 143, -3, 9, 'aab0b8') for x in range(-190, 200, 32)]
# ---- 장소 ----
def sakura(): ground('d9cfc0'); slab(-60, 60, 5, 60, 0, .25, '8fb070'); [tree(x, 9, 9, 'f7c9d6') for x in (-19, -8, 3.5, 14)]; [tree(x, 20, 11, 'f9d6e0') for x in (-14, -2, 9, 20)]; bench(-4, 5.2); bench(9, 5.2); towers(90, (-60, 10), 'dfe3ea')
def river(): ground('c9b9a4', 7.5); rail(6.5); water(8, 'e0a070', '9a7f8f', 'f6b080'); ball((9, 250, 30), (9, 2, 9), shade('ffe29a')); lamp(-3.6, 5.6)
def alley(): ground('b7aea6'); slab(-6.4, -5.2, -9, 45, 0, 9, 'b5694c'); slab(5.2, 6.4, -9, 45, 0, 8, 'd8cdbd'); slab(-5.3, -5.1, 6, 10, 0, 8, '4f7a68'); slab(5.1, 5.3, 9, 14, 0, 7.5, '3d6a9a'); slab(4.2, 4.6, 6, 6.4, 0, 24, '9a958e'); [slab(-5, -3.9, y, y+1.1, 0, 1.2, 'a65f3e') for y in (3.2, 4.8)]; [ball((-4.4, y+.5, 1.9), (.8, .8, .9), shade('5f9a5a')) for y in (3.2, 4.8)]; slab(-16, -6.4, 14, 40, 0, 26, 'c08060'); slab(6.4, 16, 10, 40, 0, 22, 'd5c4a8'); slab(-9, 9, 60, 64, 0, 30, 'b99a80')
def ginkgo(): ground('c8bfb2'); slab(-60, 60, 4.6, 5, 0, .5, 'a9a49c'); slab(-60, 60, 5, 40, 0, .1, '8b8b8e'); [tree(x, 4.2, 10, 'f3c02e') for x in (-17, -6.5, 5, 16)]; [tree(x, 26, 11, 'f0b828') for x in (-22, -10, 1, 12, 24)]; [slab(x, x+16, 34, 44, 0, 26, c) for x, c in ((-46, 'c9a38a'), (-28, 'e2d8c8'), (-10, 'b57a5c'), (8, 'd9cfc0'), (26, 'a99a8c'))]; [ball((x*2.3 % 9-4.5+x, 1.5+(x*7 % 3), .02), (.35, .3, .03), shade('f3c02e'), seg=12) for x in range(-13, 14)]
def bakery(): ground('d6d0c6', 5); slab(-14, 14, 5, 5.4, 0, 18, 'f3ead9'); slab(-5.6, 1.4, 4.9, 5, 2.6, 9, 'ffe2b0'); slab(-5.8, 1.6, 4.7, 5, 2.3, 2.6, '8fb7a8'); slab(2.3, 6, 4.8, 5, 0, 9.4, '6fa392'); slab(2.9, 5.4, 4.7, 4.8, 3, 8.6, 'ffe2b0'); slab(-6.2, 6.6, 3, 5, 9.8, 10.3, 'f2b8b0'); [slab(-5+i*1.5, -4+i*1.5, 5.0, 5.6, 3, 3.9+(i % 3)*.4, 'e2a45c') for i in range(4)]; slab(-4.6, -2.8, 3.3, 4.5, 0, 1.3, 'c9a06a'); ball((-3.7, 3.9, 2.0), (1.1, .8, .9), shade('f5b7c4'))
def picnic(): ground('8fb35c', 26); slab(-4.2, 4.2, -2.2, 3.4, 0, .05, 'e9d6b8'); [slab(-4.2, 4.2, y, y+.3, .05, .06, 'd2654f') for y in (-1.5, 0, 1.5, 3)]; slab(2.5, 4.3, 3.6, 4.9, 0, 1.5, 'b98650'); water(27, 'd9a77c', '9a8a90', ''); tree(-7, 13, 11, '7fa050'); tree(9, 18, 12, '8fae58')
def shops():
    ground('cfcac2'); slab(-60, 60, 7.6, 8, 0, 24, 'b06a4e')
    for x, c, a in ((-20, 'e9e2d4', '3f6b5a'), (-10.5, '9c5a44', 'e6c27a'), (-1, 'f2efe8', '35507a'), (8.5, 'b9b2a6', 'c9584a'), (18, 'dcc9ae', '4a4a4e')): slab(x-4.6, x+4.6, 7.2, 7.7, 0, 13, c); slab(x-4, x+1.2, 7, 7.2, 1.8, 9, 'cfe0e8'); slab(x+1.8, x+4, 7, 7.2, 0, 9.2, '6b4a35'); slab(x-4.3, x+4.3, 5.8, 7.2, 9.6, 10, a); slab(x-3.6, x-2.4, 5.8, 6.8, 0, 1.2, 'a65f3e'); ball((x-3, 6.3, 2.0), (.9, .8, 1), shade('5f9a5a'))
def doldam(): ground('cdbfa8'); slab(-60, 60, 6.5, 7.5, 0, 9.5, 'b9ab98'); [slab(-60+i*2.6+(j % 2)*1.3, -57.6+i*2.6+(j % 2)*1.3, 6.4, 6.5, .2+j*1.5, 1.5+j*1.5, ('c9bba6', 'a99a86', 'd6c9b4')[(i*5+j) % 3]) for i in range(46) for j in range(6)]; slab(-60, 60, 5.6, 8.4, 9.5, 10.3, '4a4a50'); [tree(x, 12, 15, '9fbf6a') for x in (-20, -7, 6, 19)]
def kitchen(): slab(-14, 14, -9, 8.4, -.1, 0, 'c79a66'); slab(-14, 14, 8.4, 8.6, 0, 13, 'f3efe8'); slab(-8, 2.3, 5.6, 8.4, .4, 3.8, 'e9e2d6'); slab(-8, 2.4, 5.4, 8.4, 3.8, 4.0, 'c9b59a'); [slab(x-.03, x+.03, 5.55, 5.6, .5, 3.7, '9a8f80') for x in (-5.6, -3.2, -.8)]; slab(-8, 2.3, 6.9, 8.4, 6.9, 10.6, 'efe9de'); slab(-3.6, -1.4, 6, 7.8, 4, 4.12, '2a2a2e'); slab(-3, -1.9, 6.4, 7.5, 4.1, 5, 'c9584a'); slab(2.6, 6.6, 5.0, 8.4, 0, 8.3, 'd9dde0'); slab(2.6, 6.6, 4.95, 5, 3.3, 3.4, '8a9096'); slab(2.9, 3.05, 4.8, 5, 4, 6.4, 'a9b0b6'); slab(-.4, .6, 6.5, 7.6, 4, 5.4, 'f4f4f2')
def foodtruck(): ground('b3b0ac', 40); slab(-7, 5.6, 6, 13, 1.4, 11.5, 'e8b23c'); slab(-5.6, 3.2, 5.9, 6, 5.0, 9.6, 'ffe7bd'); slab(-6, 3.6, 3.6, 6, 9.7, 10, 'd2553f'); slab(-5.8, 3.4, 5.2, 6, 4.7, 5, 'f5f1e8'); [cyl_(x, 6.3, 1.3) for x in (-4.8, 3.6)]; slab(3.7, 5.1, 5.9, 6, 3, 8, 'f5f1e8'); tree(-10, 18, 13, '7fa050'); tree(9, 20, 13, '8fae58'); towers(70, (-40, -10, 20), 'cdd5df')
def cyl_(x, y, r): o = ball((x, y, r), (r, .35, r), shade('2a2a2e')); return o
def park(): ground('d2c4ac'); slab(-60, 60, 5, 60, 0, .2, '86ad5c'); [tree(x, 13, 11, '6f9f4e') for x in (-21, -9, 4, 17)]; bench(-9.5, 5.4); bench(3.5, 5.4); slab(10, 13, 9, 12, 6, 6.3, 'd2553f'); [slab(x-.15, x+.15, y-.15, y+.15, 0, 9, '3f7ab0') for x in (10, 13) for y in (9, 12)]; [slab(13+i*.8, 13.9+i*.8, 9.6, 11.4, 5.6-i*.75, 5.9-i*.75, 'f0c040') for i in range(8)]; towers(80, (-60, -28, 6, 34), 'd5d9e0')
def bedroom(): slab(-14, 14, -9, 8.4, -.1, 0, 'c79a66'); slab(-14, 14, 8.4, 8.6, 0, 13, 'f1e8da'); slab(-1.4, 7, 4.4, 8.2, .5, 2.0, 'f7f3ec'); slab(-1.4, 7, 4.2, 6.9, 1.9, 2.5, 'cfd8e2'); slab(-1.6, 7, 8.1, 8.4, 0, 4.6, 'b98a5c'); slab(.0, 2.4, 7.2, 8, 2.5, 3.6, 'ffffff'); slab(-3, -1.8, 6.8, 8.2, 0, 2.3, 'b98a5c'); ball((-2.4, 7.5, 3.4), (.65, .6, .6), shade('ffd48a')); slab(-5.6, -3.5, 7.6, 7.9, 0, 7.6, 'c99a6a'); slab(-5.4, -3.7, 7.5, 7.6, .3, 7.3, 'cfe0e8'); slab(.6, 6, 8.3, 8.4, 5.6, 11.4, 'bcd8f0'); slab(-5, 5, .8, 3.9, 0, .05, 'eadfd2')
def livingday(): slab(-14, 14, -9, 8.4, -.1, 0, 'c79a66'); slab(-14, 14, 8.4, 8.6, 0, 13, 'f1e8da'); slab(-5.2, 3.6, 4.6, 8.0, .35, 2.0, 'b9a78f'); slab(-5.2, 3.6, 7.0, 8.1, 2.0, 4.0, 'b9a78f'); slab(3.4, 4.3, 4.6, 8.0, .35, 2.9, 'b9a78f')
def campus(): ground('c9b8a0'); slab(-60, 60, 5, 22, 0, .2, '7fae58'); slab(-34, 30, 24, 34, 0, 24, 'a9553f'); [slab(x, x+2.6, 23.7, 24, 3+j*7, 7+j*7, 'dfe8ee') for x in range(-32, 28, 5) for j in range(3)]; slab(-6, 6, 22, 24, 0, 15, 'e9e2d4'); [slab(x-.5, x+.5, 21, 22, 0, 13, 'f3eee4') for x in (-5, -1.7, 1.7, 5)]; [tree(x, 11, 11, '6f9f4e') for x in (-19, -8.5, 9, 20)]; bench(1.5, 5.4); bench(-15, 5.4)
def platform(): slab(-60, 60, -9, 7, -.1, 0, 'c4c2be'); slab(-60, 60, 5.0, 6.2, 0, .03, 'e6b82e'); slab(-60, 60, 7, 7.4, 0, 14, 'b9c2c8'); [slab(x-1.9, x+1.9, 6.9, 7, .1, 9.6, '7f98a6') for x in (-9, -4.8, 0, 4.8, 9)]; [slab(x-.12, x+.12, 6.8, 7, 0, 9.6, 'e8ecee') for x in (-7, -2.4, 2.4, 7)]; slab(-60, 60, 6.7, 7, 9.7, 11.6, '2f6fb0'); slab(-60, 60, -9, 7.4, 13.8, 14, 'eceeee'); slab(-20, 20, 1.5, 2.3, 13.6, 13.8, 'ffffff')
def rooftop(): ground('b9aa96', 9); slab(-30, 30, 8, 8.6, 0, 4.6, 'cfc4b2'); towers(60, (-52, -26, 2, 28), 'a98f92', 20, 'ffd58a'); [slab(x, x+12, 120, 130, 0, 40+(x*13 % 30), '8f7f95') for x in range(-110, 110, 17)]; slab(-5, -3.4, 6, 7.4, 0, 1.6, 'a65f3e'); ball((-4.2, 6.7, 3), (1.1, 1, 1.5), shade('5f8a55')); slab(3.6, 6.4, 5.6, 7.4, 1.9, 2.1, '9a6a42'); [slab(x-.1, x+.1, 5.8, 7.2, 0, 1.9, '5a4030') for x in (3.8, 6.2)]; [ball((x, 7.6, 10.2-.5*math.cos(x*1.2)), (.16, .16, .2), shade('ffd98a'), seg=12) for x in np.arange(-6, 6.1, 1)]
def market():
    ground('8f8a86'); slab(-60, 60, 12, 13, 0, 22, '6a5a55')
    for x, c in ((-21, '3f7ab0'), (-11, 'd2553f'), (-1, 'e8a23c'), (9, '4f9a6a'), (19, 'd2553f')): slab(x-4.4, x+4.4, 6, 9, 0, 4, 'c9ced2'); slab(x-4.7, x+4.7, 4.6, 9.5, 10, 10.5, c); [slab(x+q-.12, x+q+.12, 5, 5.2, 0, 10, '9aa0a6') for q in (-4.5, 4.5)]; [ball((x+q, 6.6, 8.6), (.4, .4, .45), shade('ffdf9a')) for q in (-2.4, 2.4)]; [slab(x-3.6+i*2.5, x-1.6+i*2.5, 6.4, 8, 4, 4.7, ('c0341e', 'e0a040', 'd98a5a')[i]) for i in range(3)]
def store(): ground('9a9894', 5); slab(-20, 20, 5.2, 5.6, 0, 20, '8a8f96'); slab(-6.4, 6.4, 5.0, 5.2, 9.8, 11.8, '2f8f6a'); slab(-6.2, 1.4, 5.0, 5.2, 1.2, 9.6, 'eaf4ff'); [slab(-6+i*2.5, -4+i*2.5, 5.6, 6.4, 1.4, 6, ('d2553f', 'e8b23c', '3f7ab0')[i]) for i in range(3)]; slab(2, 6, 4.9, 5.2, 0, 9.5, 'cfdbe4'); slab(-5.4, -2.8, 2.9, 4.6, 3.1, 3.3, 'f4f4f2'); slab(-4.2, -4, 3.7, 3.9, 0, 3.1, 'dddddd')
def citynight(): rooftop()
L_ = lambda *a: list(a)
NOON = L_(((-3, -4, 6), 330, (1, .97, .92), 3), ((3.5, -3, 4), 170, (.86, .93, 1), 3), ((1.5, 3.4, 5), 250, (1, .95, .85), 1.5))
GOLD = L_(((-3, -4, 4), 230, (1, .86, .72), 3.5), ((3.4, -2, 3.4), 170, (1, .74, .5), 2), ((1.8, 3.4, 4.4), 420, (1, .68, .4), 1.2))
NITE = L_(((-3, -4.4, 4), 190, (.82, .86, 1), 3.5), ((3.2, -2, 3.8), 190, (1, .8, .56), 1.8), ((-.5, 3.2, 4), 300, (1, .76, .48), 1.6))
HOME = L_(((-1.8, -4, 5), 230, (1, .87, .7), 3), ((2.6, -1.5, 4.4), 150, (1, .85, .66), 2), ((0, 4, 5.4), 200, (1, .84, .62), 2))
HDAY = L_(((-2.4, -4, 5), 290, (1, .96, .9), 3.2), ((3, -2, 4), 150, (.95, .96, 1), 3), ((1, 4, 5), 220, (1, .95, .86), 2))
TVNT = L_(((-1.6, -4.4, 3), 210, (.66, .78, 1), 2.4), ((2.8, -1, 4), 150, (1, .78, .5), 1.6), ((2, 4, 4), 200, (1, .74, .44), 1.4))
LOOK = dict(rain=dict(light=NITE, tint=(1.1, 1.12, 1.16), world=((.5, .58, .72), .6)), snow=dict(light=NITE, tint=(1.0, 1.02, 1.06), world=((.45, .56, .8), .6)), noon=dict(light=NOON, tint=(1.17, 1.15, 1.13), world=((.8, .88, 1), .75)), gold=dict(light=GOLD, tint=(1.17, 1.16, 1.15), world=((.9, .72, .62), .55)), nite=dict(light=NITE, tint=(1.06, 1.04, 1.03), world=((.4, .46, .66), .5)),
            home=dict(light=HOME, tint=(1.15, 1.13, 1.09), world=((.95, .86, .74), .5)), hday=dict(light=HDAY, tint=(1.21, 1.19, 1.16), world=((.95, .94, .92), .7)), tv=dict(light=TVNT, tint=(.93, .93, 1), world=((.4, .44, .6), .42)), bed=dict(light=TVNT, tint=(1.09, 1.03, .97), world=((.4, .44, .6), .42)))   # bed: tv와 같은 조명, 합칠 때 색만 따뜻하게
# ---- 연기 ----
BASE = dict(p=dict(yaw=0, nod=0, roll=0, lean=0, sad=0, joy=0, hop=0, hap=0, doze=0, reach=0, chew=0, puff=0, shiver=0, open=0), c=dict(yaw=0, nod=0, roll=0, lean=0, lid=1., smile=0, blush=0, reach=0, up=0, open=0))
def mirror_act(A): return {w: [(k[0], {n: (-v if n in ('yaw', 'roll', 'lean') else v) for n, v in k[1].items()}, *k[2:]) for k in A[w]] for w in 'pc'}   # 앉은 판과 좌우가 반대
def build(ep, title_len, talk, shots, places, paths, act, hold_=(), sit=(), props=None, carry=None, look=(), side=None, extra=None, top=0, post=None, sfx=()):
    """places: [dict(bg,set,look,mode='side'|'in', t0,t1,...)]  paths: {장소번호: dict(c=[(t,x,y,방향)], p=[...])}  shots: [(t, 장소, 'two|cat|pup|duo', 확대)]"""
    G = 48; N = int(title_len*G)+2; tt = np.arange(N)/G; ns = {}; pan = {}
    def interp(ks, t): return np.array([key(t, *[(k[0], k[i]) for k in ks]) for i in (1, 2, 3)])
    gait = {}
    for pi, P in paths.items():
        for w in 'cp':
            q = np.array([interp(P[w], t) for t in tt]); v = np.r_[0, np.hypot(np.diff(q[:, 0])+P.get('v', 0)/G, np.diff(q[:, 1]))]*G; r = np.r_[0, np.abs(np.diff(q[:, 2]))]*G/170; sp = v+r; sp = np.convolve(np.pad(sp, 5, 'edge'), np.ones(11)/11, 'valid'); gait[pi, w] = np.cumsum(sp)/G*9.6+(1.1 if w == 'p' else 0), np.clip(sp/.55, 0, 1)
    def gph(pi, w, t): i = min(int(t*G), N-1); a, b = gait[pi, w]; return float(a[i]), float(b[i])
    side_x = lambda pi, t: paths[pi].get('v', 0)*(t-places[pi]['t0'])-paths[pi].get('v', 0)*(places[pi]['t1']-places[pi]['t0'])/2
    pos = lambda pi, w, t: interp(paths[pi][w], t)
    SC = []
    for t0, pi, kind, *z in shots:
        z = z[0] if z else dict(two=1, cat=1.7, pup=1.72, duo=1.3)[kind]; P = places[pi]; s = dict(cam=dict(EYE, **({'wide': 2.5} if P.get('mode') == 'side' else {})), p=pi, bg=P['bg'], set=P['set'], t=t0, **LOOK[P['look']], snow=0); s.update(P.get('more', {}))
        if P.get('mode') == 'side': s['pan'] = lambda t, pi=pi: side_x(pi, t)/FW
        def close(t, pi=pi, kind=kind, z=z, t0=t0, wide=P.get('mode') == 'side'):
            c, p = pos(pi, 'c', t), pos(pi, 'p', t); q = c if kind == 'cat' else p if kind == 'pup' else (c+p)/2; dep = (5.4+q[1])/5.4; k = z*dep*(1+.02*(t-t0)); H = {'cat': 1.8, 'pup': 1.72, 'duo': 1.55, 'two': 1.5}[kind]-(.3 if P_sit(t) else 0); X = q[0]*.93; lim = (1-1/k)/2*5.4*dep/(50/36)*.98 if k > 1 else 0
            if not wide: X = min(max(X, -lim), lim)
            return X, q[1]-.1, H, k
        if kind == 'two': s['push'] = lambda t, pi=pi, z=z: z*(5.4+(pos(pi, 'c', t)[1]+pos(pi, 'p', t)[1])/2)/5.4
        else: s['close'] = close
        if kind in ('cat', 'pup'): s['mid'] = kind[0]
        SC.append(s)
    P_sit = lambda t: any(a <= t < b for a, b in sit)
    def step(t):
        pi = SC[[k for k, s in enumerate(SC) if t >= s['t']-1e-6][-1]]['p']; return 2 if max(gph(pi, 'c', t)[1], gph(pi, 'p', t)[1]) > .15 or track('p', t)['joy'] > .5 else 3
    def track(w, t):
        v = dict(BASE[w])
        for k in act[w]:
            if t < k[0]: break
            u = 1 if k[0] == 0 else float(sm(t, k[0], k[0]+(k[2] if len(k) > 2 else .28)))
            for n_, q in k[1].items(): v[n_] = v.get(n_, 0)*(1-u)+q*u
        return v
    def flap(t, who): return max([0]+[(.35+.6*abs(math.sin((t-x[1])*2*math.pi*2.6+.6)))*sm(t, x[1]-.04, x[1]+.05)*(1-sm(t, x[1]+x[2]-.05, x[1]+x[2]+.08)) for x in talk if x[3] == who])
    bl = {w: [x for x in np.cumsum(np.random.default_rng(ep*7+(w == 'c')).uniform(1.5, 3.1, 14)) if x < title_len] for w in 'pc'}; blk = lambda w, t: any(0 <= t-b < .12 for b in bl[w]); PR = {}
    def act_(cat, pup, t, k):
        pi = SC[k]['p']; Q, P = track('c', t), track('p', t); dx = side_x(pi, t) if places[pi].get('mode') == 'side' else 0; seat = P_sit(t)
        qc, qp = pos(pi, 'c', t), pos(pi, 'p', t); joy = P['joy']; hop = max(joy*abs(sin(t, 1.7))*.1, P['hop']*abs(sin(t, 1.25))*.05); sad = P['sad'] > .5; fp, fc = flap(t, 'p'), flap(t, 'c')
        near = lambda yaw, h: float(np.clip(yaw-.85*(h if abs(h) < 100 else 0), -43, 43))
        p = dict(br=.012*sin(t, .5), pout=int(sad), smL=int(sad), smR=0, ear=joy*(.1-.24*abs(sin(t+.1, 1.7))), wag=.13*sin(t, 3.4)*max(joy, P['hap']*.7, P['hop'], .2*(not sad)), nod=P['nod'], lean=P['lean']*.6, yaw=near(P['yaw'], qp[2]), roll=P['roll']*.85+joy*5*sin(t, .85), shut='‿' if P['doze'] > .5 else '⌒')
        p['cheek1'] = p['cheek-1'] = min(.55*P['sad']+.9*P['puff'], .62)*(1-.5*float(fp > .05)); p['chew'] = P['chew']*abs(sin(t, 3))*.8; p['lid'] = 1.72 if P['hap'] > .5 or P['doze'] > .5 or blk('p', t) else 0; p['open'] = max(fp*(.6 if P['doze'] > .5 else 1), P['open'])
        s_, up = Q['smile'], Q['up']; c = dict(br=.012*sin(t+.3, .4), angry=-13*s_, smL=s_*.95+up*.9, smR=s_*.95+up*1.5, open=max(fc*.75, Q['open']), lid=Q['lid'], blush=round(float(Q['blush']), 2), nod=Q['nod'], roll=Q['roll'], lean=Q['lean']*.6, yaw=near(Q['yaw'], qc[2]))
        if blk('c', t): c['lid'] = 1.72; c['shut'] = '‿'
        if s_ > .8: c['lid'] = 1.72; c['shut'] = '⌒'
        gc, ac = gph(pi, 'c', t); gp, ap = gph(pi, 'p', t)
        if seat:
            for d, z in ((c, 0), (p, .3)): d.update({'leg1': 80+2*sin(t+z, .5), 'leg-1': 80-3*sin(t+z, .6), 'splay': 13, 'bob': -.27})
        else: c = walk(gc, ac, c); p = walk(gp, ap*1.05, p)
        cat.place(qc[0]+dx, qc[1], qc[2], c.pop('bob')); pup.place(qp[0]+dx+.012*P['shiver']*sin(t, 7.7), qp[1], qp[2], p.pop('bob')*.92+hop); bpy.context.view_layer.update()
        W = {'c': (cat, c), 'p': (pup, p)}
        if extra: extra(t, cat, pup, c, p, P, Q, PR)
        for o in PR.values():
            o.hide_render = True
            for h in o.children_recursive: h.hide_render = True
        for (a, b, who, name, how, sc) in carry or ():     # how: two(두 손) / 1·-1(한 손) / (x,y,z)(바닥)
            if not a <= t < b: continue
            o = PR[name]; o.hide_render = False
            for h in o.children_recursive: h.hide_render = bool(h.get('eaten', 0) and t >= h['eaten'])
            o.scale = (sc,)*3
            if isinstance(how, tuple) and isinstance(how[0], str): pass   # ('ear', 쪽)=귀에 댐, ('up', 쪽)=앞으로 세워 듦
            elif isinstance(how, tuple): o.location = (how[0]+dx, how[1], how[2]); continue
            w, d = W[who]; rise = float(sm(t, a, a+.3)) if a > .1 and not any(q[1] == a and q[3] == name for q in carry) else 1; l = V(0, -.95 if name[0] == 'f' and who == 'p' else -.74, .2 if name[0] == 'f' else .3 if name == 'milk' else .36 if name == 'phone2' else .5) if how == 'two' else V(how*.62, -.44, .26) if isinstance(how, int) else V(how[1]*.7, -.34, 1.2) if how[0] == 'ear' else V(how[1]*.3, -.66, .62) if how[0] == 'up' else V(0, -.5, .5); l = l+V(0, .3, -.25)*(1-rise); M_ = np.array(w.root.matrix_world)
            o.location = (M_ @ np.r_[l, 1])[:3]; o.rotation_euler = (0, 0, w.root.rotation_euler[2])
            for sg in ((1, -1) if how == 'two' else (how[1],) if isinstance(how, tuple) else (how,)): d[f'arm{sg}'] = w.arm[sg][1]*(1-rise)+(l+(V(sg*.4, .24, .08) if how == 'two' and name[0] == 'f' and who == 'p' else V(sg*.26 if how == 'two' else 0, .1, .12)))*rise
        if P['reach'] > .01 and 'reach' in PR_AT: w = PR_AT['reach'](t, cat, PR); r = P['reach']; tgt = (np.linalg.inv(np.array(pup.root.matrix_world)) @ np.r_[w, 1])[:3]; p['arm1'] = pup.arm[1][1]*(1-r)+tgt*r
        for a, b in hold_:
            if a <= t < b:
                h = float(sm(t, a, a+.35)*(1-sm(t, b-.25, b))) if a > 0 and all(abs(a-s['t']) > .02 for s in SC) else float(1-sm(t, b-.25, b)) if all(abs(b-s['t']) > .02 for s in SC) and b < title_len else 1.
                a0, b0 = c.get('arm-1', cat.arm[-1][1]), p.get('arm1', pup.arm[1][1]); hold(cat, pup, c, p, -1, 1, 1, V(0, -.08, .05)); c['arm-1'] = a0*(1-h)+c['arm-1']*h; p['arm1'] = b0*(1-h)+p['arm1']*h
        if post: post(t, cat, pup, c, p, PR)
        cat.pose(c); pup.pose(p)
    PR_AT = {}
    def props_():
        if props: props(PR, PR_AT)
    def ev(crunch, tap, whoosh):
        o = []; I = [(s['t'], s['p']) for s in SC]+[(title_len, 0)]
        for w in 'cp':
            for (a, pi), (b, _) in zip(I, I[1:]):
                g_, am = gait[pi, w]; ph = np.floor(g_/math.pi); [o.append((i/G, tap()*(.75 if w == 'c' else .5)*(.6 if places[pi]['look'] in ('noon', 'gold', 'nite') else 1))) for i in range(int(a*G)+1, min(int(b*G), N)) if ph[i] > ph[i-1] and am[i] > .3 and not P_sit(i/G)]
        cut = [(b['t']-.2, whoosh()) for a, b in zip(SC, SC[1:]) if a['p'] != b['p']]; return o+cut
    return dict(LEN=title_len, TALK=talk, SC=SC, step=step, act=act_, props=props_, ev=ev, TOP=top, SFX=sfx, RAIN=[(s['t'], b) for s, b in zip(SC, [q['t'] for q in SC[1:]]+[title_len]) if s.get('rain')], SIDE=side or dict(c=790, p=290))
