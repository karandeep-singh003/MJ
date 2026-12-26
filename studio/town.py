# The town, version two: solid houses with terraces, lanes and a clock tower, made to be flown through.
# Units: 1 = about two metres. x right, y away from us, z up. The street is z = 0, most roofs are near 5, the camera flies at 6 to 8.
# Writes studio/town.blend. Then: town_bake.py (light), town_out.py (files for the page).   studio/send.sh town.py
import sys, os, json, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
from mathutils import geometry
import numpy as np
sc = bpy.context.scene
for D_ in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.images, bpy.data.lights, bpy.data.cameras, bpy.data.worlds): bpy.data.batch_remove(list(D_))
WORDS = json.load(open(STUDIO + '/words.json')); random.seed(11); R_ = random.random
class Bag:  # loose faces waiting to become one mesh
    def __init__(s): s.v, s.f, s.c, s.m = [], [], [], []
BAG = {k: Bag() for k in ('big', 'small', 'pane', 'cloth', 'lantern', 'small_day', 'small_night')}; T = [Matrix.Identity(4)]; INFO = {'bulbs': [], 'bulbs_night': []}
def rgb(h): return srgb(h)[:3]
def face(g, pts, c, meta=0):
    b = BAG[g]; n = len(b.v); m = T[-1]; b.v += [tuple(m @ Vector(p)) for p in pts]; b.f.append(tuple(range(n, n + len(pts)))); b.c.append(rgb(c) if isinstance(c, str) else c); b.m.append(meta)
class at:  # with at(x, y, z, rz): everything inside is moved and turned
    def __init__(s, x=0, y=0, z=0, rz=0, rx=0, ry=0, k=1): s.m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Scale(k, 4)
    def __enter__(s): T.append(T[-1] @ s.m)
    def __exit__(s, *a): T.pop()
def dark(c, k): h = c.lstrip('#'); return '#' + ''.join('%02X' % max(0, min(255, int(int(h[i:i + 2], 16) * k))) for i in (0, 2, 4))
def box(x0, y0, z0, x1, y1, z1, c, b=.012, g='small'):
    X, Y, Z = (x0, x1), (y0, y1), (z0, z1); b = min(b, (x1 - x0) * .4, (y1 - y0) * .4, (z1 - z0) * .4)
    if b <= 0:
        for q in ([(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)]): face(g, [(X[i], Y[j], Z[k]) for i, j, k in q], c)
        return
    def P(i, j, k, a):  # corner i,j,k pulled in along every axis except a
        p = [X[i], Y[j], Z[k]]; s = (1 if i == 0 else -1, 1 if j == 0 else -1, 1 if k == 0 else -1)
        return tuple(p[n] + (0 if n == a else s[n] * b) for n in range(3))
    def add(q, out):
        a, bb, cc = [Vector(p) for p in q[:3]]
        if (bb - a).cross(cc - a).dot(Vector(out)) < 0: q = q[::-1]
        face(g, q, c)
    for a in range(3):
        o = [n for n in range(3) if n != a]
        for s in (0, 1):
            q = []
            for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)): i = [0, 0, 0]; i[a] = s; i[o[0]] = u; i[o[1]] = v; q.append(P(*i, a))
            n = [0, 0, 0]; n[a] = 1 if s else -1; add(q, n)
        for u in (0, 1):  # edges along axis a
            for v in (0, 1):
                e = []
                for w, ax in ((0, o[0]), (0, o[1]), (1, o[1]), (1, o[0])): i = [0, 0, 0]; i[a] = w; i[o[0]] = u; i[o[1]] = v; e.append(P(*i, ax))
                n = [0, 0, 0]; n[o[0]] = 1 if u else -1; n[o[1]] = 1 if v else -1; add(e, n)
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): add([P(i, j, k, 0), P(i, j, k, 1), P(i, j, k, 2)], (1 if i else -1, 1 if j else -1, 1 if k else -1))
class Side:  # one wall seen from outside: u runs right, v runs up, w sticks out
    def __init__(s, o, u, n): s.o, s.u, s.n = Vector(o), Vector(u), Vector(n)
    def p(s, u, v, w=0): return tuple(s.o + s.u * u + Vector((0, 0, v)) + s.n * w)
