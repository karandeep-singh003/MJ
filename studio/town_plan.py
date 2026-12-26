# Where everything stands. Runs inside town.py
P = dict(m='#D92F6E', y='#FFB612', g='#0A8F63', o='#FF6A13', p='#4B1F7A', w='#FFF3DC', b='#1547C0', r='#E5331F', t='#F58AA8', s='#3FB6C8'); W2 = '#FFF3DC'
face('big', [(-70, -30, 0), (70, -30, 0), (70, 90, 0), (-70, 90, 0)], '#7A5A6E')
# ---- our own roof, in front
box(-34, -3.35, 0, 34, -3.0, 4.52, '#2B1260', 0, 'big'); box(-34, -3.52, 4.5, 34, -2.86, 4.62, P['y'], .025, 'big'); pass
spool(.35, -3.2, 4.62, .62); INFO['spool'] = [.35, -3.2, 5.12]; pot(4.75, -3.2, 4.62, P['r'], '#0FA36F', .95, 14); pot(5.35, -3.16, 4.62, P['t'], '#0A8F63', .7); pot(-6.0, -3.2, 4.62, P['b'], '#1FA36F', .8); INFO['stand'] = [3.35, -3.2, 4.62]
# ---- row A
house(-13.2, 0, 3.0, 3.6, 5.1, P['g'], W2, [('rect', 3), ('rect', 3)], shut=W2); tank(-12.2, 2.3, 5.1, '#1C1C24', .9); aerial(-10.8, 2.6, 5.1)
house(-10.1, 0, 2.7, 3.6, 4.55, P['y'], P['r'], [('point', 3), ('rect', 3)], para='post'); pot(-9.6, .5, 4.55, s=.8); pot(-7.9, .5, 4.55, P['b'], '#1FA36F', .8)
house(-7.3, 0, 3.0, 3.6, 4.6, P['m'], W2, [('mix', 3), ('rect', 3)], shut=W2, para='jaali'); pot(-6.9, .42, 4.6, P['y'], s=.8); cot(-5.5, 1.3, 4.6, .15)
house(-4.2, 0, 2.5, 3.6, 4.4, P['b'], P['y'], [('arch', 3), ('rect', 2)], floor='#E8C9A0'); dish(-3.6, .8, 4.4, .9)
house(-1.6, 0, 2.3, 3.6, 4.7, P['o'], W2, [('rect', 2), ('arch', 2)], right=[('rect', 3), ('rect', 2)], shut='#0A8F63'); tank(-1.0, 2.9, 4.7, '#2B6FD0', .72); washing((-1.45, .7, 5.75), (.55, .7, 5.7), [('kurta', P['y']), ('towel', P['r']), ('small', '#FFFFFF')])
house(3.1, 0, 2.7, 3.4, 4.75, P['p'], P['t'], [('jaali', 2), ('rect', 2)], left=[('rect', 3), ('arch', 3)], para='jaali'); pot(3.5, .45, 4.75, P['r'], '#2FAE5E', .85); cooler(4.9, 1.6, 4.75)
house(5.9, 0, 3.3, 3.4, 5.0, P['r'], P['y'], [('point', 3), ('rect', 3)]); washing((6.1, .8, 6.05), (9.0, .8, 6.05), [('sheet', W2), ('towel', P['m']), ('kurta', P['b'])])
house(9.3, 0, 2.6, 3.4, 5.7, P['t'], P['p'], [('rect', 3), ('rect', 3)], shut=P['p']); pot(9.8, .45, 5.7)
house(12.0, 0, 3.0, 3.4, 5.0, P['g'], P['y'], [('arch', 3), ('rect', 3)], para='post'); tank(13.2, 1.4, 5.0, '#F2C230', .9)
# ---- row B
house(-15.0, 5.4, 3.4, 3.8, 6.0, P['s'], W2, [('rect', 3), ('rect', 3)], shut=P['b']); house(-11.4, 5.4, 3.2, 3.8, 5.3, P['p'], P['t'], [('arch', 3), ('rect', 3)]); hut(-10.6, 7.4, 5.3, 1.3, 1.3, 1.5, P['p'], P['t'])
house(-8.0, 5.4, 3.2, 3.8, 5.5, P['b'], P['y'], [('rect', 3), ('rect', 3)], shut=P['y']); house(-4.6, 5.4, 2.9, 3.8, 5.2, P['g'], P['y'], [('rect', 3), ('rect', 3)], shut=P['y']); hut(-4.2, 7.2, 5.2, 1.4, 1.5, 1.55, P['g'], P['y'], P['p']); tank(-2.4, 7.6, 5.2, '#2B6FD0', .8)
house(-1.5, 5.4, 2.9, 3.8, 5.5, P['s'], W2, [('rect', 3), ('arch', 3)], right=[('bal', 3), ('rect', 3)], shut=P['m'], para='jaali'); aerial(-1.0, 8.4, 5.5, 1.3); pot(.9, 5.9, 5.5, P['y'], '#0FA36F', .9); cot(-.3, 7.2, 5.5, .3, P['m'])
house(5.0, 5.0, 3.4, 4.0, 6.7, P['y'], P['b'], [('rect', 3), ('bal', 3), ('rect', 3)], left=[('bal', 3), ('rect', 3), ('rect', 3)], shut=P['b'], floor='#E8C9A0'); dish(5.7, 5.8, 6.7, 1.05); hut(6.7, 7.0, 6.7, 1.4, 1.5, 1.5, P['y'], W2, P['r'])
house(8.6, 5.0, 3.2, 4.0, 5.6, P['m'], W2, [('mix', 3), ('rect', 3)], para='post'); pot(9.1, 5.5, 5.6, P['y']); house(12.0, 5.0, 3.6, 4.0, 6.3, P['p'], P['t'], [('point', 3), ('rect', 3), ('rect', 3)]); tank(14.4, 7.6, 6.3, '#1C1C24', .9)
# ---- row C
house(-13.8, 11.2, 3.6, 4, 6.6, P['r'], W2, [('rect', 3), ('rect', 3)]); house(-10.0, 11.2, 3.4, 4, 5.9, P['g'], P['y'], [('arch', 3), ('rect', 3)]); house(-6.4, 11.2, 3.2, 4, 6.8, P['p'], P['t'], [('rect', 3), ('rect', 3)]); tank(-5.4, 13.6, 6.8, '#F2C230', .9)
house(-3.0, 11.2, 3.0, 4, 5.8, P['r'], P['y'], [('point', 3), ('rect', 3)], para='post'); house(.2, 11.0, 3.1, 4.2, 7.3, P['m'], W2, [('rect', 3), ('mix', 3), ('rect', 3)], right=[('bal', 3), ('rect', 3), ('rect', 3)], shut=W2); hut(.7, 13, 7.3, 1.4, 1.5, 1.5, P['m'], W2, P['g']); aerial(2.7, 12.2, 7.3)
house(9.6, 10.6, 3.2, 3.6, 5.6, P['o'], W2, [('arch', 3), ('rect', 3)], left=[('rect', 3), ('rect', 3)], shut=P['b'], para='jaali'); pot(10.0, 11.0, 5.6, P['b'], '#1FA36F'); cooler(11.6, 12.8, 5.6); house(13.0, 10.6, 3.4, 3.6, 6.5, P['b'], P['y'], [('rect', 3), ('rect', 3), ('rect', 3)], shut=P['y']); washing((13.3, 11.2, 7.6), (16.1, 11.2, 7.6), [('dupatta', P['r']), ('sheet', W2), ('kurta', P['t'])])
house(16.6, 9.6, 3.4, 4, 5.8, P['s'], P['r'], [('rect', 3), ('rect', 3)])
# ---- the square with the clock tower
tower(13.0, 23.0, 2.3, W2, P['m'], P['g'], 12.2)
house(1.2, 17.6, 3.4, 4, 6.9, P['o'], P['y'], [('rect', 3), ('rect', 3), ('rect', 3)], right=[('rect', 3), ('arch', 3), ('rect', 3)], shut=W2); house(-2.6, 17.6, 3.6, 4, 6.2, P['b'], W2, [('arch', 3), ('rect', 3)]); tank(3.4, 19.4, 6.9, '#1C1C24', 1)
house(17.2, 17.0, 3.4, 4, 6.6, P['t'], P['p'], [('rect', 3), ('rect', 3), ('rect', 3)], left=[('bal', 3), ('rect', 3), ('rect', 3)], shut=P['p']); house(20.8, 16.5, 3.6, 4, 5.9, P['g'], W2, [('arch', 3), ('rect', 3)]); dish(18.0, 17.8, 6.6, 1.2)
house(4.8, 24.5, 3.6, 4, 6.4, P['s'], W2, [('bal', 3), ('rect', 3), ('rect', 3)], shut=P['m']); house(8.0 + .5, 26.2, 2.4, 4, 5.9, P['y'], P['r'], [('point', 2), ('rect', 2)]); house(15.4, 26.2, 3.4, 4, 6.8, P['m'], P['y'], [('rect', 3), ('rect', 3), ('rect', 3)], shut=P['y'])
# ---- the rest of the city, simpler the further it is
random.seed(5); pal = [P[k] for k in 'mygopwbrts']
def plain(x, y, w, d, h, c, t):
    sd = Side((x, y, 0), (1, 0, 0), (0, -1, 0)); hs = []; n = max(2, int(w / .95)); st = (w - .2) / n
    for f in range(4):
        v = h - 1.15 - f * 1.4
        if v < 3: break
        for j in range(n):
            u = .1 + st * (j + .5) - .24; hs.append(RR(u, v, .48, .72)); face('pane', [sd.p(u - .02, v - .02, -.1), sd.p(u + .5, v - .02, -.1), sd.p(u + .5, v + .74, -.1), sd.p(u - .02, v + .74, -.1)], (R_(), 0, 0), 1); sbox(sd, u - .08, v + .76, 0, u + .56, v + .82, .14, t, 0)
    extr(sd, [RR(0, 0, w, h)] + hs, -.1, 0, c, 'big', dark(c, .8), outer=False); face('big', [(x + w, y, 0), (x + w, y + d, 0), (x + w, y + d, h), (x + w, y, h)], c); face('big', [(x, y + d, 0), (x, y, 0), (x, y, h), (x, y + d, h)], c); face('big', [(x, y, h - .02), (x + w, y, h - .02), (x + w, y + d, h - .02), (x, y + d, h - .02)], '#C98563'); box(x - .06, y - .06, h - .1, x + w + .06, y + .1, h + .32, t, .02, 'big'); box(x - .06, y + d - .1, h - .1, x + w + .06, y + d, h + .32, t, .02, 'big')
