# The paper town, by day (four o'clock) and by night (nine). run.sh roof.py day|night wide|tall [preview]
import sys, os, json, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
A = sys.argv[sys.argv.index('--') + 1:]; NIGHT = 'night' in A; TALL = 'tall' in A; PRE = 'preview' in A; ONLY = [a for a in A if a in ('far', 'sign', 'mid', 'near', 'all')]
sc = reset(); random.seed(7); WORDS = json.load(open(STUDIO + '/words.json')); W, H = (10.8, 15.0) if TALL else (25.6, 11.0)
M = {}
def paper(c, glow=0):
    k = (c, glow)
    if k in M: return M[k]
    m = mat('paper' + c, c, .82); nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = .15; tc = nt.nodes.new('ShaderNodeTexCoord'); g = nt.nodes.new('ShaderNodeNewGeometry')
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 34; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .72; nt.links.new(g.outputs['Position'], n.inputs['Vector']); bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .22; bp.inputs['Distance'].default_value = .012; nt.links.new(n.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.1; nt.links.new(g.outputs['Position'], n2.inputs['Vector']); hs = nt.nodes.new('ShaderNodeHueSaturation'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .93; mr.inputs[4].default_value = 1.07; nt.links.new(n2.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], hs.inputs['Value']); hs.inputs['Color'].default_value = srgb(c); nt.links.new(hs.outputs[0], b.inputs['Base Color'])
    if glow: b.inputs['Emission Color'].default_value = srgb(c); b.inputs['Emission Strength'].default_value = glow
    M[k] = m; return m
LAY = {n: bpy.data.collections.new(n) for n in ('far', 'sign', 'mid', 'near')}; [sc.collection.children.link(c) for c in LAY.values()]; cur = ['mid']
def put(o):
    [c.objects.unlink(o) for c in list(o.users_collection)]; LAY[cur[0]].objects.link(o); return o
def sheet(loops, y, c, thick=.035, x=0, z=0, rz=0, rx=0, glow=0, piv=None):  # a cut sheet standing up; loops in (x, z)
    px, pz = piv or (0, 0); o = curve2d('sheet', [[(a - px, b - pz) for a, b in L] for L in loops], 0, thick, .004, paper(c, glow), 1); o.rotation_euler = Matrix.Rotation(rz, 3, 'Z').to_euler() if False else (math.pi / 2 + rx, 0, rz); o.location = (x + px, y, z + pz); return put(o)
R = lambda x, z, w, h: [(x, z), (x + w, z), (x + w, z + h), (x, z + h)]
def arch(x, z, w, h, pointed=True, n=8):
    r = w / 2; top = [(x + w - r + r * math.cos(a), z + h - r + r * math.sin(a) * (1.25 if pointed else 1)) for a in [math.pi * i / (2 * n) * 2 for i in range(n + 1)]]; return [(x, z), (x + w, z)] + top
D = lambda x, z, r, s=1: [(x, z - r * s), (x + r, z), (x, z + r * s), (x - r, z)]
def tube(pts, r, c, y=None, glow=0):
    cu = bpy.data.curves.new('wire', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*(p if len(p) == 3 else (p[0], y, p[1])), 1)
    cu.materials.append(paper(c, glow)); o = bpy.data.objects.new('wire', cu); LAY[cur[0]].objects.link(o); return o
def spin(prof, x, y, z, c, seg=28, glow=0): o = lathe('spin', [(max(r, .0001) / MM, h / MM) for r, h in prof], seg, paper(c, glow), sharp=30); o.location = (x, y, z); return put(o)
def sag(a, b, d, n=18): return [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - d * 4 * t * (1 - t)) for t in [i / n for i in range(n + 1)]]
LIT = '#FFC766'
def house(x, w, h, y, c, trim, wins, back='#1B1440', depth=.9, cap=.14, base=-1):  # wins: (kind, x, z, w, h)
    holes = []
    for i, (k, wx, wz, ww, wh) in enumerate(wins):
        L = arch(x + wx, wz, ww, wh, k == 'point') if k in ('arch', 'point') else R(x + wx, wz, ww, wh)
        if k == 'jaali':
            s = .17; holes += [D(x + wx + s * (i + .5 + (j % 2) * .5), wz + s * .62 * (j + .7), s * .36) for j in range(int(wh / (s * .62))) for i in range(int(ww / s) - (j % 2))]; continue
        holes.append(L)
        if k == 'rect':
            t = .05; sheet([R(x + wx - t, wz - t, ww + 2 * t, wh + 2 * t), R(x + wx + .02, wz + .02, ww - .04, wh - .04)], y - .05, trim, .05); sheet([R(x + wx + ww / 2 - .018, wz, .036, wh)], y + .02, trim, .03)
            if ww > .4 and i % 2 == 0: [sheet([R(x + wx + (-ww / 2 - .03 if s < 0 else ww + .03), wz, ww / 2, wh)], y - .06, trim, .03, rz=s * -.5, piv=(x + wx + (-.03 if s < 0 else ww + .03), wz)) for s in (-1, 1)]
            sheet([R(x + wx - .1, wz - .12, ww + .2, .07)], y - .12, trim, .16)
        elif k in ('arch', 'point'): sheet([arch(x + wx - .06, wz - .02, ww + .12, wh + .09, k == 'point'), arch(x + wx + .01, wz, ww - .02, wh - .01, k == 'point')], y - .05, trim, .05)
    sheet([R(x, base, w, h - base)] + holes, y, c, .05)
    for i, (k, wx, wz, ww, wh) in enumerate(wins): on = NIGHT and random.random() < .72; sheet([R(x + wx - .06, wz - .06, ww + .12, wh + .16)], y + .2, (LIT if on else back), .02, glow=2.6 if on else 0)
    side = darker(c, .8); [sheet([R(0, base, depth, h - base)], y + .02, side, .04, x=xx, rz=math.pi / 2) for xx in (x + .03, x + w - .03)]; sheet([R(x - .07, h - .02, w + .14, cap)], y - .06, trim, .16); sheet([R(x, h + cap, w, .02)], y + depth / 2, darker(c, .9), .02)