area2 = lambda L: sum(L[i][0] * L[(i + 1) % len(L)][1] - L[(i + 1) % len(L)][0] * L[i][1] for i in range(len(L)))
def extr(sd, loops, w0, w1, c, g='small', side=None, outer=True):  # a cut sheet: loops[0] is the outline, the rest are holes
    L = [l if (area2(l) > 0) == (i == 0) else l[::-1] for i, l in enumerate(loops)]; flat = [p for l in L for p in l]
    for t in geometry.tessellate_polygon([[Vector((a, b, 0)) for a, b in l] for l in L]):
        q = [flat[i] for i in t]; q = q if area2(q) > 0 else q[::-1]; face(g, [sd.p(a, b, w1) for a, b in q], c)
    for i, l in enumerate(L):
        if i == 0 and not outer: continue
        for k in range(len(l)): a, b = l[k], l[(k + 1) % len(l)]; face(g, [sd.p(*a, w0), sd.p(*b, w0), sd.p(*b, w1), sd.p(*a, w1)], side or c)
RR = lambda x, z, w, h: [(x, z), (x + w, z), (x + w, z + h), (x, z + h)]
def arch(x, z, w, h, point=True, n=7):
    r = w / 2; k = 1.25 if point else 1; return [(x, z), (x + w, z)] + [(x + r + r * math.cos(a), z + h - r * k + r * k * math.sin(a)) for a in [math.pi * i / (2 * n) for i in range(2 * n + 1)]]
DD = lambda x, z, r, s=1: [(x, z - r * s), (x + r, z), (x, z + r * s), (x - r, z)]
def sbox(sd, u0, v0, w0, u1, v1, w1, c, b=.01, g='small'):  # a box on a wall
    a, q = Vector(sd.p(u0, v0, w0)), Vector(sd.p(u1, v1, w1)); box(min(a.x, q.x), min(a.y, q.y), min(a.z, q.z), max(a.x, q.x), max(a.y, q.y), max(a.z, q.z), c, b, g)
def lathe2(prof, x, y, z, c, seg=20, g='small', a0=0, a1=2 * math.pi):
    with at(x, y, z):
        for i in range(len(prof) - 1):
            (r0, h0), (r1, h1) = prof[i], prof[i + 1]; col = c[i % len(c)] if isinstance(c, list) else c
            for s in range(seg):
                a, b = a0 + (a1 - a0) * s / seg, a0 + (a1 - a0) * (s + 1) / seg; q = [(r0 * math.cos(a), r0 * math.sin(a), h0), (r0 * math.cos(b), r0 * math.sin(b), h0), (r1 * math.cos(b), r1 * math.sin(b), h1), (r1 * math.cos(a), r1 * math.sin(a), h1)]
                if r0 < 1e-5: q = [q[0], q[2], q[3]]
                elif r1 < 1e-5: q = q[:3]
                face(g, q, col)
def rod(p, q, r, c, n=5, g='small'):
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); a = d.orthogonal().normalized(); b = d.cross(a)
    for i in range(n): s, t = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; u, v = a * math.cos(s) + b * math.sin(s), a * math.cos(t) + b * math.sin(t); face(g, [p + u * r, p + v * r, q + v * r, q + u * r], c)
sag = lambda a, b, d, n: [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - d * 4 * t * (1 - t)) for t in [i / n for i in range(n + 1)]]
# ---- parts of a house
FR = {'n': 0}
def window(sd, k, u, v, w, h, trim, shut=None, hood=True):  # returns the hole for the wall
    point = k == 'point'; L = arch(u, v, w, h, point) if k in ('arch', 'point') else RR(u, v, w, h); FR['n'] += 1; seed = R_()
    a = max(p[0] for p in L); z1 = max(p[1] for p in L); face('pane', [sd.p(u - .02, v - .02, -.13), sd.p(a + .02, v - .02, -.13), sd.p(a + .02, z1 + .02, -.13), sd.p(u - .02, z1 + .02, -.13)], (seed, 0, 0), 1)
    t = .055; O = arch(u - t, v - .01, w + 2 * t, h + t * 1.6, point) if k in ('arch', 'point') else RR(u - t, v - t, w + 2 * t, h + 2 * t); extr(sd, [O, L], 0, .045, trim)
    if k == 'door': sbox(sd, u + .03, v, -.1, u + w - .03, v + h - .02, -.05, shut or '#0A5F63'); [sbox(sd, u + .1 + q * (w * .5 - .02), v + zz * h, -.05, u + w * .5 - .05 + q * (w * .5 - .02), v + (zz + .36) * h, -.03, dark(shut or '#0A5F63', 1.18), .012) for q in (0, 1) for zz in (.1, .54)]; return L
    sbox(sd, u + w / 2 - .016, v, -.11, u + w / 2 + .016, v + h, -.07, trim, 0); sbox(sd, u, v + h * .58, -.11, u + w, v + h * .58 + .03, -.075, trim, 0)
    if k == 'rect':
        sbox(sd, u - .1, v - .13, 0, u + w + .1, v - .06, .13, trim, .012)
        if hood: sbox(sd, u - .13, v + h + .1, 0, u + w + .13, v + h + .15, .26, trim, .012)
        if shut:
            for s in (-1, 1):  # open wooden shutters with slats
                hinge = Vector(sd.p(u - .03 if s < 0 else u + w + .03, v, .05)); ang = math.atan2(sd.u.y, sd.u.x); sw = w / 2 + .01
                with at(*hinge, ang + (math.pi - .42 if s < 0 else .42)):
                    y0 = -.02; box(0, y0, 0, sw, y0 + .03, h, shut, .006); [box(.035, (y0 - .014 if s > 0 else y0 + .03), .05 + i * (h - .08) / 7, sw - .035, (y0 if s > 0 else y0 + .044), .05 + i * (h - .08) / 7 + .055, dark(shut, .86), 0) for i in range(7)]
    return L
