"""에피소드 1 「볼베개」 5초 애니메이션.
사용법: python animate_nap.py <프레임폴더> [가로픽셀] [샘플수] [시작] [끝] [간격]
이미 만든 프레임은 건너뜀(중단 후 이어하기 가능).
"""
import sys, os, math, time, numpy as np
import make_characters as M
from make_characters import V, C, bpy, S, rot
a = sys.argv; OUT = a[1]; W = int(a[2]) if len(a) > 2 else 720; SPP = int(a[3]) if len(a) > 3 else 12
A, B, ST = (int(a[i]) if len(a) > i else d for i, d in ((4, 0), (5, 120), (6, 1)))
FPS = 24; os.makedirs(OUT, exist_ok=True)

bear, ham, cam = M.setup('duo', '', W, SPP)
Rx = lambda d: rot(d, 0, 0)
bear.location = (-.71, .12, .05); ham.location = (.8, -.14, .05)
cam.location.y = -8.3; cam.data.dof.focus_distance = 7.75

BY, HY = -.0, -.0
for r_, (x_, z_) in ((bear, (.29, 1.47)), (ham, (.255, 1.17))):  # 털 표면 바로 앞 위치 찾기
    b_ = [o for o in r_.children if o.name.startswith('body')][0]; q_ = np.array([v.co[:] for v in b_.data.vertices])
    n_ = q_[np.hypot(q_[:, 0]-x_, q_[:, 2]-z_) < .05][:, 1].min()-.052
    if r_ is bear: BY = n_
    else: HY = n_
# 볼록이 눈꺼풀(깜빡임)과 벌린 입
e = np.array(ham['eyes']).reshape(2, 3)
for c, x in zip(e, (1, -1)): M.eyelid(c, .118, x, ham, .2, C('f6bd8c'), 0)
mouth = M.ball((0, -.612, .955), (.07, .04, .065), M.mat('open', C('7a2a2c'), .6), ham)

# 감은 눈 선 (꾸벅이 ‿ , 볼록이 ⌒)
SHUT = {}
def shut(root, x, z, w, h, y, rad):
    u = np.linspace(-1, 1, 9); p = np.c_[x+u*w, y+.05*np.abs(u)**2+.03*u*np.sign(x), z+h*(1-u*u)]
    o = M.tube(p, rad, M.MOUTH, root); SHUT[o.name] = root.name
for sg in (1, -1):
    x = sg*.29; shut(bear, x, 1.5, .115, -.055, BY, .0135)
    x = sg*.255; shut(ham, x, 1.14, .095, .06, HY, .0125)
EYES = {bear.name: [c for o, c, _ in M.LIDS[:6:3]], ham.name: list(e)}

# ---------- 쉬는 자세 저장 ----------
lid = {o.name: (c, up) for o, c, up in M.LIDS}
def pts(o):
    if o.type == 'MESH': n = len(o.data.vertices); at = o.data.vertices; k = 'co'
    elif o.type == 'CURVES': at = o.data.attributes['position'].data; n = len(at); k = 'vector'
    else: at = o.data.splines[0].points; return np.array([p.co[:3] for p in at])
    b = np.empty(n*3, 'f'); at.foreach_get(k, b); return b.reshape(-1, 3).astype(float)
def put(o, p):
    if o.type == 'MESH': o.data.vertices.foreach_set('co', p.astype('f').ravel()); o.data.update()
    elif o.type == 'CURVES': o.data.attributes['position'].data.foreach_set('vector', p.astype('f').ravel()); o.data.update_tag()
    else: o.data.splines[0].points.foreach_set('co', np.c_[p, np.ones(len(p))].astype('f').ravel()); o.data.update_tag()
REST = {r.name: [(o, pts(o)) for o in r.children] for r in (bear, ham)}
EYEOBJ = {o.name for r in (bear, ham) for o, q in REST[r.name] if o.type == 'MESH' and o.name.startswith('ball')
          and any(np.linalg.norm(q-c, axis=1).max() < .16 for c in EYES[r.name])}

# ---------- 타임라인 (초, 값) ----------
def key(t, *ks):
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t < t1:
            u = min(max((t-t0)/(t1-t0), 0), 1); return v0+(v1-v0)*u*u*(3-2*u)
    return ks[-1][1]
