"""Low-poly mesh helpers (bmesh) for the RRG 0.5.0 « 1954 pistol » mockups.

Blender frame used by all variants: +Y = forward (barrel), +Z = up, +X = the gun's right side (detail side).
1 Blender unit = 1 game model unit (same size as the vanilla M9_Pistol.x, about 0.15 long).
Every part is one bmesh with one paint category; parts are joined into one object later.
"""
import math
import bmesh
import bpy
from mathutils import Matrix, Vector


class Part:
    def __init__(self, bm, cat, center=(0, 0, 0), axis=(0, 0, 1), name=""):
        self.bm, self.cat, self.center, self.axis, self.name = bm, cat, Vector(center), Vector(axis).normalized(), name


def _axis_matrix(axis):
    """Rotation that maps local +Z to the given axis."""
    a = Vector(axis).normalized()
    return Vector((0, 0, 1)).rotation_difference(a).to_matrix().to_4x4()


def prism(outline, x0, x1, chamfer=0.0, caps=True):
    """Extrude a 2D outline [(y, z)...] (counter-clockwise seen from +X) between x0 and x1."""
    bm = bmesh.new()
    vb = [bm.verts.new((x0, y, z)) for y, z in outline]
    vf = [bm.verts.new((x1, y, z)) for y, z in outline]
    n = len(outline)
    ff = bm.faces.new(vf)
    fb = bm.faces.new(list(reversed(vb)))
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((vb[i], vb[j], vf[j], vf[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if not caps:
        bmesh.ops.delete(bm, geom=[ff, fb], context="FACES_ONLY")
        return bm
    if chamfer > 0:
        edges = list(set(ff.edges) | set(fb.edges))
        bmesh.ops.bevel(bm, geom=edges, offset=chamfer, offset_type="OFFSET", segments=1, profile=0.5,
                        affect="EDGES", clamp_overlap=True)
    return bm


def cyl(p0, p1, r0, r1=None, seg=10, caps=(True, True)):
    """Cylinder or cone from point p0 (radius r0) to p1 (radius r1)."""
    r1 = r0 if r1 is None else r1
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    bm = bmesh.new()
    M = Matrix.Translation((p0 + p1) / 2) @ _axis_matrix(d)
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r0, radius2=r1, depth=d.length,
                          matrix=M)
    # drop unwanted caps (cap faces are the two n-gons; the one nearer p0 is cap 0)
    ax = d.normalized()
    kill = []
    for f in bm.faces:
        if len(f.verts) == seg:
            near0 = (f.calc_center_median() - p0).dot(ax) < d.length * 0.5
            if (near0 and not caps[0]) or (not near0 and not caps[1]):
                kill.append(f)
    if kill:
        bmesh.ops.delete(bm, geom=kill, context="FACES_ONLY")
    return bm


def _cap_face(bm, p, ax, seg):
    best = None
    for f in bm.faces:
        if len(f.verts) == seg:
            c = f.calc_center_median()
            if best is None or (c - p).length < (best.calc_center_median() - p).length:
                best = f
    return best


def cup(p0, p1, r, wall=0.0015, depth=None, seg=10, dish=False, cap_r=0.0, r1=None, back=True):
    """Closed cylinder p0 -> p1 whose p1 end is hollowed (a cup open toward p1).
    dish=True : the hollow is a cone (a speaker cone) and cap_r > 0 adds a dust cap bump."""
    p0, p1 = Vector(p0), Vector(p1)
    ax = (p1 - p0).normalized()
    L = (p1 - p0).length
    depth = L * 0.75 if depth is None else depth
    bm = cyl(p0, p1, r, r1, seg=seg, caps=(back, True))
    top = _cap_face(bm, p1, ax, seg)
    r = r if r1 is None else r1
    res = bmesh.ops.inset_region(bm, faces=[top], thickness=wall, depth=0.0)
    if dish:
        # cone: shrink the inner face while pushing it down
        res2 = bmesh.ops.inset_region(bm, faces=[top], thickness=(r - wall) * 0.62, depth=-depth)
        if cap_r > 0:
            bmesh.ops.inset_region(bm, faces=[top], thickness=0.0004, depth=cap_r)
    else:
        bmesh.ops.inset_region(bm, faces=[top], thickness=0.00005, depth=-depth)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def box(center, size, rot=None, chamfer=0.0):
    bm = bmesh.new()
    M = Matrix.Translation(center)
    if rot is not None:
        M = M @ rot
    M = M @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=M)
    if chamfer > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=chamfer, offset_type="OFFSET", segments=1, profile=0.5,
                        affect="EDGES", clamp_overlap=True)
    return bm


def sphere(center, r, u=8, v=4, scale=(1, 1, 1)):
    bm = bmesh.new()
    M = Matrix.Translation(center) @ Matrix.Diagonal((scale[0], scale[1], scale[2], 1.0))
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r, matrix=M)
    return bm


def tube(points, r, sides=3):
    """Thin swept tube (wire) through points, triangular section, open ends."""
    pts = [Vector(p) for p in points]
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        a = t.orthogonal().normalized()
        b = t.cross(a).normalized()
        ring = []
        for k in range(sides):
            ang = 2 * math.pi * k / sides
            ring.append(bm.verts.new(p + (a * math.cos(ang) + b * math.sin(ang)) * r))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for k in range(sides):
            k2 = (k + 1) % sides
            bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def band(center, axis, r_in, width, seg=8, thick=0.0008, scale_xy=(1.0, 1.0)):
    """A thin wrapped band (tape, rubber band) around an axis: open tube with thickness, as a short cylinder."""
    c = Vector(center); ax = Vector(axis).normalized()
    bm = cyl(c - ax * width / 2, c + ax * width / 2, r_in + thick, seg=seg, caps=(False, False))
    M = Matrix.Translation(c) @ _axis_matrix(ax) @ Matrix.Diagonal((scale_xy[0], scale_xy[1], 1.0, 1.0)) \
        @ _axis_matrix(ax).inverted() @ Matrix.Translation(-c)
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts[:])
    return bm


def transform(bm, M):
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts[:])
    return bm


def to_object(parts, name, cats):
    """Join parts into one mesh object; one material slot per category (materials named m_<cat>).
    Face int attribute 'part' = part index, used by the bake passes."""
    me = bpy.data.meshes.new(name)
    big = bmesh.new()
    lay = big.faces.layers.int.new("part")
    mats = []
    for i, p in enumerate(parts):
        if p.cat not in mats:
            mats.append(p.cat)
        tmp = bpy.data.meshes.new("tmp")
        p.bm.to_mesh(tmp)
        p.bm.free()
        nfaces_before = len(big.faces)
        big.from_mesh(tmp)
        big.faces.ensure_lookup_table()
        for f in big.faces[nfaces_before:]:
            f[lay] = i
            f.material_index = mats.index(p.cat)
        bpy.data.meshes.remove(tmp)
    big.to_mesh(me)
    big.free()
    # float copy of the part index (read by the shader Attribute node during the bake passes)
    pa = me.attributes.new("partf", "FLOAT", "FACE")
    ip = me.attributes["part"]
    pa.data.foreach_set("value", [float(d.value) for d in ip.data])
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    for c in mats:
        m = bpy.data.materials.get("m_" + c) or bpy.data.materials.new("m_" + c)
        m["cat"] = c
        m["cat_id"] = cats[c]
        ob.data.materials.append(m)
    return ob


def tri_count(ob):
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)
