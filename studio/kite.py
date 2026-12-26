# The fighter kite, second version. Half diagonal = 1. Thin paper is hung on two bamboo sticks and blown by wind in a cloth simulation.
# Writes public/models/kite.glb, studio/kite-art/normal.png (folds), studio/kite-art/marks.png (R cloudy paper, G double paper, B near a stick), studio/kite.blend
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
import numpy as np, random
random.seed(4); rng = np.random.default_rng(4); ART = STUDIO + '/kite-art/'
sc = bpy.context.scene
for D in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.images, bpy.data.lights, bpy.data.cameras, bpy.data.worlds): bpy.data.batch_remove(list(D))
sc.frame_set(1)
spineZ = lambda y: -.055 * y * y; bowY = lambda x: .015 + .55 * (1 - (x / .975) ** 2); bowZ = lambda x: spineZ(.565) - .17 * x * x
def show():
    try: bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1) if sc.frame_current % 3 == 0 else None
    except Exception: pass
def view():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type == 'VIEW_3D':
                s = a.spaces.active; s.shading.type = 'MATERIAL' if bpy.data.images else 'SOLID'; r = s.region_3d; r.view_perspective = 'PERSP'; r.view_location = (0, 0, -.05); r.view_distance = 3.6; r.view_rotation = Vector((-.32, 1, -.12)).to_track_quat('-Z', 'Y')
# ---- 1. paper on its sticks, simulated
N = 140; idx = lambda i, j: i * (N + 1) + j; g = np.linspace(-1, 1, N + 1); Ug, Vg = np.meshgrid(g, g, indexing='ij'); X, Y = (Ug - Vg) / 2, (Ug + Vg) / 2
paper = mat('paper', '#F0498F', .55); o = obj('sail', [(x, 0, y) for x, y in zip(X.ravel(), Y.ravel())], [(idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)) for i in range(N) for j in range(N)], paper, sharp=180); view()
cell = 1 / N * 1.05; near_sp = np.abs(X) < cell * .6; near_bow = (np.abs(Y - bowY(X)) < cell * 1.0) & (np.abs(X) < .976); tips = (np.abs(X) > 1 - cell * 2.5) | (np.abs(Y) > 1 - cell * 2.5); pin = near_sp | near_bow | tips
arc = lambda x: x - np.sign(x) * (.34 ** 2) * np.abs(x) ** 3 / 6
bent = np.stack([np.where(pin, arc(X), X), np.where(near_sp, -spineZ(Y), np.where(near_bow, -bowZ(X), np.where(np.abs(X) > .5, -bowZ(X), -spineZ(Y)))), Y], -1).reshape(-1, 3)
o.shape_key_add(name='flat'); k = o.shape_key_add(name='bent'); k.data.foreach_set('co', bent.ravel().astype('f')); k.value = 0; k.keyframe_insert('value', frame=1); k.value = 1; k.keyframe_insert('value', frame=22)
vp = o.vertex_groups.new(name='pin'); vp.add([int(i) for i in np.flatnonzero(pin.ravel())], 1, 'REPLACE'); vh = o.vertex_groups.new(name='hem'); vh.add([int(i) for i in np.flatnonzero((np.maximum(np.abs(Ug), np.abs(Vg)) > 1 - 3.1 / N * 2).ravel())], 1, 'REPLACE')
c = o.modifiers.new('cloth', 'CLOTH'); s = c.settings; s.quality = 10; s.mass = .12; s.tension_stiffness = s.compression_stiffness = 22; s.shear_stiffness = 9; s.bending_stiffness = .35; s.tension_damping = s.compression_damping = 8; s.air_damping = 2; s.vertex_group_mass = 'pin'; s.pin_stiffness = 1; s.vertex_group_structural_stiffness = 'hem'; s.tension_stiffness_max = s.compression_stiffness_max = 300; s.shrink_min = -.006; s.effector_weights.gravity = 0; c.collision_settings.use_collision = False; c.point_cache.frame_end = 70
bpy.ops.object.effector_add(type='WIND', location=(0, -3, 0), rotation=(-math.pi / 2, 0, 0)); w = bpy.context.view_layer.objects.active; w.name = 'wind'; w.field.strength = 26; w.field.noise = .6; w.field.seed = 3; w.empty_display_size = .3
for f in range(1, 56): sc.frame_set(f); show()
P = np.empty((N + 1) ** 2 * 3, 'f'); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.vertices.foreach_get('co', P); P = P.reshape(N + 1, N + 1, 3).astype('d'); print('SAIL depth %.3f to %.3f' % (P[..., 1].min(), P[..., 1].max())); assert np.isfinite(P).all()
def smooth(A, n):
    for _ in range(n): B = np.pad(A, ((1, 1), (1, 1), (0, 0)), 'edge'); A = (B[1:-1, 1:-1] * 4 + B[:-2, 1:-1] + B[2:, 1:-1] + B[1:-1, :-2] + B[1:-1, 2:]) / 8
    return A
