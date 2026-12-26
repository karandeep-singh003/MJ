# Quick looks at the town from the page's own camera path.  Views come from studio/town/views.txt: "day 0 1905 970" per line
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
sc = bpy.context.scene; KEYS = json.load(open(ROOT + '/src/town-path.json'))
def path(which, t, asp=1.96, foot=.115):  # the first (day) or last (night) picture is fitted to the screen; the same sums are in src/town.js
    K = [list(k) for k in KEYS[which]]; k = K[0 if which == 'day' else -1]; tall = asp < 1; d = max(19, 2 * (10.7 if tall else 19.3) / asp); k[1] = -4.05 if tall else 0; k[2] = 3 - d; k[6] = 1 - foot - 1.38 / (.5 * (-3.35 - k[2])); i = max(0, min(len(K) - 2, max([n for n, k in enumerate(K) if k[0] <= t] or [0]))); a, b = K[i], K[i + 1]; u = max(0, min(1, (t - a[0]) / (b[0] - a[0]))); m = lambda n: (K[n + 1][0] - K[n - 1][0]) if 0 < n < len(K) - 1 else 1; out = []
    for j in range(1, 7):  # smooth curve through the keys
        s = lambda n: 0 if n in (0, len(K) - 1) else (K[n + 1][j] - K[n - 1][j]) / (K[n + 1][0] - K[n - 1][0]); h = b[0] - a[0]; u2, u3 = u * u, u * u * u; out.append((2 * u3 - 3 * u2 + 1) * a[j] + (u3 - 2 * u2 + u) * h * s(i) + (-2 * u3 + 3 * u2) * b[j] + (u3 - u2) * h * s(i + 1))
    return out
def aim(which, t, w, h):
    x, y, z, yaw, pitch, hz = path(which, t, w / h, (.155 if w < h else .115) if which == 'day' else .13); c = bpy.data.cameras.get('Fly') or bpy.data.cameras.new('Fly'); o = bpy.data.objects.get('Fly') or bpy.data.objects.new('Fly', c)
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    c.sensor_fit = 'VERTICAL'; c.angle_y = 2 * math.atan(.25); c.shift_y = (hz - .5); c.clip_end = 300; o.location = (x, y, z); o.rotation_euler = (math.pi / 2 + math.radians(pitch), 0, math.radians(yaw)); sc.camera = o; sc.render.resolution_x, sc.render.resolution_y = w, h
def daylight(night):
    for o in [o for o in sc.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    s = bpy.data.lights.new('Sun', 'SUN'); o = bpy.data.objects.new('Sun', s); sc.collection.objects.link(o); s.angle = math.radians(1.2); d = Vector((.62, .86, -.62)) if not night else Vector((-.5, .7, -.7)); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); s.energy, s.color = (.42, (.55, .6, 1)) if night else (4.1, (1, .93, .8)); world((.24, .2, .58) if night else (.5, .72, 1), .72 if night else .82)
    bpy.data.materials['pane'].node_tree.nodes['lit'].inputs[1].default_value = .34 if night else 2
    for n, v in (('sign_day', not night), ('sign_night', night), ('small_day', not night), ('small_night', night)): bpy.data.objects[n].hide_render = not v
    if night:
        area((-5.4, 1.35, 5.0), (-5.4, 3.1, 6.9), 6.6, 190, (1, .8, .52), size_y=.3); I = json.load(open(STUDIO + '/town/info.json')); cx, cy, cz, cs = I['clock']; area((cx, cy - 2.2, cz - 1.9), (cx, cy, cz + .2), 1.6, 90, (1, .86, .62)); area((cx - 3.9, cy + 1.6, cz - 1.9), (cx - 1.5, cy + 1.6, cz + .2), 1.6, 60, (1, .86, .62))
        for i, p in enumerate(I['bulbs'] + I['bulbs_night']):
            if i % 2 == 0: l = bpy.data.lights.new('Bulb', 'POINT'); l.energy = 9; l.color = (1, .72, .36); l.shadow_soft_size = .08; q = bpy.data.objects.new('Bulb', l); q.location = p; sc.collection.objects.link(q)
if __name__ == '__main__':
    for L in open(STUDIO + '/town/views.txt').read().split('\n'):
        if not L.strip(): continue
        w, t, x, y = L.split(); daylight(w == 'night'); gpu(sc, 20, int(int(x) * .5), int(int(y) * .5), True); sc.cycles.adaptive_threshold = .1; aim(w, float(t), int(int(x) * .5), int(int(y) * .5)); shot(f'{STUDIO}/town/v-{w}-{t}-{x}.png')
