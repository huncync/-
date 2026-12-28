"""프로필 사진(정사각형). 사용법: python avatar.py <저장.png> [가로=1080] [샘플=48] [배경색=ffc94d]"""
import sys
import candidates as K
from pets import *
a = sys.argv; W = int(a[2]) if len(a) > 2 else 1080; SPP = int(a[3]) if len(a) > 3 else 48; BG = a[4] if len(a) > 4 else 'ffc94d'
lights(DAY+[((1.7, -5.5, 1.7), 90, (1, .98, .95), 2)], ((.86, .85, .84), .5))
CX, PX = V(-.62, .1, .0), V(.66, -.1, .0); cat, pup = Pet('cat', CX), Pet('puppy', PX, .94)
c = dict(br=0, angry=0, smL=.0, smR=.0, open=0, lid=.8, blush=1.1, yaw=10, nod=0, roll=0, lean=0)
p = dict(br=0, pout=0, smL=0, smR=0, ear=.02, wag=0, jump=0, yaw=-4, nod=0, roll=-9, lean=-5, lid=1.72, shut='⌒', open=.55, chew=0); p['cheek1'] = p['cheek-1'] = .15
cat.pose(c); pup.pose(p, squish_ball(cat.world(V(0, 0, 1.36), c), (.72, .59, .54), rot(0, 0, 0) @ cat.headxf(c)))
camera(W=W, spp=SPP, ex=.0); S.cycles.max_bounces = S.cycles.transmission_bounces = 18; R = S.render; R.resolution_y = W; co = S.camera
co.location = (.02, -8.3, 1.75); co.rotation_euler = (Vector((.02, 0, 1.36))-co.location).to_track_quat('-Z', 'Y').to_euler(); co.data.lens = 97; co.data.dof.aperture_fstop = 1.6; co.data.dof.focus_distance = 7.75
R.film_transparent = True; R.image_settings.color_mode = 'RGBA'; R.filepath = a[1]; bpy.ops.render.render(write_still=True)   # 투명 배경으로 그리고 색은 뒤에서 깖
from PIL import Image, ImageFilter, ImageEnhance
f = Image.open(a[1]).convert('RGBA'); A = f.split()[3].point(lambda v: int(np.clip((v-36)/200, 0, 1)*255)); cv = [int(np.interp(i, (0, 60, 140, 205, 255), (0, 58, 152, 236, 255))) for i in range(256)]; rgb = ImageEnhance.Color(ImageEnhance.Brightness(f.convert('RGB')).enhance(1.0)).enhance(1.2).point(cv*3); hx = tuple(int(BG[i:i+2], 16) for i in (0, 2, 4))
yy, xx = np.mgrid[0:W, 0:W]/W; k = np.clip(1.06-.35*np.hypot(xx-.5, yy-.42)**1.6, 0, 1.06)[..., None]; bg = Image.fromarray((np.array(hx)*k).clip(0, 255).astype('uint8'))
sh = A.filter(ImageFilter.GaussianBlur(W*.03)).point(lambda v: int(v*.22)); bg.paste((120, 60, 30), (0, int(W*.012)), sh); bg.paste(rgb, (0, 0), A); bg.save(a[1])
