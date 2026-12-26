import json, os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
here = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(here + '/.glyphs.json')); gap = d['GAP'] // 2
name = lambda c: 'uni%04X' % ord(c)
order, cmap, glyphs, metrics = ['.notdef', 'space'], {32: 'space', 160: 'space'}, {'.notdef': TTGlyphPen(None).glyph(), 'space': TTGlyphPen(None).glyph()}, {'.notdef': (500, 0), 'space': (d['SPACE'], 0)}
area = lambda r: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1])) / 2
for c, v in d['g'].items():
    pen = TTGlyphPen(None); xs = []
    for poly in v['polys']:
        for i, ring in enumerate(poly):
            r = [(round(x + gap), round(y)) for x, y in ring[:-1]]; r = [p for k, p in enumerate(r) if p != r[k - 1]]
            if (area(r) > 0) == (i == 0): r = r[::-1]
            xs += [p[0] for p in r]; pen.moveTo(r[0]); [pen.lineTo(p) for p in r[1:]]; pen.closePath()
    n = name(c); order.append(n); glyphs[n] = pen.glyph(); metrics[n] = (round(v['w']) + 2 * gap, min(xs)); cmap[ord(c)] = n
    if c.isalpha(): cmap[ord(c.lower())] = n
    if c == "'": cmap[0x2019] = n; cmap[0x2018] = n
    if c == '-': cmap[0x2013] = n
fb = FontBuilder(1000, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(metrics); fb.setupHorizontalHeader(ascent=1000, descent=-160)
fb.setupNameTable({'familyName': 'MJ Block', 'styleName': 'Regular'}); fb.setupOS2(sTypoAscender=1000, sTypoDescender=-160, sTypoLineGap=0, usWinAscent=1000, usWinDescent=160, sCapHeight=1000, sxHeight=1000, usWeightClass=900); fb.setupPost()
addOpenTypeFeaturesFromString(fb.font, 'feature kern {\n' + ''.join('pos %s %s %d;\n' % (name(a), name(b), k) for a, b, k in d['pairs']) + '} kern;')
fb.font.flavor = 'woff2'; out = here + '/../public/fonts/mj-block.woff2'; fb.font.save(out); print('mj-block.woff2', os.path.getsize(out), 'bytes', len(order), 'glyphs')