def darker(c, k): c = c.lstrip('#'); return '#' + ''.join('%02X' % min(255, int(int(c[i:i + 2], 16) * k)) for i in (0, 2, 4))
def tank(x, y, z, c, s=1): [sheet([R(x + dx * s, z, .09 * s, .34 * s)], y + dy, '#6B4A2B', .06) for dx in (-.42, .33) for dy in (-.2, .2)]; sheet([R(x - .55 * s, z + .32 * s, 1.1 * s, .06)], y, '#6B4A2B', .7 * s); spin([(0, 0), (.44 * s, 0), (.46 * s, .05 * s)] + [(s * (.46 + .022 * (k % 2)), s * (.1 + k * .085)) for k in range(9)] + [(.4 * s, .9 * s), (.2 * s, 1.0 * s), (.19 * s, 1.08 * s), (0, 1.09 * s)], x, y, z + .38 * s, c)
def dish(x, y, z, s=1): tube([(x, z), (x, z + .5 * s)], .02, '#C9CCD2', y); o = spin([(0, 0), (.12 * s, .012 * s), (.24 * s, .05 * s), (.36 * s, .12 * s), (.375 * s, .125 * s)], x, y, z + .6 * s, '#E9ECF2'); o.rotation_euler = (math.radians(58), 0, math.radians(28)); tube([(x + .02, y - .04, z + .62 * s), (x + .1, y - .34, z + .8 * s)], .012, '#555B66')
def aerial(x, y, z, h=1.2): tube([(x, z), (x, z + h)], .016, '#3A3550', y); [tube([(x - q, z + h - .1 - i * .13), (x + q, z + h - .1 - i * .13)], .01, '#3A3550', y) for i, q in enumerate((.18, .24, .3, .36))]
def pot(x, y, z, c='#C4502A', leaf='#0A8F63', s=1):
    spin([(0, 0), (.13 * s, 0), (.18 * s, .24 * s), (.21 * s, .24 * s), (.21 * s, .31 * s), (.17 * s, .31 * s), (0, .29 * s)], x, y, z, c)
    for i in range(9): a = -1.15 + i * .29; l = s * (.5 + .16 * math.cos(i * 2.1)); q = [(0, 0), (l * .35, l * .13), (l, 0), (l * .35, -l * .13)]; sheet([[(u * math.sin(a) + v * math.cos(a), u * math.cos(a) - v * math.sin(a)) for u, v in q]], y - .08 + .03 * (i % 4), darker(leaf, .82 + .09 * (i % 4)), .012, x=x, z=z + .28 * s)