P = smooth(P, 2); q = np.clip((np.maximum(np.abs(Ug), np.abs(Vg)) - .86) / .13, 0, 1); q = q * q * (3 - 2 * q); P[..., 0] += (arc(X) - P[..., 0]) * q; P[..., 2] += (Y - P[..., 2]) * q  # the hem has a thread inside, so it stays straight
du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); Ng = np.cross(du, dv); Ng /= np.linalg.norm(Ng, axis=-1, keepdims=True); Ng *= np.sign(-Ng[..., 1:2]); T3 = np.stack([Ng[..., 0], Ng[..., 2], -Ng[..., 1]], -1)  # web axes: x right, y up, z to the viewer
# ---- 2. the fold and thickness pictures
W, H = 1280, 1430; px, py = np.meshgrid((np.arange(W) + .5) / W * 2.04 - 1.02, 1.02 - (np.arange(H) + .5) / H * 2.28); a, b = np.clip(px + py, -1, 1), np.clip(py - px, -1, 1)
def cubic(A, u, v):
    fu, fv = (u + 1) / 2 * N, (v + 1) / 2 * N; iu, iv = np.clip(np.floor(fu).astype(int), 0, N - 1), np.clip(np.floor(fv).astype(int), 0, N - 1); tu, tv = fu - iu, fv - iv; ker = lambda t: (((-t + 2) * t - 1) * t / 2, ((3 * t - 5) * t * t + 2) / 2, ((-3 * t + 4) * t + 1) * t / 2, (t - 1) * t * t / 2); ku, kv = ker(tu), ker(tv); out = 0
    for m in range(4):
        for n in range(4): out = out + A[np.clip(iu + m - 1, 0, N), np.clip(iv + n - 1, 0, N)] * (ku[m] * kv[n])[..., None]
    return out
nm = cubic(T3, a, b); h = np.zeros((H, W))
def blur(A, r):
    k = np.exp(-np.linspace(-2, 2, 2 * r + 1) ** 2); k /= k.sum()
    for ax in (0, 1): A = np.apply_along_axis(lambda m: np.convolve(np.pad(m, r, 'edge'), k, 'valid'), ax, A)
    return A
for _ in range(46):  # soft creases, as paper gets from hands
    cx, cy, th, L = rng.uniform(-.8, .8), rng.uniform(-.8, .8), rng.uniform(0, math.pi), rng.uniform(.12, .5); d = (px - cx) * math.sin(th) - (py - cy) * math.cos(th); q = (px - cx) * math.cos(th) + (py - cy) * math.sin(th); h += rng.choice([-1, 1]) * rng.uniform(.0012, .0036) * np.exp(-np.abs(d) / .03) * np.exp(-(q / L) ** 4)
