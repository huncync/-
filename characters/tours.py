"""1~6, 8~10화 걸어 다니는 판: 장소, 동선, 컷, 연기. (7화는 tour07.py)  뭉게=왼쪽, 먹구=오른쪽. 방향 0=화면 앞, 44=오른쪽으로, -44=왼쪽으로"""
from tourkit import *
import tourprops as TP, couple
from story import TALK1 as EP1
from tour07 import hall
def ep1():
    A = dict(p=[(0, dict(yaw=34, hap=0, joy=.3)), (1.4, dict(yaw=28, roll=8, joy=0)), (2.75, dict(yaw=2, roll=0, joy=.6), .01), (3.7, dict(joy=0)), (4.55, dict(yaw=36)), (5.25, dict(reach=1, lean=8), .33), (5.95, dict(hap=1, yaw=4, joy=.5)), (6.8, dict(reach=0, lean=0, joy=1)), (7.5, dict(joy=0)), (8.25, dict(yaw=8, roll=14, lean=8, hap=1), .01), (10.75, dict(hap=0, roll=4, lean=2, yaw=38), .2), (12.7, dict(hap=1, roll=12, yaw=26))],
             c=[(0, dict(yaw=-6)), (.6, dict(yaw=-24)), (1.6, dict(yaw=2), .01), (2.75, dict(yaw=0), .01), (5.5, dict(up=1, yaw=8, roll=5), .18), (6.85, dict(up=0, yaw=0, roll=0), .2), (7.6, dict(yaw=-20)), (8.25, dict(yaw=4), .01), (9.1, dict(yaw=-26, nod=5, blush=.7)), (9.7, dict(yaw=-8, smile=1, blush=1.2)), (10.8, dict(smile=0, yaw=14, nod=0, roll=0), .12), (12.2, dict(yaw=20, blush=1.1))])
    def props(PR, AT): AT['reach'] = lambda t, cat, PR: (np.array(cat.root.matrix_world) @ np.r_[V(-.2, -.7, 1.06), 1])[:3]
    return build(1, 13.5, EP1, [(0, 0, 'two'), (1.6, 0, 'cat', 1.6), (2.75, 1, 'two', 1.2), (7.05, 1, 'cat', 1.6), (8.25, 2, 'two'), (9.55, 2, 'duo', 1.5), (12.25, 2, 'cat', 1.55), (12.95, 2, 'two', 1.1)],
        [dict(bg='01_sakura', set=sakura, look='noon', mode='side', t0=0, t1=2.75), dict(bg='01_river', set=river, look='gold'), dict(bg='01_alley', set=alley, look='nite')],
        {0: dict(v=1.05, c=[(0, .85, .1, 44)], p=[(0, -.8, -.1, 44)]), 1: dict(c=[(0, .62, .05, 0)], p=[(0, -.74, -.1, 0)]), 2: dict(c=[(8.25, .76, 3.4, 0), (13.5, .76, -.1, 0)], p=[(8.25, -.72, 3.35, 0), (13.5, -.72, -.15, 0)])}, A, hold_=[(8.25, 13.5)], props=props)