def balcony(sd, u, v, w, trim, iron='#2A1B3D', out=.42):
    sbox(sd, u, v - .08, 0, u + w, v, out, trim, .015); [sbox(sd, u + q - .03, v - .24, 0, u + q + .03, v - .08, out * .7, trim, .01) for q in (.12, w - .12)]
    n = int(w / .13); [rod(sd.p(u + .03 + i * (w - .06) / n, v, out - .03), sd.p(u + .03 + i * (w - .06) / n, v + .42, out - .03), .009, iron, 4) for i in range(n + 1)]
    [rod(sd.p(q, v + .06 + i * (out - .09) / 3, 0), sd.p(q, v + .06, 0), .001, iron, 3) for q in () for i in range(3)]
    for q in (u + .03, u + w - .03): [rod(sd.p(q, v, .06 + i * (out - .09) / 3), sd.p(q, v + .42, .06 + i * (out - .09) / 3), .009, iron, 4) for i in range(3)]; rod(sd.p(q, v + .42, 0), sd.p(q, v + .42, out - .03), .016, iron, 5)
    rod(sd.p(u + .02, v + .42, out - .03), sd.p(u + w - .02, v + .42, out - .03), .018, iron, 5)
def wall(sd, w, h, c, trim, floors, shut=None, z0=0, low=1.5):  # floors: (kind, count) from the top floor down
    holes = []; fh = 1.5; top = h - .36
    for i, (k, n) in enumerate(floors):
        v = top - i * fh - .82
        if v < low: break
        if k == 'none' or not n: continue
        ww = min(.62, (w - .3) / n * .6); step = (w - .24) / n
        for j in range(n):
            u = .12 + step * (j + .5) - ww / 2
            if k == 'jaali' or (k == 'mix' and j % 2):  # a pierced screen
                s = .15; W_ = min(step - .16, 1.1); u = .12 + step * (j + .5) - W_ / 2; H_ = .84; nx, nz = int(W_ / s), int(H_ / (s * .62)); hs = [DD(u + s * (a + .5 + (b % 2) * .5), v + s * .62 * (b + .6), s * .34) for b in range(nz) for a in range(nx - (b % 2))]; holes += hs; face('pane', [sd.p(u, v - .02, -.15), sd.p(u + W_, v - .02, -.15), sd.p(u + W_, v + H_, -.15), sd.p(u, v + H_, -.15)], (R_(), 0, 0), 1); extr(sd, [RR(u - .06, v - .07, W_ + .12, H_ + .12), RR(u - .01, v - .02, W_ + .02, H_ + .02)], 0, .04, trim); continue
            kk = 'rect' if k == 'mix' else k; hh = {'rect': .78, 'arch': .92, 'point': .98, 'door': 1.1, 'bal': 1.1}.get(kk, .78)
            if kk == 'bal': holes.append(window(sd, 'arch', u, v - .22, ww, hh, trim)); continue
            holes.append(window(sd, kk, u, v - (.1 if kk in ('arch', 'point') else 0), ww, hh, trim, shut if (i + j) % 2 == 0 or n < 3 else None))
        if k == 'bal': balcony(sd, .08, v - .24, w - .16, trim)
        if i < len(floors) - 1 and v - .42 > low: sbox(sd, -.02, v - .5, 0, w + .02, v - .42, .06, trim, .014)
    extr(sd, [RR(0, z0, w, h - z0)] + holes, -.14, 0, c, 'big', dark(c, .8), outer=False)