sm = lambda x, a, b: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a), 0, 1))
def blink(t, *at): return max(max(0, 1-abs(t-b)/.1) for b in at)
def pose(t):
    p = {}
    # 꾸벅이
    p['nod'] = key(t, (0, 2), (.45, 5), (1.15, 21), (1.3, 21), (1.45, -6), (1.62, 1), (2.1, 1), (2.7, 9), (2.85, 7), (3.45, 12), (5, 13))
    p['roll'] = key(t, (0, 0), (1.15, -3), (1.45, 0), (2.2, 0), (2.85, 5), (3.4, 18), (3.55, 15), (3.75, 16), (5, 16))
    p['lean'] = key(t, (0, 0), (2.7, 0), (3.4, 5), (5, 5))
    p['lid'] = key(t, (0, 1.0), (.5, 1.3), (.95, 1.72), (1.32, 1.72), (1.42, .55), (1.95, .6), (2.35, 1.2), (2.5, 1.05), (2.9, 1.72), (5, 1.72))
    p['jump'] = key(t, (0, 0), (1.32, 0), (1.42, .05), (1.55, 0), (5, 0))
    p['br'] = math.sin(t*2*math.pi/(2.4))*(.012 if t < 3.4 else .02)
    # 볼록이
    p['up'] = key(t, (0, 0), (.35, 0), (.75, 1), (1.15, 1), (1.45, .15), (1.8, 0), (5, 0))
    p['open'] = key(t, (0, 0), (.55, 0), (.78, 1), (1.05, 1), (1.18, 0), (5, 0))
    p['eat'] = key(t, (0, 0), (.8, 0), (1.12, 1), (5, 1))
    p['cheek'] = key(t, (0, 0), (1.05, 0), (1.3, 1.25), (1.42, .9), (1.55, 1), (5, 1))
    p['chew'] = math.sin((t-1.4)*2*math.pi*2.9)*key(t, (0, 0), (1.4, 0), (1.55, 1), (2.9, 1), (3.2, 0), (5, 0))
    p['tilt'] = key(t, (0, 0), (3.15, 0), (3.42, 11), (3.6, 7.5), (3.8, 8.5), (5, 8.5))
    p['hblink'] = max(blink(t, .25, 2.05, 3.42, 4.0, 4.24), key(t, (0, 0), (4.5, 0), (4.72, 1), (5, 1)))
    p['bob'] = -abs(p['chew'])*.008
    return p

PIV = V(0, .05, 1.0); HC = V(0, 0, 1.52); HR = V(.76, .66, .64)
def lidwarp(q, c, up, s):
    d = q-c; r = np.linalg.norm(d, axis=1, keepdims=True); d = d/r; ct = np.clip(d @ up, -1, 1); th = np.arccos(ct)
    ax = d-ct[:, None]*up; ax /= np.linalg.norm(ax, axis=1, keepdims=True)+1e-9
    return c+r*(np.cos(th*s)[:, None]*up+np.sin(th*s)[:, None]*ax)
def head_xf(p): return rot(0, p['roll'], 0) @ Rx(p['nod'])
def bear_def(q, p):
    w = sm(q[:, 2], .92, 1.22)*sm(q[:, 2]-.35*np.clip(np.abs(q[:, 0])-.42, 0, 1)*(q[:, 2] < 1.1), .85, 1.15)
    bw = np.exp(-((q-V(0, -.1, .62))**2/V(.6, .6, .4)**2).sum(1))
    q = q+(q-V(0, .1, .62))*(bw*p['br']*2.2)[:, None]
    h = (q-PIV) @ head_xf(p).T+PIV+V(0, 0, p['jump']+p['br']*.8)
    q = q*(1-w[:, None])+h*w[:, None]
    q = q @ rot(0, p['lean'], 0).T
    return q
