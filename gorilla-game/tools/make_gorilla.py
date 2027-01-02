"""고릴라 모델 생성 스크립트 (Blender 4.2).

실행:  blender -b --python tools/make_gorilla.py -- models
결과:  models/gorilla.glb  (이음매 없는 몸 한 덩어리 + 뼈대. 꼭짓점 색 R=털 있는 곳, G=은색 등, B=눈)
좌표는 게임과 같게(y 위, z 앞) 만들고 마지막에 Blender 좌표로 돌린다.

게임에 넣을 때는 .glb를 base64 글자로 바꿔 같은 이름의 .json({"glb": "..."})으로 저장한다.
"""
import bpy, os, sys, math, numpy as np
from mathutils import Matrix, Vector

OUT = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
TRIS = 9000
T = lambda x, y, z: Matrix.Translation((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, 'X')
I = Matrix.Identity(4)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)

parts = []
def ell(M, c, s):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
    o = bpy.context.object; o.matrix_world = M @ T(*c) @ Matrix.Diagonal((*s, 1)); parts.append(o)

# ---- 몸통
ell(I, (0, 1.32, .3), (.7, .64, .74)); ell(I, (0, 1.03, -.27), (.66, .63, .73)); ell(I, (0, .95, -.72), (.5, .46, .46))
ell(I, (0, 1.42, -.28), (.52, .36, .6)); ell(I, (0, 1.66, .42), (.56, .36, .44)); ell(I, (0, 1.62, .68), (.34, .3, .3))
for sd in (-1, 1):
    ell(I, (sd * .62, 1.55, .42), (.3, .3, .32)); ell(I, (sd * .28, 1.22, .8), (.3, .26, .2))
# ---- 머리
H = T(0, 1.7, .86)
ell(H, (0, 0, 0), (.31, .34, .34)); ell(H, (0, .28, -.1), (.17, .2, .26)); ell(H, (0, .09, .27), (.27, .075, .12))
ell(H, (0, -.12, .3), (.19, .17, .17)); ell(H, (0, -.24, .2), (.2, .13, .2)); ell(H, (0, -.03, .4), (.085, .07, .06))
for sd in (-1, 1):
    ell(H, (sd * .05, -.07, .44), (.045, .035, .04)); ell(H, (sd * .31, .02, 0), (.05, .09, .05)); ell(H, (sd * .17, -.08, .18), (.12, .14, .14))
# ---- 팔다리 (기본 자세: 주먹으로 땅을 짚고 선 모습)
ARM_A, LEG_A, KNEE_A = -.5, -.55, .9
joints = {}
for sd, n in ((-1, 'l'), (1, 'r')):
    MA = T(sd * .66, 1.52, .42) @ RX(ARM_A)
    ell(MA, (0, -.4, 0), (.22, .48, .24)); ell(MA, (0, -.8, 0), (.19, .19, .2)); ell(MA, (0, -1.16, 0), (.2, .44, .21))
    ell(MA, (0, -1.58, .04), (.19, .14, .2)); ell(MA, (0, -1.66, .1), (.17, .08, .14))
    ML = T(sd * .4, .92, -.72) @ RX(LEG_A); MK = ML @ T(0, -.5, 0) @ RX(KNEE_A)
    ell(ML, (0, -.26, 0), (.23, .36, .26)); ell(MK, (0, 0, 0), (.17, .17, .18)); ell(MK, (0, -.22, 0), (.16, .3, .17)); ell(MK, (0, -.44, .1), (.15, .07, .26))
    P = lambda M, v: (M @ Vector(v))
    joints[n] = dict(sh=P(MA, (0, 0, 0)), el=P(MA, (0, -.8, 0)), fist=P(MA, (0, -1.6, .05)), hip=P(ML, (0, 0, 0)), knee=P(MK, (0, 0, 0)), foot=P(MK, (0, -.44, .08)))