def ep2():
    A = dict(p=[(0, dict(sad=1, puff=.7, yaw=-16, nod=-4)), (2.55, dict(yaw=46, nod=3), .15), (3.4, dict(yaw=-20, nod=-5)), (4.1, dict(yaw=-30), .01), (5.3, dict(yaw=14, nod=10)), (5.9, dict(sad=0, puff=0, joy=1, yaw=14, nod=0), .16), (7.9, dict(joy=0, hap=1)), (8.3, dict(hap=0, yaw=10), .01), (9.7, dict(yaw=30, roll=9)), (11.6, dict(yaw=34)), (13.05, dict(roll=-9)), (13.9, dict(hap=1, yaw=10, roll=14, lean=8))],
             c=[(0, dict(yaw=-20)), (1.8, dict(yaw=-28)), (2.65, dict(lid=.7), .12), (3.4, dict(lid=1)), (4.1, dict(yaw=-20), .01), (5.8, dict(yaw=-24)), (6.8, dict(blush=.35)), (7.6, dict(yaw=14)), (8.3, dict(yaw=20), .01), (11.2, dict(yaw=-4, lid=.6, blush=1), .14), (12.0, dict(yaw=24, lid=.95)), (13.3, dict(lid=.65, yaw=6), .14), (13.9, dict(lid=1)), (14.3, dict(smile=1, roll=-4))])
    def props(PR, AT): PR['cake'] = TP.cake()
    return build(2, 15.5, couple.TALK[2], [(0, 0, 'two'), (1.7, 0, 'cat', 1.6), (2.55, 0, 'two'), (4.1, 1, 'two'), (4.85, 1, 'cat', 1.45), (5.75, 1, 'two', 1.05), (6.15, 1, 'pup', 1.5), (8.3, 2, 'two', 1.2), (9.85, 2, 'pup', 1.55), (11.4, 2, 'cat', 1.6), (13.05, 2, 'two', 1.25)],
        [dict(bg='02_ginkgo', set=ginkgo, look='noon', mode='side', t0=0, t1=4.1), dict(bg='02_bakery', set=bakery, look='noon'), dict(bg='02_picnic', set=picnic, look='gold')],
        {0: dict(v=-1.0, c=[(0, .75, .1, -44)], p=[(0, -.7, -.1, -44), (1.7, -.9, -.1, -44), (2.55, -.9, -.1, -44), (2.8, -.9, -.1, -10), (3.4, -.9, -.1, -44), (4.1, -1.1, -.1, -50)]),
         1: dict(c=[(4.1, 2.0, .1, -50), (5.0, .85, 0, -34), (5.6, .8, 0, -20), (7.4, .8, 0, 0)], p=[(4.1, -.8, 0, -62), (5.4, -.8, 0, -62), (5.95, -.78, 0, 20), (7.2, -.78, 0, 20), (7.8, -.78, 0, 0)]), 2: dict(c=[(0, .84, .2, 0)], p=[(0, -.84, .15, 0)])}, A, sit=[(8.3, 99)], props=props,
        carry=[(0, 0, 'c', 'cake', 'two', 1.1), (4.1, 7.0, 'c', 'cake', 'two', 1.1), (7.0, 8.3, 'p', 'cake', 'two', 1.15), (8.3, 99, 'c', 'cake', (0, -.8, .06), 1.12)])
def ep3():
    A = mirror_act(ACT[3])
    return build(3, 15.8, EP[3]['talk'], [(0, 0, 'two'), (2.1, 0, 'cat', 1.6), (3.15, 0, 'two'), (4.9, 1, 'two'), (5.9, 1, 'pup', 1.55), (7.05, 1, 'cat'), (8.55, 1, 'two', 1.1), (10.35, 2, 'two'), (11.85, 2, 'pup', 1.5), (13.0, 2, 'cat', 1.65)],
        [dict(bg='03_shops', set=shops, look='noon', mode='side', t0=0, t1=4.9), dict(bg='03_doldam', set=doldam, look='noon'), dict(bg='03_alley', set=alley, look='gold')],
        {0: dict(v=.95, c=[(0, .88, .1, 44)], p=[(0, -.84, -.1, 44)]), 1: dict(c=[(4.9, 0, .1, 40), (5.7, .8, 0, 0)], p=[(4.9, -1.6, -.05, 40), (5.8, -.8, -.05, 20), (6.0, -.8, -.05, 10), (6.5, -.95, -.05, -55), (8.45, -.95, -.05, -55), (8.8, -.75, -.05, 20)]),
         2: dict(c=[(10.35, .76, 3.6, 0), (14.2, .76, 0, 0)], p=[(10.35, -.74, 3.55, 0), (14.2, -.74, -.05, 0)])}, A, hold_=[(10.35, 15.8)])
def ep4():
    A = mirror_act(ACT[4]); A['c'] = [k if k[0] not in (11.2, 12.3) else (k[0], dict(yaw=-10 if k[0] == 11.2 else -14)) for k in A['c']]
    def props(PR, AT): PR['bowl'] = TP.bowl()
    return build(4, 15.3, EP[4]['talk'], [(0, 0, 'two'), (2.25, 0, 'cat', 1.55), (3.1, 0, 'pup', 1.5), (4.35, 1, 'two'), (5.05, 1, 'pup', 1.55), (6.15, 1, 'two', 1.05), (8.55, 2, 'cat', 1.6), (9.95, 2, 'two', 1.1), (11.45, 2, 'cat', 1.65), (12.6, 2, 'two', 1.15)],
        [dict(bg='04_living', set=livingday, look='hday'), dict(bg='04_kitchen', set=kitchen, look='hday'), dict(bg='07_hall', set=hall, look='home')],
        {0: dict(c=[(0, 1.25, .3, -44), (1.1, .85, 0, -10)], p=[(0, -1.4, .2, 44), (1.0, -.95, 0, 20), (3.0, -.8, -.1, 10)]), 1: dict(c=[(4.35, -.1, .2, 44), (5.3, .85, .1, 10), (6.2, .85, .1, 10), (6.6, .95, .1, 60), (7.1, 1.2, .1, 60), (7.7, 1.1, .1, 0)], p=[(4.35, -1.75, .1, 44), (5.3, -.85, 0, 0), (7.0, -.85, 0, 10), (7.7, -.5, 0, 24)]),
         2: dict(c=[(8.55, .8, 0, -8), (12.3, .8, 0, -8), (12.6, .78, .9, -6), (13.3, .78, 0, -6)], p=[(8.55, -.8, 0, 10)])}, A, props=props, carry=[(0, 0, 'c', 'bowl', 'two', 1.1), (12.6, 99, 'c', 'bowl', 'two', 1.15)])
