# One fighter kite (half diagonal = 1): paper that bellies in the wind, two bamboo sticks, fin. Writes public/models/kite.glb
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
import numpy as np
sc = reset(); N = 26; paper, stick = mat('paper', '#E5331F', .8), mat('stick', '#C08A45', .55)
def z(x, y): e = 1 - abs(x) - abs(y); return -.17 * x * x - .05 * max(e, 0) * min(abs(x) * 3, 1) + .004 * math.sin(9 * x + 4 * y) * math.sin(7 * y)
uv = lambda x, y: ((x + 1.02) / 2.04, 1 - (-y + 1.02) / 2.28)
V, F = [], []
for i in range(N + 1):
    for j in range(N + 1): u, v = 2 * i / N - 1, 2 * j / N - 1; x, y = (u - v) / 2, (u + v) / 2; V.append((x, -z(x, y), y))
F = [(i * (N + 1) + j, (i + 1) * (N + 1) + j, (i + 1) * (N + 1) + j + 1, i * (N + 1) + j + 1) for i in range(N) for j in range(N)]
b = len(V); K = 6
for i in range(K + 1):
    for j in range(K + 1): y = -.84 - .36 * i / K; w = .2 * i / K; x = -w + 2 * w * j / K; V.append((x, .012 + .05 * (i / K) ** 2, y))
F += [(b + i * (K + 1) + j, b + (i + 1) * (K + 1) + j, b + (i + 1) * (K + 1) + j + 1, b + i * (K + 1) + j + 1) for i in range(K) for j in range(K)]
o = obj('paper', V, F, paper, sharp=180); l = o.data.uv_layers.new(name='UVMap')
for k, lp in enumerate(o.data.loops): c = o.data.vertices[lp.vertex_index].co; l.data[k].uv = uv(c.x, c.z)
def rod(pts, r):
    c = bpy.data.curves.new('stick', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 1; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = 1 - .35 * abs(2 * i / (len(pts) - 1) - 1) ** 2
    c.materials.append(stick); q = bpy.data.objects.new('stick', c); sc.collection.objects.link(q); return to_mesh(q, 60)
spine = rod([(0, -z(0, y) - .016, y) for y in np.linspace(1.0, -1.02, 14)], .0125); bow = rod([(x, -z(x, .56 * (1 - x * x)) - .018, .015 + .55 * (1 - (x / .97) ** 2)) for x in np.linspace(-.975, .975, 30)], .011); join([spine, bow], 'sticks')
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=ROOT + '/public/models/kite.glb', export_format='GLB', use_selection=True, export_yup=True, export_apply=True); print('TRIS', sum(sum(len(p.vertices) - 2 for p in q.data.polygons) for q in sc.objects))