def world(o): return np.array(o.matrix_world)
def ham_def(q, p, name=''):
    if name.startswith('seed'):
        c = V(0, -.75, .7); k = p['eat']
        q = c+(q-c)*(1-.45*k)+V(0, .0, .13)*p['up']+V(0, .3, .13)*k
    else:
        x = np.abs(q[:, 0]); hw = np.exp(-(((x-.15)/.17)**2+((q[:, 1]+.68)/.17)**2+((q[:, 2]-.62)/.13)**2)**1.5)
        q = q+hw[:, None]*V(0, -.02, .15)*p['up']
        for s, amt in ((-1, .27), (1, .17)):  # 볼 부풀리기 (꾸벅이 쪽이 더 큼)
            cc = V(s*.42, -.3, .93); g = np.exp(-(((q-cc)/V(.27, .3, .25))**2).sum(1))
            q = q+g[:, None]*(V(s*.75, -.5, .05)*amt*(p['cheek']+.16*p['chew']*s))
        jw = np.exp(-((q[:, 0]/.2)**2+((q[:, 1]+.6)/.2)**2+((q[:, 2]-.96)/.07)**2))
        q = q+jw[:, None]*V(.012, 0, .014)*p['chew']
    q = q @ rot(0, p['tilt'], 0).T+V(0, 0, p['bob'])*np.clip(q[:, 2:], 0, 1)
    return q
def squish(q, p, MB, MH):
    """꾸벅이 머리에 닿은 부분이 말랑하게 눌림"""
    w = q @ MH[:3, :3].T+MH[:3, 3]; l = (w-MB[:3, 3]) @ MB[:3, :3]
    R = head_xf(p); L = rot(0, p['lean'], 0)
    h = ((l @ L)-PIV-V(0, 0, p['jump'])) @ R+PIV
    d = M.ell(h, HC, HR); push = np.clip(np.logaddexp(0, -(d+.0)/.02)*.02, 0, .3); push[d > .12] = 0
    n = (h-HC)/HR**2; n /= np.linalg.norm(n, axis=1, keepdims=True)
    return q+(((n*push[:, None]) @ R.T @ L.T) @ MB[:3, :3].T) @ MH[:3, :3]

def apply(t):
    p = pose(t); bpy.context.view_layer.update(); MB, MH = world(bear), world(ham)
    for o, q in REST[bear.name]:
        cl = float(sm(p['lid'], 1.3, 1.66))
        if o.name in SHUT: o.hide_render = cl < .75
        if o.name in lid: q = lidwarp(q, *lid[o.name], p['lid'])
        if o.name in lid or o.name in EYEOBJ: q = q+V(0, .2, 0)*cl; o.hide_render = cl > .75
        put(o, bear_def(q, p))
    for o, q in REST[ham.name]:
        if o.name in lid:
            s = 1.7*p['hblink']; o.hide_render = s < .5 or s > 1.35
            if o.hide_render: continue
            q = lidwarp(q, *lid[o.name], s)
        if o.name in SHUT: o.hide_render = p['hblink'] < .8
        if o.name in EYEOBJ: o.hide_render = p['hblink'] > .8
        if o is mouth:
            o.hide_render = p['open'] < .05; c = V(0, -.612, .955); q = c+(q-c)*V(.7+.3*p['open'], 1, max(p['open'], .05))
        if o.name.startswith('seed'): o.hide_render = p['eat'] > .93
        q = ham_def(q, p, o.name); put(o, squish(q, p, MB, MH))

R = S.render; R.use_persistent_data = True; S.cycles.seed = 5
S.cycles.max_bounces = 12; S.cycles.transmission_bounces = 11; S.cycles.glossy_bounces = 10
S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .04
full = os.path.join(OUT, 'bg.png')
if not os.path.exists(full) and ST == 1:
    apply(0); R.filepath = full; bpy.ops.render.render(write_still=True)
if ST == 1:  # 움직이는 영역만 다시 계산
    R.use_border = True; R.use_crop_to_border = True
    R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = 0, 1, .2, .74
for i in range(A, B, ST):
    f = os.path.join(OUT, f'{i:04d}.png')
    if os.path.exists(f): continue
    t0 = time.time(); apply(i/FPS); t1 = time.time(); R.filepath = f; bpy.ops.render.render(write_still=True)
    print(f'FRAME {i} pose {t1-t0:.1f}s render {time.time()-t1:.1f}s', flush=True)