def ep5():
    A = mirror_act(ACT[5]); A['c'] = [(k[0], {n: v for n, v in k[1].items() if n not in ('reach', 'lean')}, *k[2:]) for k in A['c']]
    def props(PR, AT): PR['f1'] = TP.fry((4.4, 6.35, 8.35)); PR['f2'] = TP.fry(); AT['reach'] = lambda t, cat, PR: np.array(PR['f1'].location)+V(-.05, -.02, .5)
    return build(5, 16.0, EP[5]['talk'], [(0, 0, 'two', 1.1), (1.9, 0, 'cat', 1.55), (2.65, 1, 'two'), (3.9, 1, 'duo', 1.45), (5.05, 1, 'pup', 1.55), (6.0, 1, 'duo', 1.45), (6.8, 1, 'pup', 1.55), (8.0, 1, 'duo', 1.45), (8.85, 1, 'cat', 1.6), (9.9, 2, 'pup', 1.5), (11.45, 2, 'two', 1.1), (13.05, 2, 'cat', 1.4), (14.25, 2, 'two', 1.2)],
        [dict(bg='05_truck', set=foodtruck, look='noon'), dict(bg='05_park', set=park, look='noon', mode='side', t0=2.65, t1=9.9), dict(bg='05_river', set=river, look='nite')],
        {0: dict(c=[(0, 1.3, .3, -30), (.7, .8, 0, -6)], p=[(0, -.8, 0, -30), (1.8, -.8, 0, -30), (2.4, -.75, 0, 20)]), 1: dict(v=.62, c=[(0, .78, .05, 36)], p=[(0, -.66, -.15, 40)]),
         2: dict(c=[(9.9, .82, 0, -8)], p=[(9.9, -.8, 0, 6)])}, A, props=props,
        carry=[(0, 9.9, 'c', 'f1', -1, 1.25), (9.9, 13.05, 'p', 'f1', 'two', 1.25), (13.15, 14.25, 'c', 'f2', -1, 1.3), (14.25, 99, 'p', 'f2', 'two', 1.3)])
def ep6():
    A = mirror_act(ACT[6]); A['p'] += [(10.3, dict(roll=8, lean=4, nod=6), .01)]; A['p'].sort(key=lambda k: k[0])
    def props(PR, AT): PR['pop'] = TP.popcorn()
    return build(6, 16.0, EP[6]['talk'], [(0, 0, 'two'), (2.1, 0, 'cat', 1.55), (2.85, 1, 'two', 1.15), (5.0, 1, 'pup', 1.55), (5.75, 1, 'two', 1.2), (7.55, 1, 'pup', 1.5), (8.75, 1, 'cat', 1.55), (10.3, 2, 'two'), (12.05, 2, 'cat', 1.6), (13.5, 2, 'two', 1.2)],
        [dict(bg='06_kitchen', set=kitchen, look='home'), dict(bg='06_living', set=livingday, look='tv'), dict(bg='06_bedroom', set=bedroom, look='bed')],
        {0: dict(c=[(0, .2, .4, 30), (1.9, .95, .1, 10)], p=[(0, -1.7, .2, 40), (1.6, -.8, 0, 20)]), 1: dict(c=[(0, .76, .5, 0)], p=[(0, -.74, .45, 0)]), 2: dict(c=[(10.3, -.1, .3, 40), (13.2, .8, 0, 10), (13.7, .8, 0, 0)], p=[(10.3, -1.6, .2, 40), (13.2, -.72, -.05, 10), (13.7, -.72, -.05, 0)])}, A,
        hold_=[(10.3, 16)], sit=[(2.85, 10.3)], props=props, carry=[(0, 2.85, 'p', 'pop', 'two', 1.05), (2.85, 10.3, 'c', 'pop', (0, -.45, .05), 1.1)])