KURTA = [(-.3, 0), (.3, 0), (.24, .5), (.27, .62), (.46, .38), (.56, .47), (.34, .84), (.12, .92), (0, .82), (-.12, .92), (-.34, .84), (-.56, .47), (-.46, .38), (-.27, .62), (-.24, .5)]
def washing(x0, x1, y, z, items, d=.12):
    P0, P1 = (x0, y, z), (x1, y, z); [tube([(x, z - 1.0), (x, z + .12)], .028, '#6B4A2B', y) for x in (x0, x1)]; L = sag(P0, P1, d); tube(L, .01, '#F6EFE0'); n = len(items)
    for i, (k, c) in enumerate(items):
        t = (i + .8) / (n + .6); x = x0 + (x1 - x0) * t; zz = z - d * 4 * t * (1 - t)
        if k == 'kurta': sheet([[(a * .8, b * .8 - .73) for a, b in KURTA]], y - .02, c, .012, x=x, z=zz, rz=.12 * (-1) ** i)
        else: w, h = {'towel': (.42, .62), 'dupatta': (.34, 1.0), 'sheet': (.8, .66), 'small': (.24, .3)}[k]; sheet([R(-w / 2, -h, w, h)], y - .02, c, .012, x=x, z=zz, rz=.1 * (-1) ** i); sheet([R(-w / 2, -h + .07, w, .05)], y - .036, '#FFF1CF', .01, x=x, z=zz, rz=.1 * (-1) ** i)
        [sheet([R(x + q - .015, zz - .05, .03, .1)], y - .05, '#E0347A', .02) for q in (-.12, .12)]
def bulbs(a, b, d, n): L = sag(a, b, d, n); tube(L, .009, '#2A1B3D'); [spin([(0, -.055), (.035, -.045), (.048, 0), (.03, .04), (.018, .07), (0, .07)], p[0], p[1], p[2] - .06, '#FFD98A', 10, glow=26 if NIGHT else 0) for p in L[1:-1]]
def tower(x, y, z, s, hour, body, trim, roofc):
    r = lambda a, b, w, h: R(x + a * s, z + b * s, w * s, h * s); sheet([r(-.62, -2, 1.24, 4.6), arch(x - .2 * s, z + .2 * s, .4 * s, 1.1 * s), arch(x - .2 * s, z + 1.6 * s, .4 * s, .8 * s)], y, body, .06); sheet([r(-.5, -2, 1, 4.6)], y + .2, LIT if NIGHT else '#4A1230', .02, glow=2 if NIGHT else 0); sheet([r(-.74, 2.55, 1.48, .16)], y - .1, trim, .3); sheet([r(-.68, 2.7, 1.36, 1.36)], y - .06, body, .1); sheet([r(-.78, 4.04, 1.56, .16)], y - .12, trim, .34)
    sheet([[(x - .74 * s, z + 4.2 * s), (x + .74 * s, z + 4.2 * s), (x + .3 * s, z + 5.0 * s), (x, z + 5.7 * s), (x - .3 * s, z + 5.0 * s)]], y, roofc, .08); sheet([D(x, z + 5.8 * s, .12 * s, 1.3)], y, trim, .05)
    circ = lambda q: [(x + q * s * math.cos(a), z + 3.38 * s + q * s * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]]; sheet([circ(.56)], y - .15, trim, .06); sheet([circ(.49)], y - .19, '#FFF6E5', .04, glow=1.1 if NIGHT else 0)
    for i in range(12): a = math.pi * i / 6; q = .41 * s; sheet([D(x + q * math.sin(a), z + 3.38 * s + q * math.cos(a), (.034 if i % 3 else .055) * s)], y - .22, '#2A0F3D', .02)
    for a, l, w in ((math.pi * hour / 6, .24, .05), (0, .36, .036)): dx, dz = math.sin(a), math.cos(a); q = [(-w / 2, -.06), (w / 2, -.06), (w / 3, l), (0, l + .04), (-w / 3, l)]; sheet([[(x + s * (u * dz + v * dx), z + 3.38 * s + s * (-u * dx + v * dz)) for u, v in q]], y - .25, '#2A0F3D', .02)
