# Pictures of the six real kites with a see-through background, for the buttons and the loader. Run after kite.py and kite_look.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
sc = bpy.context.scene; ART = STUDIO + '/kite-art/'; os.makedirs(ART + 'icons', exist_ok=True)
for q in list(sc.objects):
    if q.name.startswith('line') or q.type == 'CAMERA': bpy.data.objects.remove(q)
nt = bpy.data.materials['tissue'].node_tree; tex = next(n for n in nt.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.colorspace_settings.name == 'sRGB')
camera((-.75, -5.2, -.35), (0, 0, -.2), 62); gpu(sc, 48, 640, 720, transparent=True); world(srgb('#DCE9F8'), .75)
for f in ('mango-chilli', 'jamun-black-salt', 'kinnow-ginger', 'kokum-lime', 'pineapple-mint', 'rose-cardamom'):
    im = bpy.data.images.load(ART + f + '.png', check_existing=True); im.reload(); tex.image = im; shot(f'{ART}icons/{f}.png')
