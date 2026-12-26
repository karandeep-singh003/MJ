# What the can reflects: a sky, the coloured town at the horizon and big soft paper light boxes. Day and night, 360 degrees, HDR.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
def glow(c, k): m = bpy.data.materials.new('g'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k; q = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0], q.inputs[0]); return m
def card(az, el, w, h, c, k, d=6):  # azimuth 0 = towards the viewer (-Y), degrees
    a, e = math.radians(az - 90), math.radians(el); p = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * d; sx, sy = d * math.tan(math.radians(w / 2)), d * math.tan(math.radians(h / 2)); o = obj('card', [(-sx, -sy, 0), (sx, -sy, 0), (sx, sy, 0), (-sx, sy, 0)], [(0, 1, 2, 3)], glow(c, k)); o.location = p; o.rotation_euler = (-p).to_track_quat('Z', 'Y').to_euler(); return o
def sky(top, mid, low, k):
    w = world((0, 0, 0), k); n = w.node_tree; g = n.nodes.new('ShaderNodeTexGradient'); t = n.nodes.new('ShaderNodeTexCoord'); m = n.nodes.new('ShaderNodeMapping'); r = n.nodes.new('ShaderNodeValToRGB'); m.inputs['Rotation'].default_value = (0, math.pi / 2, 0); m.inputs['Location'].default_value = (.5, 0, 0); m.inputs['Scale'].default_value = (.5, .5, .5); n.links.new(t.outputs['Generated'], m.inputs[0]); n.links.new(m.outputs[0], g.inputs[0]); n.links.new(g.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].color = (*low, 1); e[0].position = .46; e[1].color = (*top, 1); e[1].position = .95; q = e.new(.52); q.color = (*mid, 1); n.links.new(r.outputs[0], n.nodes['Background'].inputs[0])
for name in ('day', 'night'):
    sc = reset(); D = name == 'day'
    if D:
        sky((.42, .66, 1), (.8, .9, 1), (.34, .3, .36), .85); card(-62, 14, 34, 92, (1, .97, .92), 7.5); card(58, 6, 11, 96, (1, 1, 1), 5.2); card(-142, 8, 20, 100, (1, .95, .86), 5.5); card(146, 8, 16, 100, (.86, .94, 1), 4.6); card(-20, 78, 52, 52, (1, 1, 1), 5); card(-36.5, 10, 9, 110, (.02, .02, .05), 1); card(45, 6, 8, 110, (.02, .02, .05), 1)
        town = [(.75, .03, .15), (1, .46, .01), (.0, .28, .12), (1, .14, .01), (.01, .07, .52), (.9, .7, .5)]
    else:
        sky((.02, .015, .09), (.05, .03, .16), (.03, .012, .05), 1); card(-62, 10, 26, 84, (1, .76, .5), 3.4); card(58, 4, 9, 92, (.62, .56, 1), 3.0); card(-142, 6, 14, 96, (1, .6, .3), 4.2); card(146, 6, 14, 96, (.5, .5, 1), 3.4); card(-10, 74, 44, 44, (.7, .7, 1), 1.6)
        town = [(1, .5, .16), (.3, .08, .3), (1, .6, .2), (.12, .05, .3), (1, .45, .12), (.2, .08, .3)]
        for i in range(34): card(-180 + i * 10.6, 7 + 3 * math.sin(i * 1.7), 1.3, 1.3, (1, .72, .34), 40, 5.5)
    for i in range(20): card(i * 18, -4 + 2 * (i % 3), 17, 9 + 3 * (i % 4), town[i % 6], .7 if D else .5, 7)
    c = camera((0, 0, 0), (0, -1, 0)); c.data.type = 'PANO'; 
    try: c.data.panorama_type = 'EQUIRECTANGULAR'
    except Exception: c.data.cycles.panorama_type = 'EQUIRECTANGULAR'
    c.data.clip_start = .01; gpu(sc, 24, 1024, 512); sc.render.image_settings.file_format = 'HDR'; sc.view_settings.view_transform = 'Raw' if False else 'Standard'; shot(f'{ROOT}/public/models/{name}.hdr')