def sign(text, x, z, cap, y, c='#FFFFFF', thick=.3):
    k = cap / 1000; g = WORDS[text]; loops = [[(a * k, b * k) for a, b in r] for p in g['polys'] for r in p]; o = sheet(loops, y, c, thick, x=x, z=z); return g['w'] * k
def poles(xs, z0, z1, y): [tube([(x + .03 * i, z0), (x - .02 * i, z1)], .06, '#B98544', y) for i, x in enumerate(xs)]
# ---------------------------------------------------------------- the town
def far():
    cur[0] = 'far'; pal = ['#2F78D6', '#3C8AE4', '#2467C4', '#4C9BF0'] if not NIGHT else ['#2A1D5E', '#33246E', '#241852', '#3B2B7C']; x = -W * .62; i = 0; random.seed(21)
    while x < W * .62:
        w = random.uniform(1.1, 2.3); h = random.uniform(1.9, 3.6) + (.7 if i % 5 == 2 else 0); c = pal[i % 4]; y = 7.4 + (i % 3) * .5; ws = [('rect', a, b, .2, .3) for a in [.24 + .44 * k for k in range(int((w - .3) / .44))] for b in [.5 + .62 * q for q in range(int((h - .7) / .62))] if random.random() < .7]
        holes = [R(x + a, b, p, q) for _, a, b, p, q in ws]; sheet([R(x, -1, w, h + 1)] + holes, y, c, .04); sheet([R(x + .05, -1, w - .1, h + .9)], y + .12, darker(pal[2], .82), .02); sheet([R(x - .05, h - .02, w + .1, .09)], y - .05, darker(c, 1.12), .1)
        if NIGHT: [sheet([R(x + a - .02, b - .02, p + .04, q + .04)], y + .08, '#FFB95C', .01, glow=1.5) for _, a, b, p, q in ws if random.random() < .38]
        if i % 3 == 1: spin([(0, 0), (.24, 0), (.24, .4), (.12, .5), (0, .5)], x + w * .5, y + .3, h + .1, c, 20)
        if i % 4 == 0: aerial(x + w * .3, y, h, .8)
        x += w * random.uniform(.86, 1.02); i += 1