def pot(x, y, z, c='#C4502A', leaf='#0A8F63', s=1, n=11):
    lathe2([(0, 0), (.13 * s, 0), (.18 * s, .24 * s), (.215 * s, .24 * s), (.215 * s, .31 * s), (.17 * s, .31 * s), (.16 * s, .27 * s), (0, .27 * s)], x, y, z, c, 14)
    for i in range(n):  # leaves that fold along the middle and bend outward
        a = i * 2.399 + x * 3; l = s * (.42 + .2 * R_()); lean = .35 + .5 * R_(); col = dark(leaf, .8 + .4 * R_()); prev = None
        for k in range(5):
            t = k / 4; r = l * t * math.sin(lean) * (1 + .5 * t); h = l * t * math.cos(lean) - l * .3 * t * t; wd = l * .16 * math.sin(math.pi * min(1, .12 + t * .88)); d = (math.cos(a), math.sin(a)); o = (-d[1], d[0]); m = (x + d[0] * r, y + d[1] * r, z + .27 * s + h); L = (m[0] + o[0] * wd, m[1] + o[1] * wd, m[2] + wd * .35); RT = (m[0] - o[0] * wd, m[1] - o[1] * wd, m[2] + wd * .35)
            if prev: face('small', [prev[1], prev[0], m, L], col); face('small', [prev[0], prev[2], RT, m], dark(col, .88))
            prev = (m, L, RT)
def tank(x, y, z, c, s=1):
    for dx in (-.42, .42):
        for dy in (-.3, .3): box(x + dx * s - .04 * s, y + dy * s - .04 * s, z, x + dx * s + .04 * s, y + dy * s + .04 * s, z + .4 * s, '#6B4A2B')
    box(x - .56 * s, y - .46 * s, z + .4 * s, x + .56 * s, y + .46 * s, z + .47 * s, '#7C5733'); lathe2([(0, 0), (.44 * s, 0), (.47 * s, .04 * s)] + [(s * (.47 + .02 * (k % 2)), s * (.1 + k * .085)) for k in range(9)] + [(.42 * s, .88 * s), (.24 * s, .98 * s), (.2 * s, .99 * s), (.2 * s, 1.07 * s), (0, 1.08 * s)], x, y, z + .47 * s, c, 22); rod((x + .3 * s, y - .4 * s, z + .5 * s), (x + .3 * s, y - .4 * s, z), .02 * s, '#C9CCD2')
def dish(x, y, z, s=1, rz=.5):
    rod((x, y, z), (x, y, z + .5 * s), .022, '#C9CCD2')
    with at(x, y, z + .6 * s, rz, rx=math.radians(58)):
        lathe2([(0, 0), (.12 * s, .012 * s), (.24 * s, .05 * s), (.36 * s, .12 * s), (.378 * s, .13 * s), (.36 * s, .105 * s), (.2 * s, .02 * s), (0, -.02 * s)], 0, 0, 0, '#E9ECF2', 24); rod((0, -.3 * s, .09 * s), (0, 0, .36 * s), .01, '#555B66', 4); box(-.03 * s, -.03 * s, .33 * s, .03 * s, .03 * s, .4 * s, '#2A2A38', .005)
def aerial(x, y, z, h=1.2): rod((x, y, z), (x, y, z + h), .016, '#3A3550', 5); [rod((x - q, y, z + h - .1 - i * .13), (x + q, y, z + h - .1 - i * .13), .009, '#3A3550', 4) for i, q in enumerate((.18, .24, .3, .36))]
def cot(x, y, z, rz=0, c='#E5331F'):  # a charpai
    with at(x, y, z, rz):
        for a in (-.62, .62):
            for b in (-.32, .32): box(a - .035, b - .035, 0, a + .035, b + .035, .36, '#8A5A2E')
        [rod((-.66, b, .28), (.66, b, .28), .03, '#9A6635', 6) for b in (-.32, .32)]; [rod((a, -.34, .28), (a, .34, .28), .03, '#9A6635', 6) for a in (-.62, .62)]
        [box(-.6 + i * .1, -.3, .285, -.545 + i * .1, .3, .3, c if i % 3 == 1 else '#FFF1CF', 0) for i in range(12)]; box(.32, -.24, .3, .58, .24, .4, '#1547C0', .04)
def cooler(x, y, z, c='#C9D3DE'): box(x, y, z, x + .5, y + .42, z + .56, c, .02); [box(x + .05, y - .012, z + .08 + i * .06, x + .45, y, z + .11 + i * .06, dark(c, .7), 0) for i in range(7)]
def ladder(p, q, w=.2):
    p, q = Vector(p), Vector(q); [rod(p + Vector((d, 0, 0)), q + Vector((d, 0, 0)), .022, '#C08A45', 5) for d in (-w / 2, w / 2)]; n = int((q - p).length / .2); [rod(p.lerp(q, (i + .5) / n) + Vector((-w / 2, 0, 0)), p.lerp(q, (i + .5) / n) + Vector((w / 2, 0, 0)), .014, '#A8743A', 4) for i in range(n)]
