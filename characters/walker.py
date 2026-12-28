"""서서 걷는 먹구·뭉게. 얼굴·털·색은 pets.py 와 같고 몸만 선 자세(팔 2, 다리 2, 꼬리)로 다시 빚음."""
import candidates as K
from pets import *
from make_characters import mirror, character, mix, mask

HIP, LEG = .43, .13   # LEG: 앉은 몸보다 다리를 늘린 만큼
def body(kind):
    c = kind == 'cat'
    def f(P):
        head = [p for p in P if p[0][2] > 1.0]; w = .43 if c else .42
        T = [((0, .03, .68), (w, .37, .42), None, .13), ((0, -.02, .5), (w*.95, .37, .3), None, .1)]
        if c: T += [((0, .44, .36), (.1, .2, .1), rot(30, 0, 0), .06), ((.1, .64, .5), (.095, .12, .16), rot(-18, 14, 0), .06), ((.2, .68, .71), (.09, .1, .15), rot(8, 14, 0), .06)]
        else: T += [((.05, .42, .66), (.13, .16, .22), rot(-38, 0, 0), .07), ((.07, .56, .84), (.12, .13, .17), rot(-10, 0, 0), .06)]
        A = mirror((.47, -.06, .7), (.125, .14, .25), (0, -26, 0), .06)+mirror((.565, -.1, .5), (.125, .135, .13), k=.05)
        return head+T, A
    return f

class Walker(Pet):
    def __init__(s, kind, scale=1):
        K.STAND = body(kind); super().__init__(kind, (0, 0, 0), scale); K.STAND = None; st = K.INFO['style']; white = C('fffaf3'); cat = kind == 'cat'
        s.arm = {sg: (V(sg*.38, -.04, .88), V(sg*.57, -.1, .47)) for sg in (1, -1)}
        for d in s.parts:
            o, q = d['o'], d['q']; rt = np.repeat(q[::6], 6, 0) if o.type == 'CURVES' else q
            if o.name.startswith(('body', 'fur')) and d['arm'] is None:
                back = sm(rt[:, 1], .36, .5)*(rt[:, 2] < 1.2); d['tail'] = back*sm(rt[:, 2], .4, .9)
                if cat: d['w'] = d['w']*(1-back)
        s.legs = []; tone = lambda p: st(p*V(1, 1, 1)+V(0, 0, 0))
        def leg(p):   # 발끝은 흰 양말
            c, L = st(np.c_[p[:, 0], np.abs(p[:, 1])*0+.3, p[:, 2]*0+.62]); t = np.clip((.19-LEG-p[:, 2])/.05, 0, 1); return mix(c, white, t), L*(1-.35*t)
        for sg in (1, -1):
            n0 = {o.name for o in s.root.children}; character([((sg*.2, .0, .2), (.165, .17, .3), None, .05), ((sg*.21, -.09, .105-LEG), (.165, .235, .115), None, .07)], leg, 48000, ((-1, -1, -.3), (1, 1, 1)), s.root)
            s.legs += [dict(o=o, q=pts(o), sg=sg) for o in s.root.children if o.name not in n0]
    def pose(s, p):
        """leg1/leg-1: 허벅지 앞뒤 각도(+가 앞), lift±1: 발 들기, swing±1: 팔 앞뒤, 나머지는 Pet.pose 와 같음"""
        p = dict(p)
        for sg in (1, -1):
            k = p.get(f'swing{sg}', 0)
            if f'arm{sg}' not in p: a, b = s.arm[sg]; p[f'arm{sg}'] = a+rot(-k, 0, 0) @ (b-a)
        Pet.pose(s, p)
        for d in s.legs:
            sg = d['sg']; h = V(sg*.2, .02, HIP); q = (d['q']-h) @ rot(-p.get(f'leg{sg}', 0), 0, sg*p.get('splay', 4)).T+h+V(0, 0, p.get(f'lift{sg}', 0)); put(d['o'], q @ rot(0, p.get('lean', 0)*.4, 0).T)
    def place(s, x, y, heading, z=0): s.root.location = (x, y, z+LEG*s.root.scale[0]); s.root.rotation_euler = (0, 0, math.radians(heading))

def walk(ph, amp=1, p=None):
    """걸음 위상(라디안) -> 자세값. 몸은 디딜 때 낮고 지나갈 때 높음"""
    s, c = math.sin(ph), math.cos(ph); o = dict(leg1=27*s*amp, swing1=-26*s*amp, lift1=.075*max(0, c)*amp, lean=3.2*c*amp, bob=.045*abs(c)*amp); o.update({'leg-1': -27*s*amp, 'swing-1': 26*s*amp, 'lift-1': .075*max(0, -c)*amp})
    return {**(p or {}), **{k: v+(p or {}).get(k, 0) for k, v in o.items()}}