def ep8():
    A = mirror_act(ACT[8])
    return build(8, 16.0, EP[8]['talk'], [(0, 0, 'pup', 1.55), (1.7, 0, 'two'), (4.1, 1, 'two'), (4.9, 1, 'pup', 1.5), (5.6, 1, 'cat', 1.55), (8.05, 1, 'two', 1.05), (9.8, 2, 'two', 1.1), (11.0, 2, 'cat', 1.55), (12.35, 2, 'pup', 1.55), (13.7, 2, 'cat', 1.65), (15.05, 2, 'two', 1.2)],
        [dict(bg='08_campus', set=campus, look='noon', mode='side', t0=0, t1=4.1), dict(bg='08_platform', set=platform, look='hday'), dict(bg='08_roof', set=rooftop, look='gold')],
        {0: dict(v=1.0, c=[(0, .85, .1, 44)], p=[(0, -.84, -.1, 44)]), 1: dict(c=[(4.1, .2, .2, 44), (4.8, .85, .1, 40), (6.3, .85, .1, 40), (6.9, .85, .05, -20), (8.2, .85, .05, -20), (8.8, .7, .05, -24)], p=[(4.1, -1.5, .1, 44), (4.9, -.8, 0, 24), (8.0, -.8, 0, 24), (8.6, -.95, 0, 10)]),
         2: dict(c=[(9.8, .85, 0, 20), (10.4, .85, 0, 20), (10.9, .9, 0, 46), (12.8, .9, 0, 46), (13.4, .8, 0, 0)], p=[(9.8, -1.7, .2, 44), (10.7, -.8, 0, 20), (12.4, -.8, 0, 0)])}, A, hold_=[(14.9, 16)])
def ep9():
    A = mirror_act(ACT[9])
    return build(9, 16.0, EP[9]['talk'], [(0, 0, 'two', 1.05), (1.1, 0, 'cat', 1.55), (1.9, 0, 'pup', 1.55), (3.5, 1, 'two', 1.05), (5.3, 1, 'cat', 1.6), (7.45, 1, 'pup', 1.5), (9.05, 2, 'two'), (10.25, 2, 'cat', 1.6), (11.75, 2, 'pup', 1.5), (13.2, 2, 'two')],
        [dict(bg='09_bedroom', set=bedroom, look='hday'), dict(bg='06_kitchen', set=kitchen, look='home'), dict(bg='09_market', set=market, look='nite', mode='side', t0=9.05, t1=16)],
        {0: dict(c=[(0, 1.3, .3, -44), (1.0, .85, 0, -14)], p=[(0, -.8, .1, -30), (.3, -.8, .1, 0)]), 1: dict(c=[(3.5, .3, .2, 40), (4.2, .85, .05, 0)], p=[(3.5, -1.5, .1, 40), (4.2, -.8, 0, 20), (8.5, -.8, 0, 20), (8.9, -.8, 0, -50)]), 2: dict(v=.8, c=[(0, .84, .1, 42)], p=[(0, -.8, -.1, 42)])}, A, hold_=[(13.2, 16)])
def ep10():
    A = mirror_act(ACT[10])
    def props(PR, AT): PR['h'] = TP.heart()
    def extra(t, cat, pup, c, p, P, Q, PR): k = key(t, (0, 0), (12.0, 0), (12.25, 1.2), (12.4, 1)); PR['h'].scale = (max(k, .01)*.8,)*3
    R = build(10, 16.0, EP[10]['talk'], [(0, 0, 'two'), (1.35, 0, 'cat', 1.55), (2.5, 0, 'pup', 1.5), (4.0, 1, 'two', 1.05), (5.6, 1, 'pup', 1.55), (7.1, 2, 'cat', 1.55), (9.9, 2, 'cat', 1.8), (11.45, 2, 'two', 1.05), (13.1, 2, 'two', 1.2)],
        [dict(bg='10_store', set=store, look='nite'), dict(bg='06_bedroom', set=bedroom, look='bed'), dict(bg='10_roof', set=rooftop, look='nite')],
        {0: dict(c=[(0, .1, .3, 44), (1.2, .85, .05, 20), (2.8, .85, .05, 0)], p=[(0, -1.6, .2, 44), (.9, -.85, 0, 20)]), 1: dict(c=[(4.0, 1.25, .3, -40), (4.9, .85, 0, -10)], p=[(4.0, -.8, 0, 10), (6.6, -.8, 0, 10), (7.0, -.9, 0, -50)]), 2: dict(c=[(7.1, .82, 0, -4)], p=[(7.1, -.95, 0, -55), (10.2, -.95, 0, -55), (10.8, -.8, 0, 12)])}, A, hold_=[(13.2, 16)], props=props, extra=extra, top=.8,
        carry=[(12.0, 99, 'c', 'h', (0, -.2, 2.55), .8)])
    return R
def load(n): return {1: ep1, 2: ep2, 3: ep3, 4: ep4, 5: ep5, 6: ep6, 8: ep8, 9: ep9, 10: ep10}[n]()