KURTA = [(-.3, 0), (.3, 0), (.24, .5), (.27, .62), (.46, .38), (.56, .47), (.34, .84), (.12, .92), (0, .82), (-.12, .92), (-.34, .84), (-.56, .47), (-.46, .38), (-.27, .62), (-.24, .5)]
def cloth(pts, c, p, rz, band=None):  # one piece of washing with its own folds; it moves on the page
    P = [Vector(q) for q in pts]; n = len(P); xs, zs = [q[0] for q in pts], [q[1] for q in pts]; st = .055; seed = R_() * 9; inner = []
    x = min(xs) + st
    while x < max(xs):
        z = min(zs) + st
        while z < max(zs):
            if geometry.intersect_point_tri_2d is not None and sum(((P[i].y > z) != (P[(i + 1) % n].y > z)) and (x < (P[(i + 1) % n].x - P[i].x) * (z - P[i].y) / (P[(i + 1) % n].y - P[i].y) + P[i].x) for i in range(n)) % 2: inner.append(Vector((x, z)))
            z += st
        x += st
    extra = [];
    if band: x0, x1, zb = min(xs), max(xs), min(zs); extra = [Vector((x0, zb + .06)), Vector((x1, zb + .06)), Vector((x0, zb + .115)), Vector((x1, zb + .115))]; inner = [q for q in inner if min(abs(q.y - zb - .06), abs(q.y - zb - .115)) > .012]
    m_ = n + len(inner); V, _, F, *_r = geometry.delaunay_2d_cdt(P + inner + extra, [(i, (i + 1) % n) for i in range(n)] + ([(m_, m_ + 1), (m_ + 2, m_ + 3)] if band else []), [], 1, 1e-4)
    top = max(zs); hgt = top - min(zs)
    with at(*p, rz):
        for f in F:
            q = [V[i] for i in f]; q = q if area2(q) > 0 else q[::-1]; ps = []
            for v in q: d = (top - v[1]) / hgt; ps.append((v[0] * (1 - .05 * d), .035 * d * math.sin(v[0] * 15 + seed) + .02 * d * math.sin(v[0] * 31 + seed * 2), v[1] - top))
            m = sum(v[1] for v in q) / 3 - min(zs); face('cloth', ps, band if band and .06 < m < .115 else c, (top, seed))
def washing(a, b, items, d=.12, posts=1.0):
    if posts: [rod((*q[:2], q[2] - posts), (*q[:2], q[2] + .1), .028, '#6B4A2B') for q in (a, b)]
    L = sag(a, b, d, 16); [rod(L[i], L[i + 1], .008, '#F6EFE0', 4) for i in range(16)]; n = len(items); rz = math.atan2(b[1] - a[1], b[0] - a[0])
    for i, (k, c) in enumerate(items):
        t = (i + .6) / (n + .2); p = [a[j] + (b[j] - a[j]) * t for j in range(3)]; p[2] -= d * 4 * t * (1 - t)
        if k == 'kurta': pts = [(u * .8, v * .8) for u, v in KURTA]
        else: w, h = {'towel': (.42, .62), 'dupatta': (.34, 1.0), 'sheet': (.84, .7), 'small': (.24, .3)}[k]; pts = RR(-w / 2, 0, w, h)
        cloth(pts, c, p, rz, '#FFF1CF' if k in ('towel', 'dupatta', 'sheet') else None)
        [box(p[0] + q * math.cos(rz) - .014, p[1] + q * math.sin(rz) - .02, p[2] - .06, p[0] + q * math.cos(rz) + .014, p[1] + q * math.sin(rz) + .02, p[2] + .05, '#E0347A', 0) for q in (-.12, .12)]
def bulbs(a, b, d, n, g='small', key='bulbs'):
    L = sag(a, b, d, n); [rod(L[i], L[i + 1], .008, '#2A1B3D', 3, g) for i in range(n)]
    for p in L[1:-1]: lathe2([(.0, .0), (.02, 0), (.02, .045), (0, .045)], p[0], p[1], p[2] - .05, '#2A1B3D', 6, g); INFO[key].append([round(p[0], 3), round(p[1], 3), round(p[2] - .1, 3)])
