# The MJ can: 250 ml, 56 mm round, 131 mm tall. Writes studio/can.blend and public/models/can.glb
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
import numpy as np
dome = [(20.3 * math.sin(a) / math.sin(.62), 2.4 + (math.cos(a) - math.cos(.62)) * 20.3 / math.sin(.62)) for a in np.linspace(0, .62, 12)]
outer = fillet([(20.3, 2.4), (21.3, 0, .9), (22.9, 0, .9), (24.3, 3.2, 2), (28, 11.2, 9), (28, 110, 11), (25.3, 123.4, 7), (24.95, 128.2, .9), (26.3, 128.5, .3), (26.3, 131.2, .7), (24.95, 131.2, .55), (24.3, 126.3, .7), (23.7, 124.8, .5), (22.7, 124.8, .5), (22.2, 126.9, .7), (21.2, 126.9)], 9)
outer = [outer[0]] + [((a[0] * (1 - k / m) + b[0] * k / m), (a[1] * (1 - k / m) + b[1] * k / m)) for a, b in zip(outer, outer[1:]) for m in [max(1, round(math.dist(a, b) / 1.2)) if b[1] < 12 else 1] for k in range(1, m + 1)]
PANEL = 126.9
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def height(x, t):  # stamped lid in mm; t runs towards the mouth
    r = np.hypot(x, t); w = 9.4 + 4.4 * smooth(-8, 10, t); q = np.maximum(np.abs(t - 1.0) - 6.6, 0); d = np.hypot(np.where(np.abs(t - 1) > 6.6, x, x), 0); sd = np.hypot(q, np.abs(x)) - w
    h = -.55 * (1 - smooth(-.6, .6, sd)); e = np.hypot(x / 10.4, (t - 10.6) / 8.3); ds = (e - 1) * 8.6; h += -.24 * np.exp(-(ds / .26) ** 2) - .1 * np.exp(-((ds + 1.0) / .3) ** 2)
    k = np.abs(x) / 3.6 + np.abs(t - 14.0) / 2.6; h += .38 * (1 - smooth(.72, 1.0, k)); fw = np.hypot(x / 6.4, (t + 11.8) / 5.2); h += -1.15 * (1 - smooth(.35, 1.0, fw)); h += .3 * np.exp(-((r - 18.9) / .8) ** 2) * smooth(-.2, 1.2, sd); return h