# ---- 하나로 합치고, 겹친 곳을 녹여 매끈한 한 덩어리로
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.join(); body = bpy.context.object
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
m = body.modifiers.new('rm', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .028; bpy.ops.object.modifier_apply(modifier='rm')
m = body.modifiers.new('sm', 'SMOOTH'); m.factor = .8; m.iterations = 14; bpy.ops.object.modifier_apply(modifier='sm')
me = body.data; me.calc_loop_triangles()
m = body.modifiers.new('dec', 'DECIMATE'); m.ratio = TRIS / len(me.loop_triangles); bpy.ops.object.modifier_apply(modifier='dec')
bpy.ops.object.shade_smooth()

def paint(obj, fn):
    me = obj.data; n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); col.data.foreach_set('color', fn(co).astype(np.float32).ravel())
def edist(co, c, r): return np.sqrt((((co - np.array(c, np.float32)) / np.array(r, np.float32)) ** 2).sum(1))
def sstep(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def body_colors(co):
    fur = np.ones(len(co), np.float32)
    bare = [((0, 1.63, 1.13), (.2, .25, .17)), ((0, 1.22, .92), (.42, .3, .2))]                       # 얼굴, 가슴
    for n in 'lr':
        j = joints[n]
        bare += [(tuple(j['fist']), (.23, .2, .25)), (tuple(j['foot']), (.19, .11, .3)), ((math.copysign(.33, j['sh'].x), 1.72, .86), (.08, .11, .08))]
    for c, r in bare: fur = np.minimum(fur, sstep(.9, 1.2, edist(co, c, r)))
    silver = (1 - sstep(.8, 1.1, edist(co, (0, 1.4, -.35), (.74, .6, .98)))) * sstep(1.0, 1.25, co[:, 1])
    return np.stack([fur, silver, np.zeros(len(co)), np.ones(len(co))], 1)
paint(body, body_colors)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(island_margin=.01); bpy.ops.object.mode_set(mode='OBJECT')

# ---- 눈 (나중에 붙여서 녹지 않게)
eyes = []
for sd in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=.034, location=(sd * .105, 1.72, 1.175)); e = bpy.context.object
    bpy.ops.object.shade_smooth(); paint(e, lambda co: np.tile(np.array([0, 0, 1, 1], np.float32), (len(co), 1))); eyes.append(e)
bpy.ops.object.select_all(action='DESELECT')
for e in eyes: e.select_set(True)
body.select_set(True); bpy.context.view_layer.objects.active = body; bpy.ops.object.join()
body.name = 'gorilla'
body.matrix_world = RX(math.pi / 2); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# ---- 뼈대
cv = lambda v: Vector((v[0], -v[2], v[1]))
arm = bpy.data.armatures.new('rig'); rig = bpy.data.objects.new('rig', arm); bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
def bone(name, a, b, parent=None):
    eb = arm.edit_bones.new(name); eb.head = cv(a); eb.tail = cv(b)
    if parent: eb.parent = arm.edit_bones[parent]
bone('root', (0, .5, -.7), (0, .9, -.7))
bone('body', (0, .9, -.7), (0, 1.15, -.1), 'root'); bone('chest', (0, 1.15, -.1), (0, 1.55, .55), 'body'); bone('head', (0, 1.6, .7), (0, 1.85, 1.05), 'chest')
for n in 'lr':
    j = joints[n]
    bone('arm_' + n, j['sh'], j['el'], 'chest'); bone('fore_' + n, j['el'], j['fist'], 'arm_' + n)
    bone('thigh_' + n, j['hip'], j['knee'], 'root'); bone('shin_' + n, j['knee'], j['foot'], 'thigh_' + n)
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
weighted = sum(1 for v in body.data.vertices if len(v.groups))
print(f'GORILLA: {len(body.data.vertices)} verts, weighted {weighted}, groups {[g.name for g in body.vertex_groups]}')

os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'gorilla.glb'), export_format='GLB', use_selection=True, export_materials='NONE',
                          export_animations=False, export_skins=True, export_yup=True, export_apply=False,
                          export_vertex_color='ACTIVE', export_all_vertex_colors=True, export_active_vertex_color_when_no_material=True)
