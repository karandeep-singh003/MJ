# Writes the finished town as plain arrays into studio/town/out for tools/build-town3d.mjs, which packs them for the page.
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
import numpy as np; OUT = STUDIO + '/town/'; os.makedirs(OUT + 'out', exist_ok=True); H = {}
def get(col, name, n, k, t=np.float32): a = np.zeros(n * k, t); col.foreach_get(name, a); return a.reshape(-1, k) if k > 1 else a
enc = lambda c: np.clip(np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055), 0, 1)
def weld(cols, avg=None):  # same corner, same values: one vertex. avg: columns that are averaged inside a group
    q = np.concatenate([np.round(c * k).astype(np.int64) for c, k in cols], 1); u, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); out = None
    if avg is not None: n = np.bincount(inv); out = np.stack([np.bincount(inv, avg[:, i]) / n for i in range(avg.shape[1])], 1)
    return first, inv, out
def save(name, **k):
    H[name] = {}
    for a, v in k.items(): v = np.ascontiguousarray(v); v.tofile(OUT + f'out/{name}.{a}'); H[name][a] = [str(v.dtype), list(v.shape)]
yup = lambda p: np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1)  # Blender's z up becomes the page's y up
for name in ('big', 'sign_day', 'sign_night', 'small', 'small_day', 'small_night', 'cloth', 'pane', 'lantern'):
    o = bpy.data.objects[name]; me = o.data; me.calc_loop_triangles(); nl = len(me.loops); T = get(me.loop_triangles, 'loops', len(me.loop_triangles), 3, np.int32); vi = get(me.loops, 'vertex_index', nl, 1, np.int32); P = yup(get(me.vertices, 'co', len(me.vertices), 3)[vi]); N = yup(get(me.corner_normals, 'vector', nl, 3)); C = enc(get(me.color_attributes['Col'].data, 'color', nl, 4)[:, :3]); pk, nk, ck = (P, 2000), (N, 60), (C, 255)
    if name in ('big', 'sign_day', 'sign_night'): U = get(me.uv_layers['Light'].data, 'uv', nl, 2); f, inv, _ = weld([pk, nk, ck, (U, 16384)]); save(name, pos=P[f], nor=N[f], col=C[f].astype(np.float32), uv=np.stack([U[f, 0], 1 - U[f, 1]], 1).astype(np.float32), idx=inv[T].astype(np.uint32))
    elif name == 'pane': f, inv, _ = weld([pk, nk, (get(me.color_attributes['Col'].data, 'color', nl, 4)[:, :1], 9999)]); save(name, pos=P[f], nor=N[f], seed=get(me.color_attributes['Col'].data, 'color', nl, 4)[f, :1].astype(np.float32), idx=inv[T].astype(np.uint32))
    elif name == 'lantern': f, inv, _ = weld([pk, nk, ck]); save(name, pos=P[f], nor=N[f], col=C[f].astype(np.float32), idx=inv[T].astype(np.uint32))
    else:
        L = lambda t: np.load(OUT + f'{t}_{name}.npy').astype(np.float32); day = np.maximum(L('day_all') - L('day_sun'), 0) if name != 'small_night' else np.zeros((nl, 3), np.float32); night = L('night_all') if name != 'small_day' else np.zeros((nl, 3), np.float32); cols = [pk, nk, ck]
        if name == 'cloth': face = np.repeat(get(me.attributes['hang'].data, 'value', len(me.polygons), 1), get(me.polygons, 'loop_total', len(me.polygons), 1, np.int32))[:, None]; cols.append((face, 500))
        f, inv, A = weld(cols, np.concatenate([day, night], 1)); k = dict(pos=P[f], nor=N[f], col=C[f].astype(np.float32), day=A[:, :3].astype(np.float32), night=A[:, 3:].astype(np.float32), idx=inv[T].astype(np.uint32))
        if name == 'cloth': k['hang'] = face[f].astype(np.float32)
        save(name, **k)
    print(name, 'verts', len(f), 'tris', len(T))
S = np.load(OUT + 'day_all.npy').shape[0]; save('light', day=np.maximum(np.load(OUT + 'day_all.npy').astype(np.float32) - np.load(OUT + 'day_sun.npy').astype(np.float32), 0), night=np.load(OUT + 'night_all.npy').astype(np.float32)); H['info'] = json.load(open(OUT + 'info.json')); json.dump(H, open(OUT + 'out/head.json', 'w'))