def mid_wide():
    cur[0] = 'mid'; P = dict(m='#D92F6E', y='#FFB612', g='#0A8F63', o='#FF6A13', p='#4B1F7A', w='#FFF3DC', b='#1547C0', r='#E5331F', t='#F58AA8')
    house(-13.4, 3.0, 2.5, 1.2, P['g'], P['w'], [('rect', .4, 1.2, .5, .7), ('rect', 1.35, 1.2, .5, .7), ('rect', 2.2, 1.2, .5, .7), ('rect', .4, .1, .5, .7), ('rect', 1.35, .1, .5, .7)]); tank(-12.4, 1.8, 2.7, '#1C1C24'); aerial(-11.2, 1.6, 2.6)
    house(-10.6, 2.7, 1.75, .6, P['y'], P['r'], [('point', .3, .55, .5, .86), ('point', 1.1, .55, .5, .86), ('point', 1.9, .55, .5, .86)]); pot(-10.2, .7, 1.9, s=.9); pot(-8.35, .7, 1.9, '#1547C0', '#1FA36F', .8)
    house(-8.1, 3.3, 1.6, 1.4, P['m'], P['w'], [('rect', .35, .55, .52, .72), ('jaali', 1.15, .5, 1.0, .8), ('rect', 2.4, .55, .52, .72)]); pot(-7.5, 1.5, 1.74, '#FFB612', s=.8); washing(-3.6, -1.75, .95, 2.55, [('kurta', '#FFB612'), ('dupatta', '#E5331F'), ('small', '#FFFFFF')])
    house(-4.9, 2.5, 1.5, .7, P['b'], P['y'], [('arch', .3, .35, .5, .8), ('arch', 1.0, .35, .5, .8), ('arch', 1.7, .35, .5, .8)]); dish(-4.35, .8, 1.64, .85)
    house(-2.5, 2.9, 2.2, 1.5, P['o'], P['w'], [('rect', .35, 1.05, .5, .74), ('rect', 1.2, 1.05, .5, .74), ('rect', 2.05, 1.05, .5, .74), ('point', 1.1, -.3, .7, 1.0)]); house(-1.5, 1.2, 3.25, 1.9, P['w'], P['g'], [('rect', .36, 2.35, .46, .62)], cap=.12); tank(-.05, 1.9, 2.35, '#2B6FD0', .8)
    house(.3, 2.6, 1.6, .5, P['p'], P['t'], [('jaali', .25, .55, .8, .75), ('rect', 1.35, .6, .5, .66), ('rect', 2.0, .6, .42, .66)]); pot(.75, .6, 1.74, '#E5331F', '#2FAE5E'); aerial(2.4, .8, 1.7, 1.0)
    house(2.8, 3.4, 2.0, 1.3, P['r'], P['y'], [('point', .35, .75, .58, .95), ('point', 1.4, .75, .58, .95), ('point', 2.45, .75, .58, .95)]); washing(3.2, 5.7, 1.5, 2.95, [('sheet', '#FFF3DC'), ('towel', '#D92F6E'), ('kurta', '#1547C0')])
    house(6.1, 2.6, 2.7, 1.8, P['t'], P['p'], [('rect', .35, 1.55, .5, .7), ('rect', 1.1, 1.55, .5, .7), ('rect', 1.85, 1.55, .42, .7), ('rect', .35, .4, .5, .7), ('rect', 1.1, .4, .5, .7)]); tower(7.55, 2.7, 1.3, .98, 9 if NIGHT else 4, P['w'], P['m'], P['g'])
    house(8.5, 2.4, 1.85, .7, P['g'], P['y'], [('arch', .3, .6, .5, .86), ('arch', 1.0, .6, .5, .86), ('arch', 1.7, .6, .44, .86)]); tank(9.4, 1.1, 2.0, '#F2C230', .85)
    house(10.8, 3.2, 2.3, 1.3, P['y'], P['b'], [('rect', .4, 1.15, .5, .72), ('rect', 1.3, 1.15, .5, .72), ('rect', 2.2, 1.15, .5, .72)]); dish(11.6, 1.4, 2.44, 1.1); pot(12.4, 1.3, 2.44)
    bulbs((-10.4, .4, 2.6), (-5.0, .5, 2.4), .35, 16); bulbs((-5.0, .5, 2.4), (.4, .3, 2.5), .4, 16); bulbs((.4, .3, 2.5), (8.6, .4, 2.75), .5, 22)
def near_wide():
    cur[0] = 'near'; y = -3.2; c, t = '#241052', '#FFB612'; holes = []; s = .62
    for i in range(-11, 12):
        for j in range(2): x = i * 1.3; z = .36
    sheet([R(-15, -1.5, 30, 2.55)], y, c, .3); sheet([R(-15, 1.03, 30, .13)], y - .14, t, .62)
    spool(.55, y - .05, 1.16, 1); pot(7.7, y - .1, 1.16, '#E5331F', '#0FA36F', 1.15); pot(8.5, y + .02, 1.16, '#F58AA8', '#0A8F63', .85)
    if NIGHT: bulbs((-15, y + .1, 2.9), (-4.8, y + .1, 1.95), .3, 20); bulbs((3.4, y + .1, 1.95), (15, y + .1, 3.0), .3, 22)
