# Bakes the light of the town. Steps come from studio/town/bake.txt, one word each: uv, day, night (big walls: pictures) and vday, vnight (small things: light per corner)
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
import numpy as np; exec(open(STUDIO + '/town_view.py').read().split("if __name__ == '__main__':")[0]); OUT = STUDIO + '/town/'; BIG = ['big', 'sign_day', 'sign_night']; SMALL = ['small', 'small_day', 'small_night', 'cloth']; SIZE = 4096 if os.path.exists(OUT + 'hi') else 2048
def pick(objs):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = objs[0]
def uv():
    from bpy_extras.bmesh_utils import bmesh_linked_uv_islands
    obs = [bpy.data.objects[n] for n in BIG]
    for i, o in enumerate(obs):
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        o.data.uv_layers.new(name='Light')
    pick(obs); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50), island_margin=0, area_weight=0, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); cnt = 0
    for o in obs:  # the closer something comes to the camera, the more of the picture it gets
        bm = bmesh.new(); bm.from_mesh(o.data); L = bm.loops.layers.uv.active
        for isl in bmesh_linked_uv_islands(bm, L):
            A = sum(f.calc_area() for f in isl) or 1e-9; U = sum(abs(sum(a[L].uv.x * b[L].uv.y - b[L].uv.x * a[L].uv.y for a, b in zip(f.loops, list(f.loops)[1:] + [f.loops[0]]))) / 2 for f in isl) or 1e-12; c = sum((f.calc_center_median() * f.calc_area() for f in isl), Vector()) / A; w = 24 / max(24, c.y + 24) * (1 if c.z > 2.6 else .45) * (.12 if A > 900 else 1) * (1.5 if o.name != 'big' else 1) * (.5 if c.y < -3 else 1); k = math.sqrt(A / U) * w * .001; cnt += 1
            for f in isl:
                for l in f.loops: l[L].uv *= k
        bm.to_mesh(o.data); bm.free()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, rotate_method='AXIS_ALIGNED', scale=True, margin_method='FRACTION', margin=1.6 / SIZE, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); used = 0
    for o in obs: u = np.zeros(len(o.data.loops) * 2, np.float32); o.data.uv_layers['Light'].data.foreach_get('uv', u); u = u.reshape(-1, 2); used += sum(abs(np.dot(q[:, 0], np.roll(q[:, 1], -1)) - np.dot(q[:, 1], np.roll(q[:, 0], -1))) / 2 for q in (u[p.loop_start:p.loop_start + p.loop_total] for p in o.data.polygons))
    print('ISLANDS', cnt, 'atlas used', round(float(used) * 100), '%'); bpy.ops.wm.save_as_mainfile(filepath=STUDIO + '/town.blend', compress=True)
def cycles(n): gpu(sc, n, 64, 64); sc.cycles.use_adaptive_sampling = False; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 4
def big(night, tag, passes, samples):
    img = bpy.data.images.new('bake_' + tag, SIZE, SIZE, alpha=False, float_buffer=True); m = bpy.data.materials['town']; nt = m.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = img; nt.nodes.active = n; obs = [bpy.data.objects[q] for q in ('big', 'sign_night' if night else 'sign_day')]; cycles(samples); pick(obs)
    [setattr(o.data.uv_layers['Light'], 'active_render', True) for o in obs]; bpy.ops.object.bake(type='DIFFUSE', pass_filter=passes, margin=3, margin_type='EXTEND', use_clear=True, target='IMAGE_TEXTURES'); a = np.zeros(SIZE * SIZE * 4, np.float32); img.pixels.foreach_get(a); np.save(OUT + tag + '.npy', a.reshape(SIZE, SIZE, 4)[::-1, :, :3].astype(np.float16)); nt.nodes.remove(n); bpy.data.images.remove(img)
def small(night, tag, passes, samples):  # light is measured on a copy whose faces are pulled in a little, so corners that touch a wall do not go black
    for name in SMALL:
        if name == ('small_day' if night else 'small_night'): continue
        o = bpy.data.objects[name]; me = o.data; nl, npoly = len(me.loops), len(me.polygons); co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vi = np.zeros(nl, np.int32); me.loops.foreach_get('vertex_index', vi); st, tt = np.zeros(npoly, np.int32), np.zeros(npoly, np.int32); me.polygons.foreach_get('loop_start', st); me.polygons.foreach_get('loop_total', tt); no = np.zeros(npoly * 3, np.float32); me.polygons.foreach_get('normal', no); no = no.reshape(-1, 3); fi = np.repeat(np.arange(npoly), tt); P = co[vi]; C = np.stack([np.bincount(fi, P[:, k], npoly) for k in range(3)], 1) / tt[:, None]; V = P + (C[fi] - P) * .3 + no[fi] * .006
        cp = bpy.data.meshes.new('probe'); cp.from_pydata(V.tolist(), [], [list(range(s, s + t)) for s, t in zip(st, tt)]); cp.update(); ca = cp.color_attributes.new('L', 'FLOAT_COLOR', 'CORNER'); cp.color_attributes.active_color = ca; cp.materials.append(bpy.data.materials.get('probe') or mat('probe', '#ffffff', .9)); q = bpy.data.objects.new('probe', cp); sc.collection.objects.link(q)
        for k in ('visible_diffuse', 'visible_glossy', 'visible_shadow', 'visible_transmission', 'visible_camera'): setattr(q, k, False)
        cycles(samples); pick([q]); bpy.ops.object.bake(type='DIFFUSE', pass_filter=passes, target='VERTEX_COLORS', use_clear=True); a = np.zeros(nl * 4, np.float32); cp.color_attributes['L'].data.foreach_get('color', a); np.save(OUT + f'{tag}_{name}.npy', a.reshape(-1, 4)[:, :3].astype(np.float16)); bpy.data.objects.remove(q); bpy.data.meshes.remove(cp)
def sun_only(): sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0
for step in open(OUT + 'bake.txt').read().split():
    t = time.time()
    if step == 'uv': uv()
    if step == 'day': daylight(False); big(False, 'day_all', {'DIRECT', 'INDIRECT'}, 200); sun_only(); big(False, 'day_sun', {'DIRECT'}, 32)
    if step == 'night': daylight(True); big(True, 'night_all', {'DIRECT', 'INDIRECT'}, 360)
    if step == 'vday': daylight(False); small(False, 'day_all', {'DIRECT', 'INDIRECT'}, 220); sun_only(); small(False, 'day_sun', {'DIRECT'}, 32)
    if step == 'vnight': daylight(True); small(True, 'night_all', {'DIRECT', 'INDIRECT'}, 300)
    print('STEP', step, round(time.time() - t), 's')