def parapet(x, y, w, d, h, c, trim, kind, hp=.46, t=.12):
    def run(sd, L):
        if kind == 'solid': extr(sd, [RR(0, h - .02, L, hp)], -t, 0, c, 'big')
        elif kind == 'jaali': s = .2; n = int((L - .2) / s); o = (L - n * s) / 2; extr(sd, [RR(0, h - .02, L, hp)] + [DD(o + s * (i + .5), h + hp * .48, .07, 1.5) for i in range(n)], -t, 0, c, 'big')
        else: n = max(2, int(L / .17)); sbox(sd, 0, h - .02, -t, L, h + .08, 0, c, 0, 'big'); [lathe2([(.03, 0), (.045, .06), (.028, .12), (.045, .24), (.03, .3)], *sd.p((i + .5) * L / n, h + .07, -t / 2), trim, 8) for i in range(n)]
        sbox(sd, -.05, h + hp - .04, -t - .05, L + .05, h + hp + .04, .05, trim, .018, 'big')
    run(Side((x, y, 0), (1, 0, 0), (0, -1, 0)), w); run(Side((x + w, y, 0), (0, 1, 0), (1, 0, 0)), d); run(Side((x, y + d, 0), (0, -1, 0), (-1, 0, 0)), d)
    run(Side((x, y + d - t, 0), (1, 0, 0), (0, -1, 0)), w); ins = Side((x + t, y, 0), (0, 1, 0), (1, 0, 0)); 
    if kind != 'post': extr(ins, [RR(t, h - .02, d - 2 * t, hp)], -.01, 0, c, 'big', outer=False); extr(Side((x + w - t, y + d, 0), (0, -1, 0), (-1, 0, 0)), [RR(t, h - .02, d - 2 * t, hp)], -.01, 0, c, 'big', outer=False)
    for a in (x + .04, x + w - .04):
        for b in (y + .04, y + d - .04): box(a - .1, b - .1, h - .02, a + .1, b + .1, h + hp + .12, trim, .02); lathe2([(.0, 0), (.075, .05), (.09, .11), (.05, .18), (0, .26)], a, b, h + hp + .12, trim, 10)
def house(x, y, w, d, h, c, trim, front, left=None, right=None, shut=None, para='solid', floor='#D98A63', cornice=True):
    z = 0; wall(Side((x, y, 0), (1, 0, 0), (0, -1, 0)), w, h, c, trim, front, shut); wall(Side((x + w, y, 0), (0, 1, 0), (1, 0, 0)), d, h, c, trim, right or [], shut); wall(Side((x, y + d, 0), (0, -1, 0), (-1, 0, 0)), d, h, c, trim, left or [], shut)
    face('big', [(x, y, h), (x + w, y, h), (x + w, y + d, h), (x, y + d, h)], floor); parapet(x, y, w, d, h, c, trim, para)
    if cornice: box(x - .09, y - .09, h - .14, x + w + .09, y + d, h - .02, trim, .02, 'big'); n = int(w / .22); [box(x + .06 + i * (w - .2) / n, y - .075, h - .24, x + .14 + i * (w - .2) / n, y, h - .14, trim, 0) for i in range(n + 1)]
def hut(x, y, z, w, d, h, c, trim, door='#0A5F63'):  # the little stair room on a roof
    wall(Side((x, y, z), (1, 0, 0), (0, -1, 0)), w, h, c, trim, [('door', 1)], door, low=-9); [wall(Side(o, u, n), d, h, c, trim, [('rect', 1)], None, low=-9) for o, u, n in (((x + w, y, z), (0, 1, 0), (1, 0, 0)), ((x, y + d, z), (0, -1, 0), (-1, 0, 0)))]; box(x - .12, y - .14, z + h, x + w + .12, y + d + .1, z + h + .12, trim, .025, 'big')