h += (blur(rng.normal(size=(H, W)), 16) * .0045 + blur(rng.normal(size=(H, W)), 5) * .00022)
edge = 1 - np.maximum(np.abs(px + py), np.abs(py - px)); hem = (edge > -.001) & (edge < .05); dia = lambda x, y, r: np.abs(px - x) + np.abs(py - y) < r; thick = hem.astype('d')
for x, y, r in ((0, .565, .085),): thick = np.maximum(thick, dia(x, y, r))
for x, y in ((0, .93), (.93, 0), (-.93, 0), (0, -.91)): thick = np.maximum(thick, dia(x, y, .1) & (edge > 0))
thick = blur(thick, 1); h += thick * .0022; gy, gx = np.gradient(h, 2.28 / H, 2.04 / W); nm[..., 0] -= gx; nm[..., 1] += gy
fin = py < -.985; nm[fin] = (0, 0, 1); nm /= np.linalg.norm(nm, axis=-1, keepdims=True)
sp = np.where((py < 1) & (py > -1.02), np.abs(px), 9); bw = np.where(np.abs(px) < .98, np.abs(py - bowY(px)) / np.sqrt(1 + (1.1 * px / .95) ** 2), 9); near = np.exp(-(np.minimum(sp, bw) / .024) ** 2)
cloud = np.clip(.5 + blur(rng.normal(size=(H, W)), 22) * 2.6 + blur(rng.normal(size=(H, W)), 7) * .8 + rng.normal(size=(H, W)) * .03, 0, 1)
def save(name, A):
    im = bpy.data.images.get(name) or bpy.data.images.new(name, W, H); im.colorspace_settings.name = 'Non-Color'; B = np.ones((H, W, 4), 'f'); B[..., :3] = A[::-1]; im.pixels.foreach_set(B.ravel()); im.filepath_raw = ART + name + '.png'; im.file_format = 'PNG'; im.save(); return im
save('normal', nm * .5 + .5); save('marks', np.stack([cloud, thick, near], -1)); print('MAPS', W, H)
# ---- 3. light mesh for the page: sail, pleated fin, paper tassels
uv = lambda x, y: ((x + 1.02) / 2.04, 1 - (1.02 - y) / 2.28); step = 4; Lp = P[::step, ::step]; n = Lp.shape[0]; V = [tuple(p) for p in Lp.reshape(-1, 3)]; UV = [uv(x, y) for x, y in zip(X[::step, ::step].ravel(), Y[::step, ::step].ravel())]; FL = [(0., 0.)] * len(V); F = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]
def strip(rows, front=False):  # rows of (co, uv, flap)
    b, m = len(V), len(rows[0])
    for r in rows: [(V.append(c), UV.append(t), FL.append(f)) for c, t, f in r]
    F.extend((b + i * m + j, b + i * m + j + 1, b + (i + 1) * m + j + 1, b + (i + 1) * m + j) for i in range(len(rows) - 1) for j in range(m - 1))
PL = 24
def fin_point(r, j): q = 2 * j / PL - 1; t = r / 6; return (q * .205 * t ** .92, -spineZ(1) + .016 + (.002 + .03 * t) * (1 if j % 2 else -1), -.84 - (.36 - .035 * q * q) * t), uv(q * .19 * t, -.845 - .345 * t), (.55 * t * t, .3)
strip([[fin_point(r, j) for j in range(PL + 1)] for r in range(7)])
def tassel(x, y, z, count, spread, length, wide, ux, uy, angle=0):
    for i in range(count):
        q = 0 if count == 1 else 2 * i / (count - 1) - 1; L = length * rng.uniform(.72, 1.05); an = angle + q * spread; ph = rng.uniform(0, 6.28); curl = rng.uniform(-.05, .05); rows = []
        for r in range(8):
            t = r / 7; cx, cy, hw = x + q * wide + math.sin(an) * L * t + curl * t * t, y - math.cos(an) * L * t, .0085 * (1 - .25 * t); rows.append([(cx + sgn * hw, -z + .03 * math.sin(t * 3 + ph) * t + .004 * sgn, cy) for sgn in (-1, 1)])
        strip([[(c, uv(ux + .02 * q, uy), (.25 + 1.1 * (r / 7) ** 1.3, ph)) for c in row] for r, row in enumerate(rows)])
