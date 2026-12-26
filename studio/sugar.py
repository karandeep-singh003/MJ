# One sugar cube (4 g) and half of another, to the same scale as the can. Writes public/models/sugar.glb
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
from mathutils import noise
sc = reset(); m = mat('sugar', '#FFFFFF', .6); S = 15.6 * MM / 2
def cube(name, half, seed):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2 * S); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=S * .1, segments=2, affect='EDGES'); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=8, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > S * .2], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    for v in bm.verts:
        if half and v.co.x > 0: v.co.x *= .06; v.co.x += S * .16 * noise.noise(v.co * 150 + Vector((seed, 0, 0)))
        n = v.co.normalized(); g = noise.cell(v.co * 520 + Vector((seed, 3, 1))) - .5; v.co += n * S * (.05 * g + .012 * noise.noise(v.co * 260))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); print('TRIS', name, len(me.polygons)); return o
cube('whole', False, 1); cube('half', True, 5); bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=ROOT + '/public/models/sugar.glb', export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_normals=False, export_texcoords=False)
