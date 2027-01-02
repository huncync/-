"""사람 모델 생성 스크립트 (Blender 4.2 + MPFB 확장 + MakeHuman CC0 기본 자산 필요).

실행:  blender -b --python tools/make_people.py -- models [만들 번호들...]
결과:  models/manN.glb (뼈대가 들어간 몸 한 덩어리) + models/manN.png (피부·옷·머리 텍스처 한 장)

게임에 넣을 때는 .glb를 base64 글자로 바꿔 같은 이름의 .json({"glb": "..."})으로 저장한다.
"""
import bpy, os, sys, numpy as np
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
from bl_ext.user_default.mpfb.services.locationservice import LocationService

U = LocationService.get_user_data()
args = sys.argv[sys.argv.index('--') + 1:]
OUT, ONLY = os.path.abspath(args[0]), [int(a) for a in args[1:]]
TRIS = 6500          # 한 사람당 목표 삼각형 수
ATLAS = 1024
TILES = {'skin': (0, 0, 512), 'suit': (512, 0, 512), 'shoes': (0, 512, 256), 'hair': (256, 512, 256),
         'eyes': (512, 512, 128), 'brows': (640, 512, 128), 'lashes': (768, 512, 128)}

#            성별 나이  근육 체중 키    (아시아, 백인, 아프리카)  피부                     옷                   신발       머리       머리색 배수        눈
PEOPLE = [
    dict(g=1.0, a=.45, m=.55, w=.50, h=.55, race=(1, 0, 0), skin='young_asian_male',      suit='male_casualsuit01', shoes='shoes01', hair='short02', tint=(.35, .3, .28), eye='brown'),
    dict(g=1.0, a=.55, m=.60, w=.65, h=.60, race=(0, 1, 0), skin='middleage_caucasian_male', suit='male_casualsuit02', shoes='shoes02', hair='short01', tint=(.9, .75, .6), eye='blue'),
    dict(g=1.0, a=.45, m=.70, w=.45, h=.65, race=(0, 0, 1), skin='young_african_male',    suit='male_casualsuit03', shoes='shoes03', hair='afro01',  tint=(.5, .45, .42), eye='brown'),
    dict(g=1.0, a=.75, m=.40, w=.60, h=.45, race=(0, 1, 0), skin='old_caucasian_male',    suit='male_casualsuit04', shoes='shoes04', hair=None,      tint=(1, 1, 1),     eye='grey'),
    dict(g=1.0, a=.50, m=.50, w=.80, h=.50, race=(.6, .4, 0), skin='middleage_asian_male', suit='male_worksuit01',  shoes='shoes05', hair='short03', tint=(.3, .28, .28), eye='brown'),
    dict(g=1.0, a=.40, m=.65, w=.40, h=.70, race=(0, 1, 0), skin='young_caucasian_male',  suit='male_casualsuit05', shoes='shoes06', hair='short04', tint=(.55, .4, .28), eye='green'),
    dict(g=1.0, a=.60, m=.55, w=.55, h=.50, race=(0, .3, .7), skin='middleage_african_male', suit='male_casualsuit06', shoes='shoes01', hair='short02', tint=(.3, .28, .28), eye='brown'),
    dict(g=1.0, a=.42, m=.45, w=.35, h=.40, race=(.5, .5, 0), skin='young_caucasian_male2', suit='male_casualsuit01', shoes='shoes04', hair='short03', tint=(.7, .55, .35), eye='brownlight'),
]


def diffuse_of(mhmat):
    for line in open(mhmat, encoding='utf-8', errors='ignore'):
        p = line.split()
        if len(p) >= 2 and p[0] == 'diffuseTexture':
            return os.path.join(os.path.dirname(mhmat), p[1])
    raise RuntimeError('no diffuse in ' + mhmat)


def pixels(path, size, tint=None, opaque=False):
    img = bpy.data.images.load(path)
    img.scale(size, size)
    a = np.array(img.pixels[:], dtype=np.float32).reshape(size, size, 4)
    bpy.data.images.remove(img)
    if tint: a[:, :, :3] *= tint
    if opaque: a[:, :, 3] = 1
    return a