tassel(0, -1.18, spineZ(1), 11, .3, .27, .175, 0, -1.12); [tassel(sx * .965, -.02, bowZ(.96), 5, .34, .2, .008, 0, -1.12, sx * .12) for sx in (-1, 1)]
sail = obj('paper', V, F, None, sharp=180); l1 = sail.data.uv_layers.new(name='UVMap'); l2 = sail.data.uv_layers.new(name='flap')
for k, lp in enumerate(sail.data.loops): l1.data[k].uv = UV[lp.vertex_index]; l2.data[k].uv = (FL[lp.vertex_index][0], 1 - FL[lp.vertex_index][1])
# ---- 4. split bamboo, cotton windings
def rod(name, pts, wd, dp, nodes, seg=10, end=.55):
    pts = [Vector(p) for p in pts]; V, F, C = [], [], []; m = len(pts); base, dark = np.array(srgb('#D9A860')[:3]), np.array(srgb('#8A5A26')[:3]); fib = rng.uniform(.82, 1.12, seg)
    for i, p in enumerate(pts):
        t = i / (m - 1); d = (pts[min(i + 1, m - 1)] - pts[max(i - 1, 0)]).normalized(); side = d.cross(Vector((0, -1, 0))).normalized(); up = side.cross(d).normalized(); nd = sum(math.exp(-((t - q) / .006) ** 2) for q in nodes); k = (1 - (1 - end) * abs(2 * t - 1) ** 1.7) * (1 + .22 * nd)
        for s in range(seg): an = 2 * math.pi * (s + .5) / seg; cx, cy = math.cos(an), math.sin(an); q = (abs(cx) ** 4 + abs(cy) ** 4) ** -.25; V.append(p + side * cx * q * wd * k + up * cy * q * dp * k); C.append((*np.clip((base * fib[s] * (1 + .07 * math.sin(i * .9 + s))) * (1 - .6 * nd) + dark * .5 * nd, 0, 1), 1))
    F = [(i * seg + s, i * seg + (s + 1) % seg, (i + 1) * seg + (s + 1) % seg, (i + 1) * seg + s) for i in range(m - 1) for s in range(seg)] + [tuple(range(seg))[::-1], tuple((m - 1) * seg + s for s in range(seg))]
    q = obj(name, V, F, None, sharp=50); a = q.data.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); [setattr(a.data[i], 'color', c) for i, c in enumerate(C)]; return q
sag = lambda x, y: -float(cubic(P[..., 1:2], np.array([[x + y]]), np.array([[y - x]]))[0, 0, 0]) if abs(x) + abs(y) <= 1 else spineZ(y)
spine = rod('spine', [(0, -spineZ(y) - .011, y) for y in np.linspace(1.012, -1.1, 60)], .0125, .008, (.2, .47, .74)); bow = rod('bow', [(float(arc(x)), -bowZ(x) - .024, bowY(x)) for x in np.linspace(-.985, .985, 90)], .0095, .007, (.12, .33, .57, .81), end=.5); sticks = join([spine, bow], 'sticks')
def wind(p, d, r, turns, pitch, th=.0032):
    p, d = Vector(p), Vector(d).normalized(); s = d.cross(Vector((0, 1, 0))).normalized(); u = s.cross(d); c = bpy.data.curves.new('cotton', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = th; c.bevel_resolution = 1; sp = c.splines.new('POLY'); m = turns * 12; sp.points.add(m)
    for i in range(m + 1): t = i / 12 * 2 * math.pi; sp.points[i].co = (*(p + d * pitch * (i / 12 - turns / 2) + s * math.cos(t) * r * 1.25 + u * math.sin(t) * r), 1)
    q = bpy.data.objects.new('cotton', c); sc.collection.objects.link(q); return to_mesh(q, 60)
cot = [wind((0, -spineZ(.565) - .017, .565), d, .021, 5, .0065) for d in ((1, 0, 1), (1, 0, -1))] + [wind((0, -spineZ(-.22) - .011, -.22), (0, 0, 1), .0145, 5, .0065), wind((0, -spineZ(.965) - .011, .965), (0, 0, 1), .0125, 6, .0065), wind((0, -spineZ(1) - .011, -.955), (0, 0, 1), .0125, 7, .0065)] + [wind((sx * float(arc(.95)), -bowZ(.95) - .024, bowY(.95)), (1, 0, -sx * 1.1), .0105, 6, .0065) for sx in (-1, 1)]
cotton = join(cot, 'cotton'); cotton.data.materials.clear()
bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in (sail, sticks, cotton)]; bpy.ops.export_scene.gltf(filepath=ROOT + '/public/models/kite.glb', export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_materials='NONE', export_vertex_color='ACTIVE')
print('TRIS', {q.name: sum(len(p.vertices) - 2 for p in q.data.polygons) for q in (sail, sticks, cotton)}, os.path.getsize(ROOT + '/public/models/kite.glb') // 1024, 'KB')
bpy.data.objects.remove(o); bpy.data.objects.remove(w); view()