def tower(x, y, s, body, trim, roofc, hc):  # clock at height hc
    w = 1.3 * s; Q = lambda sd, z0, z1, holes, c: extr(sd, [RR(0, z0, w, z1 - z0)] + holes, -.2, 0, c, 'big', dark(c, .8), outer=False); sides = [Side((x - w / 2, y - w / 2, 0), (1, 0, 0), (0, -1, 0)), Side((x + w / 2, y - w / 2, 0), (0, 1, 0), (1, 0, 0)), Side((x - w / 2, y + w / 2, 0), (0, -1, 0), (-1, 0, 0))]; r = .5 * s; z1 = hc - .78 * s
    for sd in sides:
        hs = []
        for z in np.arange(z1 - 1.5 * s, 1, -1.75 * s): L = arch(w / 2 - .24 * s, z, .48 * s, 1.15 * s); hs.append(L); face('pane', [sd.p(w / 2 - .3 * s, z - .05, -.18), sd.p(w / 2 + .3 * s, z - .05, -.18), sd.p(w / 2 + .3 * s, z + 1.2 * s, -.18), sd.p(w / 2 - .3 * s, z + 1.2 * s, -.18)], (.05, 0, 0), 1); extr(sd, [arch(w / 2 - .31 * s, z - .02, .62 * s, 1.26 * s), L], 0, .06, trim); sbox(sd, -.03, z - .22 * s, 0, w + .03, z - .12 * s, .08, trim, .02)
        for u in (0, w - .16 * s): sbox(sd, u, 0, 0, u + .16 * s, z1, .05, trim, .015)
        Q(sd, 0, z1, hs, body); extr(sd, [RR(0, hc - .66 * s, w, 1.32 * s)], -.02, 0, body, 'big', outer=False); ring = lambda q: [(w / 2 + q * math.cos(a), hc + q * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]]
        extr(sd, [ring(.6 * s), ring(.5 * s)], 0, .1 * s, trim, 'small'); extr(sd, [ring(.52 * s)], 0, .03 * s, '#FFF6E5', 'big', outer=False)
        for i in range(12): a = math.pi * i / 6; q = .42 * s; extr(sd, [DD(w / 2 + q * math.sin(a), hc + q * math.cos(a), (.036 if i % 3 else .06) * s)], .03 * s, .045 * s, '#2A0F3D', 'small')
    e = w / 2; box(x - e - .16 * s, y - e - .16 * s, z1, x + e + .16 * s, y + e, hc - .64 * s, trim, .03, 'big'); box(x - e - .16 * s, y - e - .16 * s, hc + .64 * s, x + e + .16 * s, y + e, hc + .8 * s, trim, .03, 'big')
    n = 4; prof = [(.86, .8), (.62, 1.12), (.42, 1.62), (.2, 2.15), (0, 2.6)]  # a curved four-sided roof
    for i in range(4):
        (a0, h0), (a1, h1) = prof[i], prof[i + 1]
        for k in range(4): u, v = [(-1, -1), (1, -1), (1, 1), (-1, 1)][k], [(1, -1), (1, 1), (-1, 1), (-1, -1)][k]; q = [(x + u[0] * a0 * s * .84, y + u[1] * a0 * s * .84, hc + h0 * s), (x + v[0] * a0 * s * .84, y + v[1] * a0 * s * .84, hc + h0 * s), (x + v[0] * a1 * s * .84, y + v[1] * a1 * s * .84, hc + h1 * s), (x + u[0] * a1 * s * .84, y + u[1] * a1 * s * .84, hc + h1 * s)]; face('big', q if a1 else q[:3], dark(roofc, 1 - .05 * (i % 2)))
    lathe2([(0, 0), (.05 * s, .02 * s), (.09 * s, .12 * s), (.04 * s, .2 * s), (.02 * s, .3 * s), (0, .5 * s)], x, y, hc + 2.52 * s, '#FFB612', 12); INFO['clock'] = [x, y - e, hc, s]
def letters(name, lines, x, y, z0, cap):
    g = cap * .05; n = len(lines); O = []
    for i, t in enumerate(lines):
        k = cap / 1000; loops = [[(a * k, b * k) for a, b in r] for p in WORDS[t]['polys'] for r in p]; o = curve2d(name, loops, 0, .34, .022, None, 1); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z0 + (n - 1 - i) * (cap + g)); O.append(to_mesh(o, 25))
    o = join(O, name); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.data.name = name; return o
def frame(x0, x1, z0, z1, y, rows, ups, g):  # bamboo behind the letters
    for i in range(ups): x = x0 + (x1 - x0) * i / (ups - 1); rod((x + .04 * (-1) ** i, y, z0), (x - .03 * (-1) ** i, y, z1 + .1 * (i % 3)), .055, '#C08A45', 8, g); [box(x - .05, y - .07, z - .05, x + .05, y + .07, z + .05, '#7A4A22', .01, g) for z in rows if z < z1]
    [rod((x0 - .25, y - .09, z + .02), (x1 + .25, y - .09, z - .03), .042, '#A8743A', 7, g) for z in rows]; rod((x0, y + .1, rows[0]), ((x0 + x1) / 2, y + .1, rows[-1]), .034, '#A8743A', 6, g); rod((x1, y + .1, rows[0]), ((x0 + x1) / 2, y + .1, rows[-1]), .034, '#A8743A', 6, g)
