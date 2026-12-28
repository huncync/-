"""이미 그린 프레임에서 캐릭터·소품만 오려내기 위한 준비. MATTE=1 로 sitcom.py/couple.py 를 실행하면
<폴더>에 plate_<컷>.png(캐릭터 없는 세트)와 프레임별 투명도(A 채널)만 빠르게 그린다."""
import bpy
def plate(SET, R, path):   # 캐릭터와 소품을 숨긴 세트
    hid = [o for o in bpy.data.objects if o.name not in SET and o.type in ('MESH', 'CURVES', 'CURVE') and not o.hide_render]
    for o in hid: o.hide_render = True
    R.use_border = False; R.filepath = path; bpy.ops.render.render(write_still=True)
    for o in hid: o.hide_render = False
def arm(SET, S):   # 투명도만 필요하므로 조명·반사 없이
    R = S.render; m = bpy.data.materials.new('w1'); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0], o.inputs[0]); S.view_layers[0].material_override = m
    for o in bpy.data.objects:
        if o.name in SET: o.is_holdout = True
        if o.type == 'LIGHT': o.hide_render = True
    R.film_transparent = True; R.image_settings.color_mode = 'RGBA'; c = S.cycles; c.samples = 12; c.use_adaptive_sampling = False; c.use_denoising = False
    c.max_bounces = c.diffuse_bounces = c.glossy_bounces = c.transmission_bounces = 0; c.transparent_max_bounces = 4; R.image_settings.compression = 30