taken = [(-3, 9.6, 4.9), (8, 19, 0)]
for row, (y, lo, hi, x0, x1) in enumerate([(17.8, 5.6, 7.4, -20, -3), (24.5, 5.8, 8.2, -24, 4.2), (31.5, 6, 9, -28, 34), (39, 6.5, 10.5, -34, 42), (48, 7, 12, -42, 50), (59, 8, 14, -52, 62)]):
    x = x0
    while x < x1:
        w = random.uniform(2.6, 4.2); h = random.uniform(lo, hi); c = random.choice(pal); t = random.choice([W2, W2, P['y'], dark(c, .72)]); plain(x, y + random.uniform(-.5, .5), w, 3.6, h, c, t); k = R_()
        if k < .28: tank(x + w * .5, y + 1.8, h, random.choice(['#1C1C24', '#2B6FD0', '#F2C230']), 1)
        elif k < .5: aerial(x + w * .4, y + 1.2, h, 1.5)
        elif k < .7: box(x + w * .3, y + 1.4, h, x + w * .75, y + 2.8, h + 1.4, dark(c, .92), .02, 'big')
        x += w + (.12 if R_() < .8 else 1.1)
for x, y, w, h in [(-19, .5, 3.4, 5.6), (-19.5, 6, 4, 6.4), (15.4, .4, 3.6, 5.6), (19.2, 1, 3.6, 6.2), (16, 5.2, 3.6, 5.4), (20, 6, 3.6, 6.6), (-18, 11.5, 3.8, 6.2), (20.4, 10.4, 3.6, 6.4), (24.6, 17, 3.6, 7), (19.4, 25, 3.4, 7.2), (23.2, 25.4, 3.8, 6.6)]: plain(x, y, w, 3.6, h, random.choice(pal), W2)
# ---- the big sign, on the roofs of row A
SX, SY = -8.95, 3.15; cap = 1.92; g = cap * .05; Z = 5.35; letters('sign_day', ['THE FOUR', "O'CLOCK", 'CAN.'], SX, SY, Z, cap); frame(SX + .35, SX + 4.2, 4.5, Z + 3 * (cap + g), SY + .36, [Z - .02, Z + cap + g - .04, Z + 2 * (cap + g) - .04, Z + 3 * cap - .35], 5, 'small_day'); frame(SX + 4.8, SX + 8.6, 4.4, Z + 3 * (cap + g), SY + .36, [Z + cap + g - .04, Z + 2 * (cap + g) - .04, Z + 3 * cap - .35], 5, 'small_day')
INFO['sign'] = [SX, SX + 9.75, Z, Z + 3 * cap + 2 * g]; cn = 1.5; gn = cn * .05; letters('sign_night', ['SEE YOU', 'AT FOUR.'], SX, SY, Z, cn); frame(SX + .35, SX + 6.7, 4.4, Z + 2 * (cn + gn), SY + .36, [Z - .02, Z + cn + gn - .04, Z + 2 * cn - .3], 7, 'small_night'); INFO['sign_night'] = [SX, SX + 6.9, Z, Z + 2 * cn + gn]; bulbs((SX - .3, SY - .3, Z + 2 * cn + .32), (SX + 3.4, SY - .3, Z + 2 * cn + .3), .16, 13, 'small_night', 'bulbs_night'); bulbs((SX + 3.4, SY - .3, Z + 2 * cn + .3), (SX + 7.3, SY - .3, Z + 2 * cn + .32), .16, 13, 'small_night', 'bulbs_night')
# ---- strings of bulbs
bulbs((-13, .1, 6.1), (-7.4, .1, 5.7), .35, 18); bulbs((-7.4, .1, 5.7), (-1.6, .1, 5.7), .4, 18); bulbs((.6, .3, 5.8), (3.2, .3, 5.8), .22, 9); bulbs((3.2, .1, 5.8), (9.2, .1, 6.2), .45, 18); bulbs((9.2, .1, 6.4), (15, .1, 5.9), .4, 17)
[rod((*p, z0), (*p, z1), .035, '#6B4A2B', 7) for p, z0, z1 in (((1.3, 5.5), 5.5, 8.75), ((5.12, 5.12), 6.7, 8.95))]; bulbs((1.3, 5.5, 8.7), (5.12, 5.12, 8.9), .3, 12); bulbs((3.3, 14.8, 8.0), (9.8, 14.0, 6.6), .5, 20); bulbs((4.5, 18, 7.6), (11.6, 21.6, 10.2), .9, 24); bulbs((14.4, 21.6, 10.2), (17.4, 17.4, 7.4), .7, 18)
washing((1.42, 6.6, 6.9), (5.0, 6.5, 7.1), [('dupatta', P['m']), ('sheet', W2), ('kurta', P['o'])], .22, 0) if False else None
# ---- a paper lantern that hangs from a kite thread (its middle is the origin)
n = 8; pr = [(.095, -.2), (.15, -.17), (.185, -.08), (.195, .02), (.18, .1), (.14, .18), (.1, .2)]
for i in range(len(pr) - 1):
    for s_ in range(n):
        a, b = 2 * math.pi * s_ / n, 2 * math.pi * (s_ + 1) / n; mid = (a + b) / 2; (r0, h0), (r1, h1) = pr[i], pr[i + 1]; v = lambda r, h, q: (r * math.cos(q), r * math.sin(q), h); k = .9
        face('lantern', [v(r0, h0, a), v(r0 * k, h0, mid), v(r1 * k, h1, mid), v(r1, h1, a)], '#FFB24A'); face('lantern', [v(r0 * k, h0, mid), v(r0, h0, b), v(r1, h1, b), v(r1 * k, h1, mid)], '#FFB24A')
for z, r in ((-.21, .1), (.205, .105)): lathe2([(r * .86, -.022), (r + .014, -.022), (r + .014, .022), (r * .86, .022)], 0, 0, z, '#C8102E', 16, 'lantern')
[rod((.1 * math.cos(a), .1 * math.sin(a), .22), (0, 0, .36), .004, '#2A0F3D', 4, 'lantern') for a in (0, 2.09, 4.19)]; [rod((.03 * math.cos(a), .03 * math.sin(a), -.22), (.05 * math.cos(a), .05 * math.sin(a), -.36), .008, '#C8102E', 4, 'lantern') for a in (0, 1.26, 2.51, 3.77, 5.03)]
