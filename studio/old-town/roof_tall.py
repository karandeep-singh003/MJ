# Phone framing of the same town: narrower, letters stacked. Runs inside roof.py
P = dict(m='#D92F6E', y='#FFB612', g='#0A8F63', o='#FF6A13', p='#4B1F7A', w='#FFF3DC', b='#1547C0', r='#E5331F', t='#F58AA8'); far()
cur[0] = 'sign'; y = 4.0; T = ['SEE YOU', 'AT FOUR.'] if NIGHT else ['THE FOUR', "O'CLOCK", 'CAN.']; WW = 9.7; z = 4.5 if NIGHT else 3.0; caps = [WW / (WORDS[t]['w'] / 1000) for t in T] if NIGHT else [WW / (WORDS['THE FOUR']['w'] / 1000)] * 3; zs = []
for t, c in reversed(list(zip(T, caps))): zs.append(z); sign(t, -WW / 2 - .1, z, c, y); z += c * 1.05
scaffold(-4.4, 4.2, z - .5, y + .38, [q + .05 for q in zs], 6)
if NIGHT: bulbs((-5.6, y - .5, z + .1), (5.6, y - .5, z + .1), .25, 18)
cur[0] = 'mid'
house(-6.4, 2.6, 2.0, 1.2, P['g'], P['w'], [('rect', .5, .9, .5, .7), ('rect', 1.45, .9, .5, .7), ('rect', .5, -.1, .5, .7), ('rect', 1.45, -.1, .5, .7)]); tank(-5.0, 1.8, 2.2, '#1C1C24', .85)
house(-3.9, 2.5, 1.5, .6, P['y'], P['r'], [('point', .3, .35, .5, .86), ('point', 1.0, .35, .5, .86), ('point', 1.7, .35, .5, .86)]); pot(-3.4, .7, 1.64, s=.9)
house(-1.5, 2.7, 1.9, 1.3, P['m'], P['w'], [('rect', .3, .8, .5, .72), ('jaali', 1.0, .75, .8, .8), ('rect', 2.0, .8, .45, .72)]); washing(-1.3, 1.0, 1.4, 2.95, [('kurta', '#FFB612'), ('towel', '#1547C0'), ('small', '#FFFFFF')])
house(1.1, 2.3, 1.45, .6, P['b'], P['y'], [('arch', .3, .3, .5, .8), ('arch', .95, .3, .5, .8), ('arch', 1.6, .3, .45, .8)]); dish(1.7, .7, 1.6, .85)
house(3.2, 3.2, 1.85, 1.3, P['r'], P['y'], [('point', .3, .65, .55, .92), ('point', 1.2, .65, .55, .92)]); tower(4.15 if not NIGHT else 4.3, 2.6, 1.5, .5 if NIGHT else .72, 9 if NIGHT else 4, P['w'], P['m'], P['g'])
bulbs((-6, .4, 2.3), (-.6, .3, 2.2), .35, 15); bulbs((-.6, .3, 2.2), (6, .4, 2.3), .4, 17)
cur[0] = 'near'; y = -3.2; sheet([R(-9, -2, 18, 3.05)], y, '#241052', .3); sheet([R(-9, 1.03, 18, .13)], y - .14, '#FFB612', .62); spool(-3.9, y - .05, 1.16, .9); pot(4.1, y - .1, 1.16, '#E5331F', '#0FA36F', 1)
