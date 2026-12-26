# Shared helpers. Always run as a separate background copy:  nice -n 10 Blender -b --factory-startup --python studio/can.py
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); STUDIO = ROOT + '/studio'; MM = .01  # 1 unit = 10 cm
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def srgb(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c) + (a,)
def gpu(scene, samples=64, w=960, h=1080, transparent=False):
    scene.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in p.devices]; scene.cycles.device = 'GPU'
    except Exception as e: print('CPU render:', e)
    c = scene.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 6; c.use_auto_tile = True; c.tile_size = 512; c.transparent_max_bounces = 12
    r = scene.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.film_transparent = transparent; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    scene.view_settings.view_transform = 'Khronos PBR Neutral'; scene.view_settings.look = 'None'
def mat(name, color='#ffffff', rough=.5, metal=0, coat=0, coat_rough=.1, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = srgb(color) if isinstance(color, str) else color
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = coat_rough
    for k, v in kw.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m
def obj(name, verts, faces, material=None, smooth=True, sharp=40, uv=None, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if uv: l = me.uv_layers.new(name='UVMap'); [setattr(l.data[i], 'uv', uv[i]) for i in range(len(uv))]
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(sharp))
    if material: me.materials.append(material)
    o = bpy.data.objects.new(name, me); (col or bpy.context.scene.collection).objects.link(o); return o
def fillet(pts, n=8):  # pts: (r, y, radius) -> rounded polyline
    out = []
    for i, p in enumerate(pts):
        a = Vector(p[:2]); rad = p[2] if len(p) > 2 else 0
        if not rad or i in (0, len(pts) - 1): out.append(a); continue
        u = (Vector(pts[i - 1][:2]) - a); v = (Vector(pts[i + 1][:2]) - a); lu, lv = u.length, v.length; u.normalize(); v.normalize(); ang = u.angle(v); d = min(rad / math.tan(ang / 2), lu * .49, lv * .49); q0, q1 = a + u * d, a + v * d
        for k in range(n + 1): t = k / n; out.append((q0 * (1 - t) ** 2 + a * 2 * t * (1 - t) + q1 * t * t))
    return [(p.x, p.y) for p in out]
def lathe(name, prof, seg=128, material=None, uvv=None, sharp=40):  # prof: (r, y) in mm from bottom to top; front (u = .5) faces -Y
    V, F, U = [], [], []; n = len(prof)
    for r, y in prof:
        for s in range(seg): t = -1.5 * math.pi + 2 * math.pi * s / seg; V.append((r * MM * math.cos(t), r * MM * math.sin(t), y * MM))
    for i in range(n - 1):
        for s in range(seg):
            a, b, c, d = i * seg + s, i * seg + (s + 1) % seg, (i + 1) * seg + (s + 1) % seg, (i + 1) * seg + s; F.append((a, b, c, d))
            if uvv: U += [(s / seg, uvv[i]), ((s + 1) / seg, uvv[i]), ((s + 1) / seg, uvv[i + 1]), (s / seg, uvv[i + 1])]
    return obj(name, V, F, material, uv=U or None, sharp=sharp)
def curve2d(name, loops, z=0, thick=.2, bevel=0, material=None, res=2, fill='BOTH'):  # loops of (x, y) in units; inner loops become holes
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = fill; c.extrude = thick / 2; c.bevel_depth = bevel; c.bevel_resolution = res
    for L in loops:
        s = c.splines.new('POLY'); s.points.add(len(L) - 1); s.use_cyclic_u = True
        for i, p in enumerate(L): s.points[i].co = (p[0], p[1], 0, 1)
    o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o); o.location.z = z
    if material: c.materials.append(material)
    return o
def to_mesh(o, sharp=35):
    bpy.context.view_layer.update(); d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); n = bpy.data.objects.new(o.name, me); n.matrix_world = o.matrix_world.copy(); bpy.context.scene.collection.objects.link(n); bpy.data.objects.remove(o); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(sharp)); return n
def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = name; return o
def camera(loc, target, lens=85, name='Cam'):
    c = bpy.data.cameras.new(name); c.lens = lens; o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o
def area(loc, target, size, power, color=(1, 1, 1), size_y=None, spread=None):
    l = bpy.data.lights.new('Area', 'AREA'); l.energy = power; l.color = color; l.size = size
    if size_y: l.shape = 'RECTANGLE'; l.size_y = size_y
    if spread: l.spread = spread
    o = bpy.data.objects.new('Area', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(color=(1, 1, 1), strength=.4):
    w = bpy.data.worlds.new('World'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*color[:3], 1); b.inputs[1].default_value = strength; return w
def shot(path, frame=None):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True); print('RENDERED', path)