def spool(x, y, z, s=1, rz=-.25):  # the charkhi that holds the thread
    a = '#C98A3C'
    with at(x, y, z + .44 * s, rz, ry=math.pi / 2):
        for pr, c in (([(0, -.42), (.42, -.42), (.44, -.4), (.44, -.36), (.42, -.34), (.24, -.34)], '#E5331F'), ([(.24, .34), (.42, .34), (.44, .36), (.44, .4), (.42, .42), (0, .42)], '#E5331F'), ([(.24, -.34)] + [(.3 + .05 * math.cos(q * 1.4 / 14) + (.006 if i % 2 else 0), q / 14 * .31) for i, q in enumerate(range(-14, 15))] + [(.24, .34)], '#FFF6E5'), ([(0, -.95), (.045, -.95), (.06, -.8), (.05, -.42)], a), ([(.05, .42), (.06, .8), (.045, .95), (0, .95)], a)): lathe2([(r * s, h * s) for r, h in pr], 0, 0, 0, c, 40)
exec(open(STUDIO + '/town_plan.py').read())
# ---------------------------------------------------------------- loose faces become meshes
def build(name, merge, angle):
    b = BAG[name]; me = bpy.data.meshes.new(name); me.from_pydata(b.v, [], b.f); me.update(); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); cols = np.zeros((len(me.loops), 4), np.float32); cols[:, 3] = 1; i = 0
    ln = np.array([len(f) for f in b.f]); cols[:, :3] = np.repeat(np.array(b.c, np.float32), ln, axis=0); ca.data.foreach_set('color', cols.ravel()); nm = np.zeros(len(me.polygons) * 3, np.float32); me.polygons.foreach_get('normal', nm); nm = nm.reshape(-1, 3)
    if name == 'cloth': at_ = me.attributes.new('hang', 'FLOAT', 'FACE'); at_.data.foreach_set('value', np.array([m[1] for m in b.m], np.float32))
    bm = bmesh.new(); bm.from_mesh(me)
    if name[:5] in ('big', 'small', 'pane'): bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.y > .62 or f.normal.z < -.9 and name == 'big'], context='FACES')  # sides nobody can ever see
    if merge: bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge)
    bm.to_mesh(me); bm.free()
    if angle: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(angle))
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
OB = {'big': build('big', .0005, 0), 'small': build('small', .0005, 38), 'pane': build('pane', 0, 0), 'cloth': build('cloth', .0005, 80), 'lantern': build('lantern', .0005, 38), 'small_day': build('small_day', .0005, 38), 'small_night': build('small_night', .0005, 38)}
for n in ('sign_day', 'sign_night'):
    o = OB[n] = bpy.data.objects[n]; me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); cc = np.ones((len(me.loops), 4), np.float32); cc[:, :3] = rgb('#FFFFFF'); ca.data.foreach_set('color', cc.ravel()); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.y > .62], context='FACES'); bm.to_mesh(me); bm.free()
m = mat('town', '#ffffff', .85); nt = m.node_tree; at1 = nt.nodes.new('ShaderNodeVertexColor'); at1.layer_name = 'Col'; nt.links.new(at1.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
pm = mat('pane', '#1B1440', .3); em = nt = pm.node_tree; v = nt.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; sp = nt.nodes.new('ShaderNodeSeparateColor'); gt = nt.nodes.new('ShaderNodeMath'); gt.name = 'lit'; gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 2; nt.links.new(v.outputs[0], sp.inputs[0]); nt.links.new(sp.outputs[0], gt.inputs[0]); b = nt.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = srgb('#FFC766'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 3.2; nt.links.new(gt.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], b.inputs['Emission Strength'])
for n, o in OB.items(): o.data.materials.clear(); o.data.materials.append(pm if n == 'pane' else m)
OB['lantern'].hide_render = OB['lantern'].hide_viewport = True
json.dump(INFO, open(STUDIO + '/town/info.json', 'w'))
for w_ in bpy.context.window_manager.windows:
    for a in w_.screen.areas:
        if a.type == 'VIEW_3D': s = a.spaces.active; s.shading.type = 'SOLID'; s.shading.color_type = 'VERTEX'; s.shading.light = 'STUDIO'; s.shading.show_cavity = True; s.clip_end = 400; r = s.region_3d; r.view_perspective = 'PERSP'; r.view_location = (2, 6, 5); r.view_distance = 34; r.view_rotation = Vector((.25, 1, -.42)).to_track_quat('-Z', 'Y')
print('TRIS', {n: sum(len(p.vertices) - 2 for p in o.data.polygons) for n, o in OB.items()}, 'bulbs', len(INFO['bulbs'])); bpy.ops.wm.save_as_mainfile(filepath=STUDIO + '/town.blend', compress=True)
