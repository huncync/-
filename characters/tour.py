"""걸어 다니며 장소가 바뀌는 판. 사용법:
  python tour.py <화> layout <폴더>             장면마다 배경 밑그림(구도용) 저장
  python tour.py <화> <폴더> [가로=720] [샘플=8] [프레임,쉼표]   캐릭터만(투명 배경+그림자) 렌더링"""
import sys, os, time, importlib
from walker import *
FOC = 50/36
def cam_of(c):   # 기본 카메라
    return {**dict(x=0, y=-5.6, z=1.5, tz=1.55, lens=50, wide=1.0), **c}
def window(s, t):   # 화면 창: 기본 구도에서 (가로 이동, 세로 이동, 확대). 배경 사진도 같은 창으로 자름
    c = cam_of(s['cam']); x = s['pan'](t) if 'pan' in s else 0; y, z = 0, 1
    if 'close' in s:
        X, Y, Z, z = s['close'](t) if callable(s['close']) else s['close']; a = math.atan2(c['tz']-c['z'], -c['y']); dy, dz = Y-c['y'], Z-c['z']; dep = dy*math.cos(a)+dz*math.sin(a); f = c['lens']/36; x, y = x+(X-c['x'])/dep*f, (-dy*math.sin(a)+dz*math.cos(a))/dep*f
    if 'push' in s: z *= s['push'](t)
    y += s.get('dy', 0)
    L = max(0, 8/9*(1-1/z)-.004); return float(x), float(min(max(y, -L), L)), float(z)
def setcam(c, W, wide=False, win=(0, 0, 1)):
    if not S.camera: camera(W=W)
    o = S.camera; d = o.data; R = S.render; d.dof.use_dof = False; r = c['wide'] if wide else 1; o.location = (c['x'], c['y'], c['z']); d.sensor_fit = 'HORIZONTAL'; d.lens = c['lens']/r*win[2]; d.shift_x = win[0]*win[2]; d.shift_y = win[1]*win[2]
    o.rotation_euler = (math.atan2(c['tz']-c['z'], -c['y'])+math.pi/2, 0, 0); R.resolution_x = round(W*r); R.resolution_y = W*16//9
def shade(m): return mat('L'+m, C(m), .8)
def slab(x0, x1, y0, y1, z0, z1, col): return box(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (abs(x1-x0)/2, abs(y1-y0)/2, abs(z1-z0)/2), shade(col), .02)
from rig import box
def frames(D):   # 걷는 장면은 2프레임, 서 있는 장면은 3프레임마다 새 그림
    out = []
    for i in range(round(D.LEN*24)): n = D.step(i/24); out.append(i-i % n)
    return out
def scene_at(D, t): return [k for k, s in enumerate(D.SC) if t >= s['t']-1e-6][-1]
def hold(a, b, pa, pb, sa, sb, k=1, off=V(0, 0, 0)):   # a의 sa쪽 손과 b의 sb쪽 손을 가운데서 맞잡음
    bpy.context.view_layer.update(); A = [np.array(w.root.matrix_world.inverted()) for w in (a, b)]; wd = lambda w, q: np.array(w.root.matrix_world @ Vector(q))
    m = (wd(a, a.arm[sa][1])+wd(b, b.arm[sb][1]))/2+off
    for w, M_, p, sg in ((a, A[0], pa, sa), (b, A[1], pb, sb)): tgt = (M_ @ np.r_[m, 1])[:3]; r = w.arm[sg][1]; p[f'arm{sg}'] = r*(1-k)+tgt*k
if __name__ == '__main__':
    a = sys.argv; ep = int(a[1]); D = importlib.import_module(f'tour{ep:02d}'); R = S.render
    if a[2] == 'layout':
        out = a[3]; os.makedirs(out, exist_ok=True); lights(DAY, ((.9, .9, .95), .9))
        for s in {s['bg']: s for s in reversed(D.SC)}.values():
            old = set(bpy.data.objects); s['set'](); new = [o for o in bpy.data.objects if o not in old]; c = cam_of(s['cam']); setcam(c, 540, True); S.cycles.samples = 6; S.view_settings.exposure = -.2; R.filepath = f"{out}/lay_{s['bg']}.png"; bpy.ops.render.render(write_still=True)
            for o in new:
                if o is not S.camera: bpy.data.objects.remove(o)
        sys.exit()
    OUT = a[2]; W = int(a[3]) if len(a) > 3 else 720; SPP = int(a[4]) if len(a) > 4 else 8; os.makedirs(OUT, exist_ok=True); camera(W=W, spp=SPP, ex=.2); S.cycles.max_bounces = S.cycles.transmission_bounces = 14; R.film_transparent = True; R.image_settings.color_mode = 'RGBA'
    cat, pup = Walker('cat'), Walker('puppy', .92); D.props(); fl = quad([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], mat('catch', C('b0a89c'), .9)); fl.is_shadow_catcher = True
    todo = [int(x) for x in a[5].split(',')] if len(a) > 5 else sorted(set(frames(D))); cur = None
    for i in todo:
        f = f'{OUT}/{i:04d}.png'; t = i/24; k = scene_at(D, t); s = D.SC[k]
        if os.path.exists(f): continue
        if k != cur:
            for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
            lights(s['light'], s['world']); cur = k; c = cam_of(s['cam'])
        t0 = time.time(); D.act(cat, pup, t, k); setcam(c, W, win=window(s, t))
        c_ = S.camera; win = window(s, t); th = math.atan2(c['tz']-c['z'], -c['y']); fo = c['lens']/36; U, Vv = [], []   # 캐릭터와 그림자가 있는 부분만 그림
        for w in (cat, pup):
            x, y, z = w.root.location; k_ = w.root.scale[0]
            if abs(x) > 8: continue   # 화면 밖에 세워 둔 캐릭터
            if getattr(D, 'TOP', 0): U += [-9, 9]   # 우산·하트처럼 옆으로 퍼지는 소품
            for dx in (-.98, .98):
                for dy_, hz in ((0, 2.45*k_+getattr(D, 'TOP', 0)), (-.9, -.05), (0, -.05)): dy, dz = y+dy_-c['y'], z*0+hz+max(0, z-.13)*(hz > 1)-c['z']; dep = dy*math.cos(th)+dz*math.sin(th); U.append((x+dx*k_-c['x'])/dep*fo); Vv.append((-dy*math.sin(th)+dz*math.cos(th))/dep*fo)
        fx = lambda u: .5+(u-win[0])*win[2]; fy = lambda v: .5+(v-win[1])*win[2]*9/16; R.use_border = True; R.use_crop_to_border = False
        R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = max(0, fx(min(U))-.04), min(1, fx(max(U))+.04), max(0, fy(min(Vv))-.03), min(1, fy(max(Vv))+.02)
        R.filepath = f; bpy.ops.render.render(write_still=True); print(f'FRAME {i} {time.time()-t0:.1f}s', flush=True)