def build(high=True):
    label, metal, lid, tabm = mat('label', '#FFB612', .4, 0, .3), mat('metal', '#C9CCD2', .24, 1), mat('lid', '#D3D6DB', .27, 1), mat('tab', '#E5331F', .3, .9)
    i0 = next(i for i, p in enumerate(outer) if p[0] > 23 and p[1] > 4.2); i1 = next(i for i, p in enumerate(outer) if p[1] > 125.2 and i > i0)
    body = outer[i0:i1 + 1]; L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(body, body[1:])]; print('label height mm', L[-1])
    fine = [body[0]]; [fine.append(((a[0] * (1 - k / m) + b[0] * k / m), (a[1] * (1 - k / m) + b[1] * k / m))) for a, b in zip(body, body[1:]) for m in [max(1, int(math.dist(a, b) / 14))] for k in range(1, m + 1)]; L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(fine, fine[1:])]
    o = [lathe('label', fine, 128, label, [v / L[-1] for v in L]), lathe('bottom', [(.01, dome[0][1])] + dome[1:] + outer[1:i0 + 1], 96, metal), lathe('neck', outer[i1:], 128, metal, sharp=60)]
    R = 21.2; rings, seg = (150, 256) if high else (2, 96); V = [(0, 0, (PANEL + (float(height(0, 0)) if high else 0)) * MM)]; F = []
    for i in range(1, rings + 1):
        for s in range(seg): a = 2 * math.pi * s / seg; x, y = R * i / rings * math.cos(a), R * i / rings * math.sin(a); V.append((x * MM, y * MM, (PANEL + (float(height(x, -y)) if high else 0)) * MM))
    F = [(0, 1 + s, 1 + (s + 1) % seg) for s in range(seg)] + [(1 + (i - 1) * seg + s, 1 + i * seg + s, 1 + i * seg + (s + 1) % seg, 1 + (i - 1) * seg + (s + 1) % seg) for i in range(1, rings) for s in range(seg)]
    p = obj('lid', V, F, lid, sharp=80); l = p.data.uv_layers.new(name='UVMap'); [setattr(l.data[k], 'uv', (p.data.vertices[lp.vertex_index].co.x / (2 * R * MM) + .5, p.data.vertices[lp.vertex_index].co.y / (2 * R * MM) + .5)) for k, lp in enumerate(p.data.loops)]; o.append(p)
    n = 72; el = [((8.0 * MM) * math.copysign(abs(math.cos(a)) ** .8, math.cos(a)), (2.6 + 12.4 * math.copysign(abs(math.sin(a)) ** .84, math.sin(a))) * MM) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    dia = [(0, 13.0), (4.9, 9.2), (0, 5.4), (-4.9, 9.2)]; hole = []; [hole.extend([(Vector(dia[i]).lerp(Vector(dia[i - 1]), .2 * (1 - k / 5)).lerp(Vector(dia[i]).lerp(Vector(dia[(i + 1) % 4]), .2 * k / 5), k / 5)) for k in range(6)]) for i in range(4)]; hole = [(p.x * MM, p.y * MM) for p in hole]
    a0, a1 = math.radians(-50), math.radians(230); arc = [(4.75 * math.cos(a), 4.75 * math.sin(a)) for a in np.linspace(a0, a1, 40)] + [(3.95 * math.cos(a), 3.95 * math.sin(a)) for a in np.linspace(a1, a0, 40)]; arc = [(x * MM, y * MM) for x, y in arc]
    z = (PANEL + .75) * MM; sheet = to_mesh(curve2d('tab', [el, hole, arc], z, .34 * MM, .05 * MM, tabm)); parts = [sheet]
    for k, (loop, r) in enumerate([(el, .62), (hole, .5)]):
        c = curve2d('rim%d' % k, [loop], z, 0, 0, tabm); c.data.dimensions = '3D'; c.data.fill_mode = 'FULL'; c.data.extrude = 0; c.data.bevel_depth = r * MM; c.data.bevel_resolution = 3; parts.append(to_mesh(c, 60))
    tab = join(parts, 'tab'); piv = Vector((0, -.4 * MM, z)); tab.data.transform(Matrix.Translation((0, .4 * MM, 0))); tab.matrix_world = Matrix.Translation(piv)
    riv = lathe('rivet', fillet([(2.9, PANEL - .3), (2.9, PANEL + 1.1, .3), (2.1, PANEL + 1.75, .5), (.01, PANEL + 1.75)], 5), 32, lid); o += [tab, riv]
    for q in o: q.data.transform(Matrix.Translation((0, 0, -65.6 * MM))) if q.name != 'tab' else setattr(q.location, 'z', q.location.z - 65.6 * MM)
    return o
def lid_normal(path, n=1024):
    s = np.linspace(-21.2, 21.2, n); x, y = np.meshgrid(s, s); h = height(x, -y); g = 42.4 / (n - 1); dy, dx = np.gradient(h, g); N = np.stack([-dx, -dy, np.ones_like(h)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); im = bpy.data.images.new('lidN', n, n, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([N * .5 + .5, np.ones((n, n, 1))], -1).astype(np.float32).ravel()); im.filepath_raw = path; im.file_format = 'PNG'; im.save()
def dress(o, fid='mango-chilli', tab='#E5331F'):  # real print for Cycles
    m = o[0].data.materials[0]; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{STUDIO}/labels/{fid}.png', check_existing=True); nt.links.new(t.outputs[0], b.inputs['Base Color'])
    f = nt.nodes.new('ShaderNodeTexImage'); f.image = bpy.data.images.load(f'{ROOT}/public/labels/finish.png', check_existing=True); f.image.colorspace_settings.name = 'Non-Color'; s = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(f.outputs[0], s.inputs[0]); nt.links.new(s.outputs[1], b.inputs['Roughness']); nt.links.new(s.outputs[2], b.inputs['Metallic'])
    tm = next(q for q in o if q.name.startswith('tab')).data.materials[0]; tm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = srgb(tab)
if __name__ == '__main__':
    sc = reset(); o = build(False); bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=ROOT + '/public/models/can.glb', export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_materials='EXPORT', export_texcoords=True, export_normals=True, export_tangents=False)
    print('TRIS', sum(sum(len(p.vertices) - 2 for p in q.data.polygons) for q in o)); lid_normal(ROOT + '/public/models/lid-normal.png')
    sc = reset(); o = build(True); dress(o); gpu(sc, 64, 1400, 1000); world((.75, .86, 1), .35); area((-2.6, -2.2, 1.6), (0, 0, 0), 1.6, 70, size_y=3.2); area((2.6, -1.2, .8), (0, 0, 0), .5, 32, size_y=3.2); area((0, 1.6, 2.8), (0, 0, .4), 2.2, 60)
    tab = next(q for q in o if q.name.startswith('tab')); print('TAB', tab.name, len(tab.data.polygons), [round(v, 3) for v in tab.dimensions], [round(v, 3) for v in tab.location])
    e1 = bpy.data.objects.new('front', None); e2 = bpy.data.objects.new('top', None); [sc.collection.objects.link(e) for e in (e1, e2)]
    for q in list(o): c = q.copy(); sc.collection.objects.link(c); q.parent = e1; c.parent = e2
    e1.location.x = -.42; e2.location.x = .5; e2.rotation_euler = (math.radians(50), 0, 0)
    camera((.04, -7.4, .1), (.04, 0, 0), 120); bg = mat('bg', '#1E88E5', .9); obj('back', [(-9, 3, -6), (9, 3, -6), (9, 3, 6), (-9, 3, 6)], [(0, 1, 2, 3)], bg); bpy.ops.wm.save_as_mainfile(filepath=STUDIO + '/can.blend', compress=True); shot(STUDIO + '/check/can.png')