def activate(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def prepare(obj, tile, tintable):
    """숨겨진 면 지우기 → UV를 텍스처 한 장의 자기 칸으로 옮기기 → 옷 표시용 꼭짓점 색 넣기"""
    activate(obj)
    for mod in list(obj.modifiers):
        if mod.type == 'MASK': bpy.ops.object.modifier_apply(modifier=mod.name)
        elif mod.type != 'ARMATURE': obj.modifiers.remove(mod)
    me = obj.data
    x, y, s = TILES[tile]
    uv = me.uv_layers.active; uv.name = 'UVMap'
    arr = np.empty(len(uv.data) * 2, np.float32); uv.data.foreach_get('uv', arr)
    arr = np.clip(arr.reshape(-1, 2), .004, .996)
    arr[:, 0] = (x + arr[:, 0] * s) / ATLAS; arr[:, 1] = (y + arr[:, 1] * s) / ATLAS
    uv.data.foreach_set('uv', arr.ravel())
    for extra in [l for l in me.uv_layers if l.name != 'UVMap']: me.uv_layers.remove(extra)
    for ca in list(me.color_attributes): me.color_attributes.remove(ca)
    col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    v = 1.0 if tintable else 0.0
    col.data.foreach_set('color', np.tile(np.array([v, v, v, 1], np.float32), len(me.vertices)))
    me.materials.clear()


def build(i, p):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    macro = TargetService.get_default_macro_info_dict()
    macro.update(gender=p['g'], age=p['a'], muscle=p['m'], weight=p['w'], height=p['h'])
    t = sum(p['race']); macro['race'] = dict(asian=p['race'][0] / t, caucasian=p['race'][1] / t, african=p['race'][2] / t)
    body = HumanService.create_human(scale=0.1, macro_detail_dict=macro)
    HumanService.add_builtin_rig(body, 'game_engine')

    atlas = np.zeros((ATLAS, ATLAS, 4), np.float32)
    def tile(name, path, **kw):
        x, y, s = TILES[name]; atlas[y:y + s, x:x + s] = pixels(path, s, **kw)
    def asset(kind, folder, name, atype, tname, tex=None, tintable=False, **kw):
        d = os.path.join(U, folder, name)
        obj = HumanService.add_mhclo_asset(os.path.join(d, name + '.mhclo'), body, asset_type=atype, subdiv_levels=0, material_type='MAKESKIN')
        tile(tname, tex or diffuse_of(os.path.join(d, name + '.mhmat')), **kw)
        return (obj, tname, tintable)

    parts = [(body, 'skin', False)]
    tile('skin', diffuse_of(os.path.join(U, 'skins', p['skin'], p['skin'] + '.mhmat')), opaque=True)
    parts.append(asset('suit', 'clothes', p['suit'], 'Clothes', 'suit', tintable=True))
    parts.append(asset('shoes', 'clothes', p['shoes'], 'Clothes', 'shoes'))
    parts.append(asset('eyes', 'eyes', 'low-poly', 'Eyes', 'eyes', tex=os.path.join(U, 'eyes', 'materials', p['eye'] + '_eye.png'), opaque=True))
    parts.append(asset('brows', 'eyebrows', 'eyebrow001', 'Eyebrows', 'brows', tint=p['tint']))
    parts.append(asset('lashes', 'eyelashes', 'eyelashes01', 'Eyelashes', 'lashes'))
    if p['hair']: parts.append(asset('hair', 'hair', p['hair'], 'Hair', 'hair', tint=p['tint']))

    TargetService.bake_targets(body)
    for obj, tname, tintable in parts: prepare(obj, tname, tintable)
    bpy.ops.object.select_all(action='DESELECT')
    for obj, _, _ in parts: obj.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.join()

    me = body.data; me.calc_loop_triangles(); tris = len(me.loop_triangles)
    if tris > TRIS:
        mod = body.modifiers.new('dec', 'DECIMATE'); mod.ratio = TRIS / tris
        activate(body); bpy.ops.object.modifier_apply(modifier='dec')
    me.calc_loop_triangles()
    print(f'MAN {i}: {tris} -> {len(me.loop_triangles)} tris, {len(me.vertices)} verts')

    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, f'man{i}.glb'), export_format='GLB', use_selection=True, export_materials='NONE',
                              export_animations=False, export_skins=True, export_morph=False, export_yup=True, export_apply=False,
                              export_vertex_color='ACTIVE', export_all_vertex_colors=True, export_active_vertex_color_when_no_material=True)
    img = bpy.data.images.new('atlas', ATLAS, ATLAS, alpha=True)
    img.pixels.foreach_set(atlas.ravel()); img.filepath_raw = os.path.join(OUT, f'man{i}.png'); img.file_format = 'PNG'; img.save()
    bpy.data.images.remove(img)


os.makedirs(OUT, exist_ok=True)
for i, p in enumerate(PEOPLE):
    if not ONLY or i in ONLY: build(i, p)