def spool(x, y, z, s=1):
    a = '#C98A3C'; o = []; ax = lambda prof, c, dx: o.append(spin(prof, 0, 0, 0, c, 40)) or o[-1]
    parts = [([(0, -.42), (.42, -.42), (.44, -.4), (.44, -.36), (.42, -.34), (0, -.34)], '#E5331F'), ([(0, .34), (.42, .34), (.44, .36), (.44, .4), (.42, .42), (0, .42)], '#E5331F'), ([(.24, -.34), (.3, -.3), (.34, -.12), (.35, 0), (.34, .12), (.3, .3), (.24, .34)], '#FFF6E5'), ([(0, -.95), (.045, -.95), (.06, -.8), (.05, -.42)], a), ([(.05, .42), (.06, .8), (.045, .95), (0, .95)], a)]
    for pr, c in parts: q = spin([(r * s, h * s) for r, h in pr], x, y, z + .44 * s, c, 48); q.rotation_euler = (0, math.pi / 2, math.radians(-14))
def scaffold(x0, x1, z1, y, rows, ups=5):
    for i in range(ups): x = x0 + (x1 - x0) * i / (ups - 1); tube([(x + .04 * (-1) ** i, -.5), (x - .03 * (-1) ** i, z1 + .12 * (i % 3))], .055, '#C08A45', y)
    for z in rows: tube([(x0 - .25, z + .02), (x1 + .25, z - .03)], .045, '#A8743A', y - .1)
    tube([(x0, rows[0]), (x0 + (x1 - x0) * .5, rows[-1])], .035, '#A8743A', y + .1); tube([(x1, rows[0]), (x0 + (x1 - x0) * .5, rows[-1])], .035, '#A8743A', y + .1)
def sign_wide():
    cur[0] = 'sign'; y = 4.0; cap = 1.5 if NIGHT else 2.0; g = cap * .05; z0 = 2.75 if NIGHT else 2.42; T = ['SEE YOU', 'AT FOUR.'] if NIGHT else ['THE FOUR', "O'CLOCK", 'CAN.']; n = len(T)
    for i, t in enumerate(T): w = sign(t, -9.55, z0 + (n - 1 - i) * (cap + g), cap, y)
    rows = [z0 + k * (cap + g) - g / 2 + .1 for k in range(n)] + [z0 + n * (cap + g) - .5]; scaffold(-9.2, -5.5, rows[2 if n > 2 else 1], y + .38, rows[:2]); scaffold(-5.0, -2.6 if NIGHT else -.9, rows[-1], y + .38, rows[1:] if n > 2 else rows)
    if NIGHT: bulbs((-9.8, y - .5, z0 + 2 * (cap + g)), (-1.9, y - .5, z0 + 2 * (cap + g)), .14, 20)
def light():
    s = bpy.data.lights.new('Sun', 'SUN'); o = bpy.data.objects.new('Sun', s); sc.collection.objects.link(o); s.angle = math.radians(2.2); d = Vector((.62, .86, -.56)) if not NIGHT else Vector((-.5, .7, -.7)); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if NIGHT: s.energy = .42; s.color = (.55, .6, 1); world((.22, .18, .55), .5); area((-5.2, -1.2, 1.2), (-5, 4.0, 6), 8, 900, (1, .8, .52), size_y=.8); area((5, -3, 1.5), (6, 3, 4), 6, 120, (1, .6, .5), size_y=.6)
    else: s.energy = 4.1; s.color = (1, .93, .8); world((.5, .72, 1), .82)
if TALL: exec(open(STUDIO + '/roof_tall.py').read())
else: far(); sign_wide(); mid_wide(); near_wide()
light(); K = 60; cam = camera((0, -K, H / 2), (0, 0, H / 2), 36 * K / W); cam.data.sensor_fit = 'HORIZONTAL'; cam.data.clip_end = 300
px = (100 if not TALL else 130) * (.5 if PRE else 1); gpu(sc, 24 if PRE else 80, int(W * px), int(H * px), True); tag = ('night' if NIGHT else 'day') + ('-tall' if TALL else '')
if not PRE: bpy.ops.wm.save_as_mainfile(filepath=f'{STUDIO}/roof-{tag}.blend', compress=True)
if PRE and not ONLY: ONLY = ['all']
for n in ONLY or list(LAY):
    for k, c in LAY.items():
        for o in c.all_objects: o.visible_camera = n in (k, 'all')
    shot(f'{STUDIO}/check/roof-{tag}-{n}.png' if PRE else f'{STUDIO}/render/roof-{tag}-{n}.png')
