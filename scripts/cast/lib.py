"""Shared building blocks for the 3D cast: meshes, materials, faces, bodies, rigs.

Conventions: metres, Z up, characters face -Y, so a character's left is +X.
"""
import bpy, bmesh, math, os, struct
import numpy as np
from mathutils import Vector, Matrix

scene = bpy.context.scene


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global scene
    scene = bpy.context.scene
    return scene


def link(ob, coll=None):
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def lin(h):
    """sRGB hex to linear RGBA."""
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ---------------------------------------------------------------- materials
def principled(name, color, rough=0.5, metal=0.0, sss=0.0, sss_radius=(1.0, 0.35, 0.2), spec=0.5,
               coat=0.0, sheen=0.0, emission=None):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color) if isinstance(color, str) else color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Subsurface Weight"].default_value = sss
    b.inputs["Subsurface Radius"].default_value = sss_radius
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Sheen Weight"].default_value = sheen
    if emission:
        b.inputs["Emission Color"].default_value = lin(emission[0])
        b.inputs["Emission Strength"].default_value = emission[1]
    return m


def skin_mat(name, color, blush="#d9786a"):
    """Stylised skin: subsurface, soft sheen, a little colour variation."""
    m = principled(name, color, rough=0.5, sss=0.12, sss_radius=(1.0, 0.4, 0.25), spec=0.4, sheen=0.1)
    nt = m.node_tree
    if "blush" in nt.nodes:
        return m
    b = nt.nodes["Principled BSDF"]
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.name = "blush"
    noise.inputs["Scale"].default_value = 3.5
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = lin(color)
    mix.inputs[7].default_value = lin(blush)
    ramp = nt.nodes.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = 0.45, 0.75
    ramp.inputs["To Max"].default_value = 0.35
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Value"])
    nt.links.new(ramp.outputs[0], mix.inputs[0])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def paint_skin(m, F):
    """Paint lips, cheek blush and a soft shade round the eyes into a skin material, from the head's 'facep'
    attribute (each vertex's place on the unit sphere before shaping). Parts without the attribute read
    (0, 0, 0), far from every mark, and are untouched."""
    nt = m.node_tree
    if "paint" in nt.nodes:
        return m
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    sock = b.inputs["Base Color"]
    if sock.is_linked:
        src = sock.links[0].from_socket
    else:
        rgb = N.new("ShaderNodeRGB")
        rgb.outputs[0].default_value = sock.default_value
        src = rgb.outputs[0]
    at = N.new("ShaderNodeAttribute")
    at.name, at.attribute_name = "paint", "facep"
    P = at.outputs["Vector"]

    def ellipse(c, r, power=1.0):
        """exp(-|(P - c) / r|^2), raised to power (higher: a crisper edge)."""
        d = N.new("ShaderNodeVectorMath"); d.operation = "SUBTRACT"
        L.new(P, d.inputs[0]); d.inputs[1].default_value = c
        s = N.new("ShaderNodeVectorMath"); s.operation = "DIVIDE"
        L.new(d.outputs[0], s.inputs[0]); s.inputs[1].default_value = r
        dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
        L.new(s.outputs[0], dot.inputs[0]); L.new(s.outputs[0], dot.inputs[1])
        pw = N.new("ShaderNodeMath"); pw.operation = "POWER"
        L.new(dot.outputs["Value"], pw.inputs[0]); pw.inputs[1].default_value = power
        e = N.new("ShaderNodeMath"); e.operation = "MULTIPLY"
        L.new(pw.outputs[0], e.inputs[0]); e.inputs[1].default_value = -1.0
        x = N.new("ShaderNodeMath"); x.operation = "EXPONENT"
        L.new(e.outputs[0], x.inputs[0])
        return x.outputs[0]

    def add(a, b2, op="MAXIMUM"):
        n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = True
        L.new(a, n.inputs[0]); L.new(b2, n.inputs[1])
        return n.outputs[0]
    mz, mw = F.mouth_z / F.height, F.mouth_w / F.width
    lips = add(ellipse((0, -0.95, mz + 0.04), (mw * 0.95, 0.12, 0.045), 2.0),
               ellipse((0, -0.94, mz - 0.055), (mw * 0.85, 0.12, 0.055), 2.0))
    blush = add(ellipse((0.5, -0.76, -0.22), (0.24, 0.4, 0.2)), ellipse((-0.5, -0.76, -0.22), (0.24, 0.4, 0.2)), "ADD")
    ez = F.eye_z / F.height
    shade = add(ellipse((F.eye_x, -0.86, ez + 0.05), (0.2, 0.3, 0.16)),
                ellipse((-F.eye_x, -0.86, ez + 0.05), (0.2, 0.3, 0.16)), "ADD")
    lip, blush_c = F.lip, F.blush

    class _Sep:
        outputs = [lips, blush, shade]
    sep = _Sep

    def mix(a, col, fac, blend="MIX", k=1.0):
        mx = N.new("ShaderNodeMix")
        mx.data_type, mx.blend_type = "RGBA", blend
        mul = N.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        mul.inputs[1].default_value = k
        L.new(fac, mul.inputs[0])
        L.new(mul.outputs[0], mx.inputs[0])
        L.new(a, mx.inputs[6])
        mx.inputs[7].default_value = lin(col) if isinstance(col, str) else col
        return mx.outputs[2]
    c = mix(src, blush_c, sep.outputs[1], k=0.5)
    c = mix(c, "#7a5a58", sep.outputs[2], "MULTIPLY", k=0.4)       # soft shade round the eyes
    c = mix(c, lip, sep.outputs[0], k=1.0)
    L.new(c, sock)
    # lips a touch glossier
    r = N.new("ShaderNodeMapRange")
    r.inputs["To Min"].default_value = b.inputs["Roughness"].default_value
    r.inputs["To Max"].default_value = 0.3
    L.new(sep.outputs[0], r.inputs["Value"])
    L.new(r.outputs[0], b.inputs["Roughness"])
    return m


def eye_mat(name, iris="#6b4a2b", iris_edge="#2a1a10"):
    """Sclera, iris, pupil by angle from the eye's local -Y axis (the gaze)."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.08
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Subsurface Weight"].default_value = 0.1
    tc = N.new("ShaderNodeTexCoord")
    nrm = N.new("ShaderNodeVectorMath")
    nrm.operation = "NORMALIZE"
    L.new(tc.outputs["Object"], nrm.inputs[0])
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(nrm.outputs[0], sep.inputs[0])
    neg = N.new("ShaderNodeMath")
    neg.operation = "MULTIPLY"
    neg.inputs[1].default_value = -1
    L.new(sep.outputs[1], neg.inputs[0])
    ramp = N.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.interpolation = "EASE"
    stops = [(0.0, "#e9e2d8"), (0.62, "#f3efe8"), (0.775, "#efe8de"), (0.795, iris_edge), (0.815, iris),
             (0.93, iris), (0.945, "#0b0806"), (1.0, "#050403")]
    cr.elements[0].position, cr.elements[0].color = stops[0][0], lin(stops[0][1])
    cr.elements[1].position, cr.elements[1].color = stops[-1][0], lin(stops[-1][1])
    for pos, col in stops[1:-1]:
        e = cr.elements.new(pos)
        e.color = lin(col)
    L.new(neg.outputs[0], ramp.inputs[0])
    # radial streaks in the iris
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 40
    L.new(tc.outputs["Object"], noise.inputs["Vector"])
    mix = N.new("ShaderNodeMix")
    mix.data_type, mix.blend_type = "RGBA", "OVERLAY"
    mix.inputs[0].default_value = 0.35
    L.new(ramp.outputs[0], mix.inputs[6])
    L.new(noise.outputs["Color"], mix.inputs[7])
    L.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def hair_mat(name, color, tip=None):
    m = principled(name, color, rough=0.38, spec=0.5, sheen=0.08)
    return m


# ---------------------------------------------------------------- mesh helpers
def quad_sphere(cuts=12):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    for v in bm.verts:
        v.co = v.co.normalized()
    return bm


def mesh_from_bm(name, bm, mat=None, smooth_shade=True, subsurf=2):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth_shade:
        for p in me.polygons:
            p.use_smooth = True
    ob = link(bpy.data.objects.new(name, me))
    if mat:
        me.materials.append(mat)
    if subsurf:
        mod = ob.modifiers.new("subsurf", "SUBSURF")
        mod.levels, mod.render_levels = subsurf, subsurf
    return ob


def blob(name, center, size, mat, cuts=6, deform=None, subsurf=2):
    """A smooth ellipsoid; deform(p) may reshape the unit sphere point p before scaling."""
    bm = quad_sphere(cuts)
    for v in bm.verts:
        p = v.co.copy()
        if deform:
            p = deform(p)
        v.co = Vector((center[0] + p.x * size[0], center[1] + p.y * size[1], center[2] + p.z * size[2]))
    return mesh_from_bm(name, bm, mat, subsurf=subsurf)


def bump(p, c, r, amt):
    """Gaussian push along the surface normal of the unit sphere."""
    d = (p - Vector(c)).length
    return amt * math.exp(-(d / r) ** 2)


def ell(p, c, rx, rz, amt):
    """Like bump, but elliptical: rx across the face, rz up it (depth uses the smaller)."""
    ry = min(rx, rz)
    return amt * math.exp(-(((p.x - c[0]) / rx) ** 2 + ((p.y - c[1]) / ry) ** 2 + ((p.z - c[2]) / rz) ** 2))


def shell(name, src_bm_fn, keep, thickness, offset, mat, subsurf=2, taper=0):
    """Copy of a surface (from src_bm_fn()), keeping faces whose centre passes keep(c),
    pushed out by `offset` and given `thickness` with a solidify modifier."""
    bm = src_bm_fn()
    bm.normal_update()
    drop = [f for f in bm.faces if not keep(f.calc_center_median())]
    bmesh.ops.delete(bm, geom=drop, context="FACES")
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bm.normal_update()
    # distance from the open edge in edge hops, so the shell tapers to nothing at its border
    hops = {v: 0 for v in bm.verts if v.is_boundary}
    frontier = list(hops)
    while frontier:
        nxt = []
        for v in frontier:
            for e in v.link_edges:
                o = e.other_vert(v)
                if o not in hops:
                    hops[o] = hops[v] + 1
                    nxt.append(o)
        frontier = nxt
    weight = {v: smooth(hops.get(v, 9) / taper) if taper else 1.0 for v in bm.verts}
    for v in bm.verts:
        v.co += v.normal * offset * (0.25 + 0.75 * weight[v])
    wlist = [weight[v] for v in bm.verts]
    ob = mesh_from_bm(name, bm, mat, subsurf=0)
    vg = ob.vertex_groups.new(name="taper")
    for i, w in enumerate(wlist):
        vg.add([i], max(0.05, w), "REPLACE")
    sol = ob.modifiers.new("solidify", "SOLIDIFY")
    sol.thickness, sol.offset = thickness, 1.0
    sol.vertex_group, sol.thickness_vertex_group = "taper", 0.05
    if subsurf:
        s = ob.modifiers.new("subsurf", "SUBSURF")
        s.levels = s.render_levels = subsurf
    return ob


def lathe(name, prof, mat, seg=48, subsurf=1, wobble=None, arc=None, center=(0, 0), thickness=0.0):
    """Surface of revolution about a vertical axis at `center` from (r, z) points.
    wobble(angle, z) -> radius factor. arc=(a0, a1) in degrees makes an open drape."""
    bm = bmesh.new()
    rings = []
    closed = arc is None
    n = seg if closed else seg + 1
    for r, z in prof:
        ring = []
        for j in range(n):
            if closed:
                a = 2 * math.pi * j / seg
            else:
                a = math.radians(arc[0] + (arc[1] - arc[0]) * j / seg)
            rr = r * (wobble(a, z) if wobble else 1.0)
            ring.append(bm.verts.new((center[0] + rr * math.cos(a), center[1] + rr * math.sin(a), z)))
        rings.append(ring)
    for A, B in zip(rings, rings[1:]):
        for j in range(seg):
            j2 = (j + 1) % n
            bm.faces.new((A[j], A[j2], B[j2], B[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_from_bm(name, bm, mat, subsurf=0)
    if thickness:
        sol = ob.modifiers.new("solidify", "SOLIDIFY")
        sol.thickness = thickness
    if subsurf:
        s = ob.modifiers.new("subsurf", "SUBSURF")
        s.levels = s.render_levels = subsurf
    return ob


def garment(name, prof, seg=72, cut=None, wobble=None, center=(0, 0)):
    """A tube of cloth from oval rings prof = [(rx, ry, z), ...] (top first).
    cut(x, y, z, angle) -> True deletes that face (arm holes, front openings)."""
    bm = bmesh.new()
    rings = []
    for rx, ry, z in prof:
        ring = []
        for j in range(seg):
            a = 2 * math.pi * j / seg
            w = wobble(a, z) if wobble else 1.0
            ring.append(bm.verts.new((center[0] + rx * w * math.cos(a), center[1] + ry * w * math.sin(a), z)))
        rings.append(ring)
    for A, B in zip(rings, rings[1:]):
        for j in range(seg):
            j2 = (j + 1) % seg
            f = bm.faces.new((A[j], A[j2], B[j2], B[j]))
    if cut:
        dead = []
        for f in bm.faces:
            c = f.calc_center_median()
            if cut(c.x - center[0], c.y - center[1], c.z, math.atan2(c.y - center[1], c.x - center[0])):
                dead.append(f)
        bmesh.ops.delete(bm, geom=dead, context="FACES")
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_from_bm(name, bm, None, subsurf=0)


def simulate_cloth(ob, pin, colliders, frames=48, mass=0.25, bend=0.4, tension=12.0, shrink=0.0,
                   thickness=0.006, quality=10):
    """Drop cloth ob under gravity onto colliders, with vertices where pin(co) is true held in place.
    Returns ob with the settled shape baked into its mesh (no cloth modifier left)."""
    scene = bpy.context.scene
    vg = ob.vertex_groups.new(name="pin")
    for v in ob.data.vertices:
        w = pin(ob.matrix_world @ v.co)
        if w:
            vg.add([v.index], float(w), "REPLACE")
    added = []
    for c in colliders:
        if not any(m.type == "COLLISION" for m in c.modifiers):
            m = c.modifiers.new("collision", "COLLISION")
            added.append((c, m))
        c.collision.thickness_outer = thickness
        c.collision.cloth_friction = 8.0
    cl = ob.modifiers.new("cloth", "CLOTH")
    s = cl.settings
    s.quality, s.mass = quality, mass
    s.tension_stiffness = s.compression_stiffness = tension
    s.shear_stiffness = tension * 0.5
    s.bending_stiffness = bend
    s.air_damping = 2.0
    s.vertex_group_mass = "pin"
    s.pin_stiffness = 2.0
    s.shrink_min = shrink
    cs = cl.collision_settings
    cs.distance_min = thickness
    cs.use_self_collision = False
    cl.point_cache.frame_start, cl.point_cache.frame_end = 1, frames
    old = scene.frame_current
    for f in range(1, frames + 1):
        scene.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.remove(cl)
    old_me = ob.data
    ob.data = me
    bpy.data.meshes.remove(old_me)
    ob.vertex_groups.clear()
    for c, m in added:
        c.modifiers.remove(m)
    scene.frame_set(old)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def live_cloth(ob, pin, colliders, start, end, mass=0.2, bend=0.25, tension=12.0, thickness=0.014, quality=12,
               hits=5, alone=False):
    """Turn a rigged garment into cloth for a shot: vertices where pin(rest_co) is true follow the rig
    (the armature modifier runs before the cloth), the rest swings and collides with the moving body.
    The sim runs as frames are rendered in order from `start`. hits: how carefully it looks for touching.
    alone: it touches only its own colliders, not everything on stage that anything collides with."""
    vg = ob.vertex_groups.get("pin") or ob.vertex_groups.new(name="pin")
    for v in ob.data.vertices:
        w = pin(v.co)
        if w:
            vg.add([v.index], float(w), "REPLACE")
    for c in colliders:
        if not any(m.type == "COLLISION" for m in c.modifiers):
            c.modifiers.new("collision", "COLLISION")
        c.collision.thickness_outer = thickness
        c.collision.cloth_friction = 5.0
    cl = ob.modifiers.new("cloth", "CLOTH")
    # cloth goes after the armature and before the solidify and subsurf
    arm_i = next((i for i, m in enumerate(ob.modifiers) if m.type == "ARMATURE"), -1)
    ob.modifiers.move(len(ob.modifiers) - 1, arm_i + 1)
    s = cl.settings
    s.quality, s.mass = quality, mass
    s.tension_stiffness = s.compression_stiffness = tension
    s.shear_stiffness = tension * 0.5
    s.bending_stiffness = bend
    s.air_damping = 1.5
    s.vertex_group_mass = "pin"
    s.pin_stiffness = 2.0
    cl.collision_settings.distance_min = thickness
    cl.collision_settings.collision_quality = hits
    cl.collision_settings.use_self_collision = False
    if alone:
        own = bpy.data.collections.new(ob.name + "_touches")
        for c in colliders:
            own.objects.link(c)
        cl.collision_settings.collection = own
    cl.point_cache.frame_start, cl.point_cache.frame_end = start, end
    return cl


def calm_cloth(ob, n, path, cut=None, sigma=2.5):
    """Replace a garment's baked cloth by a smoothed recording of it (frames 1 to n, a .pc2 file at path).
    A light cloth on a small body boils: its folds jump about from frame to frame. What is smoothed is how far each point
    has fallen from where the bones carry it, so the garment still follows every move of the body. cut: the last
    frame before the camera cuts; the two sides are kept apart, as the solver feels a jump one frame early."""
    s = bpy.context.scene
    late = [m for m in ob.modifiers if m.type in ("SOLIDIFY", "SUBSURF", "NODES")]
    was = [m.show_viewport for m in late]
    for m in late:
        m.show_viewport = False
    twin = ob.copy()                                    # the same garment, only carried by the bones
    s.collection.objects.link(twin)
    for m in [m for m in twin.modifiers if m.type != "ARMATURE"]:
        twin.modifiers.remove(m)
    count = len(ob.data.vertices)

    def points(o):
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        a = np.empty(count * 3, np.float32)
        e.vertices.foreach_get("co", a)
        return a.reshape(-1, 3)
    carried, fallen = np.empty((n, count, 3), np.float32), np.empty((n, count, 3), np.float32)
    for f in range(1, n + 1):
        s.frame_set(f)
        carried[f - 1], fallen[f - 1] = points(twin), points(ob)
    bpy.data.objects.remove(twin)
    off = fallen - carried
    for a, b in ([(0, cut), (cut, n)] if cut else [(0, n)]):
        part = off[a:b].copy()
        if b < n:
            part[-1] = part[-2]                         # already pulled towards the other side of the cut
        m = len(part)
        at = np.clip(np.arange(m)[:, None] + np.arange(-2, 3), 0, m - 1)
        part = np.stack([np.median(part[i], axis=0) for i in at])
        r = int(3 * sigma)
        w = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
        at = np.clip(np.arange(m)[:, None] + np.arange(-r, r + 1), 0, m - 1)
        off[a:b] = np.stack([np.tensordot(w / w.sum(), part[i], 1) for i in at])
    out = (carried + off).astype("<f4")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(struct.pack("<12siiffi", b"POINTCACHE2\0", 1, count, 1.0, 1.0, n))
        fh.write(out.tobytes())
    i = next(i for i, m in enumerate(ob.modifiers) if m.type == "CLOTH")
    ob.modifiers.remove(ob.modifiers[i])
    mc = ob.modifiers.new("recorded", "MESH_CACHE")
    mc.cache_format, mc.filepath, mc.frame_start, mc.interpolation = "PC2", path, 1, "NONE"
    ob.modifiers.move(len(ob.modifiers) - 1, i)
    for m, v in zip(late, was):
        m.show_viewport = v
    return fallen, out


def tube(name, pts, radii, mat, closed_caps=True, res=6, bevel_res=4):
    """Bezier tube through pts with per-point radius (for brows, strands, crest, lips)."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.resolution_u = "3D", res
    cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = 1.0, bevel_res, closed_caps
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, p, r in zip(sp.bezier_points, pts, radii):
        bp.co = p
        bp.radius = r
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = link(bpy.data.objects.new(name, cu))
    cu.materials.append(mat)
    return ob


# ---------------------------------------------------------------- faces
class Face:
    """Parameters of a stylised head. Unit: head radius R; positions relative to head centre."""

    def __init__(self, R=0.12, width=0.9, depth=1.0, height=1.06, jaw=0.24, chin=0.06, cheek=0.06,
                 brow=0.05, eye=0.22, eye_x=0.33, eye_z=0.1, eye_in=0.8, nose=(0.11, 0.14, 0.13),
                 nose_z=-0.12, nose_tip=0.0, ear=0.22, mouth_z=-0.44, mouth_w=0.26, crown=0.0,
                 skin="#e0a47e", iris="#6b4a2b", lip="#b8605a", brow_col="#2b1a12", brow_w=0.055,
                 lashes=False, lower_lip=0.0, lid_rest=0.0, bridge=0.09, alae=0.05, lips=0.055, blush="#d9786a"):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    def sculpt(self, p):
        """The features carved into the head surface (units of R, along the normal): a nose bridge that grows
        out of the brow into the nose, nostril wings, lips with a philtrum, the crease under the lower lip."""
        out = 0.0
        # (the sphere is stretched by height afterwards, so heights are divided by it here)
        nz, mz, ez = self.nose_z / self.height, self.mouth_z / self.height, self.eye_z / self.height
        mw = self.mouth_w / self.width
        if p.y > -0.3:
            return 0.0
        # bridge: from between the brows down to the tip, widening and rising toward the tip
        for k in range(7):
            t = k / 6
            z = ez - 0.04 + (nz + 0.02 - ez + 0.04) * t
            out += ell(p, (0, -0.97, z), 0.06 + 0.035 * t, 0.07, self.bridge * (0.5 + 0.8 * t))
        for sx in (-1, 1):
            out += ell(p, (sx * 0.1, -0.9, nz - 0.05), 0.07, 0.06, self.alae)           # nostril wings
            out -= ell(p, (sx * 0.05, -0.95, nz - 0.12), 0.035, 0.025, self.alae * 0.7)  # nostrils
            out -= ell(p, (sx * 0.17, -0.87, nz - 0.08), 0.04, 0.07, self.alae * 0.6)   # crease beside the wing
            out += ell(p, (sx * 0.035, -0.95, (nz + mz) / 2 - 0.01), 0.025, 0.07, self.lips * 0.25)   # philtrum
            out -= ell(p, (sx * mw * 1.08, -0.9, mz + 0.01), 0.035, 0.04, self.lips * 0.6)     # mouth corners
        # lips: a bow-shaped upper lip and a fuller lower one, both as wide as the mouth
        out += ell(p, (0, -0.95, mz + 0.05), mw * 0.85, 0.045, self.lips)
        out += ell(p, (0, -0.94, mz - 0.065), mw * 0.75, 0.055, self.lips * 1.25)
        out -= ell(p, (0, -0.95, mz - 0.003), mw * 0.95, 0.012, self.lips * 0.5)       # the parting line
        out -= ell(p, (0, -0.92, mz - 0.15), mw * 0.8, 0.05, self.lips * 0.25)          # under the lower lip
        return out

    def paint(self, p):
        """Colour masks on the head surface: (lips, cheek blush, shade round the eyes), each 0..1."""
        mz, mw = self.mouth_z / self.height, self.mouth_w / self.width
        lip = min(1.0, 1.6 * max(ell(p, (0, -0.95, mz + 0.045), mw * 0.9, 0.05, 1.0),
                                 ell(p, (0, -0.94, mz - 0.06), mw * 0.8, 0.06, 1.0)) ** 2)
        blush = sum(math.exp(-((p - Vector((sx * 0.5, -0.76, -0.22))).length / 0.24) ** 2) for sx in (-1, 1))
        shade = sum(math.exp(-((p - Vector((sx * self.eye_x, -0.86, self.eye_z + 0.06))).length / 0.2) ** 2)
                    for sx in (-1, 1))
        return (min(lip, 1.0), min(blush, 1.0), min(shade, 1.0))

    def shape(self, p):
        """Deform a unit-sphere point into the head shape (in units of R, before scaling by R)."""
        x, y, z = p
        # lower face: narrower toward the chin, chin pushed forward and down
        t = smooth((0.15 - z) / 1.15)
        x *= 1 - self.jaw * t ** 1.4
        front = smooth(-y)
        y -= self.chin * t ** 2 * front
        z -= 0.08 * t ** 2 * front
        # back of the skull fuller, crown higher
        if y > 0:
            y *= 1 + 0.06 * smooth(z + 0.3)
        z *= 1 + self.crown * smooth(z)
        q = Vector((x * self.width, y * self.depth, z * self.height))
        n = q.normalized()
        for sx in (-1, 1):
            # eye sockets in, cheeks out, brow ridge out
            q -= n * bump(p, (sx * self.eye_x, -0.86, self.eye_z), 0.26, 0.10)
            q += n * bump(p, (sx * 0.48, -0.72, -0.28), 0.32, self.cheek)
            q += n * bump(p, (sx * self.eye_x * 0.9, -0.8, self.eye_z + 0.27), 0.2, self.brow)
        # a forward muzzle and chin give the profile a face rather than a ball
        q += n * bump(p, (0, -0.9, -0.42), 0.34, 0.07)
        q += n * bump(p, (0, -0.75, -0.78), 0.25, 0.05)
        q += n * self.sculpt(p)
        return q


def build_head(prefix, F, mats, center=(0, 0, 0)):
    """Head, nose, ears, eyes with lids, brows and a mouth. Returns dict of objects.
    Every part is placed relative to `center` (the head centre)."""
    R = F.R
    cx, cy, cz = center
    skin = mats["skin"]

    def head_bm(paint=False):
        bm = quad_sphere(46)
        # each vertex remembers where it sat on the unit sphere; the skin shader paints lips, blush and the
        # shade round the eyes from that, smoothly, whatever the mesh density
        lay = bm.verts.layers.float_vector.new("facep") if paint else None
        for v in bm.verts:
            p = v.co.copy()
            q = F.shape(p)
            if lay:
                v[lay] = p
            v.co = Vector((cx + q.x * R, cy + q.y * R, cz + q.z * R))
        return bm

    parts = {"head_bm": head_bm}
    parts["head"] = mesh_from_bm(prefix + "head", head_bm(paint=True), skin)
    paint_skin(skin, F)

    # nose: a soft wedge with a rounded tip
    nw, nl, nh = F.nose

    def nose_deform(p):
        x, y, z = p
        y = y * (1.0 - 0.35 * smooth(z))          # narrower bridge
        z = z * (1 + 0.6 * smooth(-y))            # taller at the front
        return Vector((x * (1 - 0.3 * smooth(z)), y, z))

    front_y = cy - F.depth * R * 0.97
    parts["nose"] = blob(prefix + "nose", (cx, front_y - nl * R * 0.35, cz + F.nose_z * R),
                         (nw * R, nl * R, nh * R), skin, 5, nose_deform)
    # ears
    for sx, s in ((1, "L"), (-1, "R")):
        parts["ear" + s] = blob(prefix + "ear" + s, (cx + sx * F.width * R * 0.98, cy + 0.05 * R, cz - 0.02 * R),
                                (0.06 * R, F.ear * R * 0.55, F.ear * R), skin, 4,
                                lambda p: Vector((p.x, p.y, p.z - 0.15 * p.y)))

    # eyes: sphere + upper and lower lid shells that rotate to blink
    er = F.eye * R
    eye_m = eye_mat(prefix + "eye", F.iris)
    for sx, s in ((1, "L"), (-1, "R")):
        ec = Vector((cx + sx * F.eye_x * F.width * R, cy - F.depth * R * F.eye_in, cz + F.eye_z * R))
        eye = blob(prefix + "eye" + s, (0, 0, 0), (er, er, er), eye_m, 6)
        eye.location = ec
        for lid, sign in (("up", 1), ("lo", -1)):
            bm = quad_sphere(8)
            gone = [v for v in bm.verts if v.co.z * sign < -0.05]
            bmesh.ops.delete(bm, geom=gone, context="VERTS")
            for v in bm.verts:
                v.co = v.co * er * 1.07
            ob = mesh_from_bm(prefix + "lid" + s + lid, bm, skin, subsurf=2)
            sol = ob.modifiers.new("solidify", "SOLIDIFY")
            sol.thickness = er * 0.12
            ob.modifiers.move(1, 0)
            ob.location = ec
            parts["lid" + s + lid] = ob
            if lid == "up" and F.lashes:
                # a dark lash line along the rim of the upper lid, flicking out at the outer corner
                rr = er * 1.13
                pts = []
                for i in range(7):
                    a = math.radians(205 + 130 * i / 6)
                    out = smooth((i - 3.5) / 2.5) if sx * math.cos(a) > 0 else 0.0
                    pts.append((rr * math.cos(a) * (1 + 0.1 * out), rr * math.sin(a), -0.004 * R + 0.06 * R * out))
                lash = tube(prefix + "lash" + s, pts, [0.5, 0.8, 1, 1, 1, 0.9, 0.6],
                            principled(prefix + "lashmat", "#120c09", rough=0.5))
                lash.data.bevel_depth = er * 0.07
                lash.parent = ob
        parts["eye" + s] = eye
    # brows and mouth are drawn on the skin: points found by casting rays at the head from the front
    hit = surface_caster(parts["head"])
    brow_m = principled(prefix + "browmat", F.brow_col, rough=0.6)
    for sx, s in ((1, "L"), (-1, "R")):
        ex = cx + sx * F.eye_x * F.width * R
        bz = cz + F.eye_z * R + er * 1.65
        pts = [hit(ex - sx * er * 0.95, bz - er * 0.12, er * 0.3), hit(ex, bz + er * 0.12, er * 0.3),
               hit(ex + sx * er * 1.05, bz - er * 0.02, er * 0.3)]
        w = F.brow_w * R
        parts["brow" + s] = tube(prefix + "brow" + s, pts, [w * 0.8, w, w * 0.45], brow_m)
    mz = cz + F.mouth_z * R
    w = F.mouth_w * R
    lips = principled(prefix + "lip", F.lip, rough=0.4, sss=0.2)
    parts["mouth"] = tube(prefix + "mouth", [hit(cx - w, mz + 0.03 * R, 0.003), hit(cx - w * 0.5, mz - 0.01 * R, 0.003),
                                             hit(cx, mz - 0.025 * R, 0.003), hit(cx + w * 0.5, mz - 0.01 * R, 0.003),
                                             hit(cx + w, mz + 0.03 * R, 0.003)],
                          [0.02 * R, 0.028 * R, 0.03 * R, 0.028 * R, 0.02 * R],
                          principled(prefix + "mouthline", "#6e2f2c", rough=0.5))
    if F.lower_lip:
        p = Vector(hit(cx, mz - 0.075 * R, 0.0))
        parts["lowerlip"] = blob(prefix + "lowerlip", tuple(p + Vector((0, 0.018 * R, 0))),
                                 (w * 0.55, F.lower_lip * R, 0.05 * R), lips, 4,
                                 lambda q: Vector((q.x, q.y, q.z - 0.25 * q.x * q.x)))
    return parts


def surface_caster(ob):
    """Returns hit(x, z, lift): the point on ob's front surface at (x, z), lifted along the normal."""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    tree = BVHTree.FromObject(ob, dg)

    def hit(x, z, lift=0.0):
        loc, nrm, _, _ = tree.ray_cast(Vector((x, -5.0, z)), Vector((0, 1, 0)))
        if loc is None:
            return (x, 0.0, z)
        return tuple(loc + nrm * lift)
    return hit


def on_head(F, center, d, lift=0.0):
    """Point on the head surface in direction d (unit-sphere coords, before shaping), lifted outward."""
    p = Vector(d).normalized()
    q = F.shape(p)
    n = q.normalized()
    return Vector(center) + q * F.R + n * lift


def slerp_dirs(ds, u):
    """Piecewise-linear interpolation through direction vectors, normalised (u in 0..1)."""
    k = len(ds) - 1
    i = min(int(u * k), k - 1)
    f = u * k - i
    return (Vector(ds[i]).normalized().lerp(Vector(ds[i + 1]).normalized(), f)).normalized()


def lock(name, F, center, path, mat, width, lift, n=8, taper=(0.6, 1.0, 0.35), extra=None):
    """A sculpted hair lock: a tube following directions `path` over the scalp, half sunk into
    the hair mass so that together the locks read as grooved clumps.
    extra: list of absolute points appended after the scalp path (for hanging ends)."""
    pts = [on_head(F, center, slerp_dirs(path, i / (n - 1)), lift) for i in range(n)]
    pts += [Vector(p) for p in (extra or [])]
    m = len(pts)
    radii = []
    for i in range(m):
        u = i / (m - 1)
        a, b, c = taper
        radii.append(a + (b - a) * smooth(u / 0.3) if u < 0.3 else b + (c - b) * smooth((u - 0.3) / 0.7))
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.resolution_u = "3D", 8
    cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = width, 3, True
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(m - 1)
    for bp, p, r in zip(sp.bezier_points, pts, radii):
        bp.co = p
        bp.radius = r
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = link(bpy.data.objects.new(name, cu))
    cu.materials.append(mat)
    return ob


def join(objs, name):
    """Convert curves to meshes and join into one object."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    meshes = []
    for ob in objs:
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        me.transform(ob.matrix_world)
        meshes.append((me, ob.active_material if ob.material_slots else None))
    bm = bmesh.new()
    mats = []
    for me, mat in meshes:
        if mat not in mats:
            mats.append(mat)
        mi = mats.index(mat)
        for p in me.polygons:
            p.material_index = mi
        bm.from_mesh(me)
    out = bpy.data.meshes.new(name)
    bm.to_mesh(out)
    bm.free()
    for m in mats:
        out.materials.append(m)
    for p in out.polygons:
        p.use_smooth = True
    for ob in objs:
        bpy.data.objects.remove(ob)
    return link(bpy.data.objects.new(name, out))


def hair_cap(prefix, parts, F, center, mat, keep, offset=0.012, thickness=0.02, curls=0.0, seed=0, taper=4):
    """A hair shell over the head, keeping the part where keep(x, y, z) is true (unit-head coords).
    curls > 0 adds lumpy displacement for curly hair."""
    R = F.R
    c = Vector(center)

    def k(cen):
        p = (cen - c) / R
        return keep(p.x, p.y, p.z)
    ob = shell(prefix + "hair", parts["head_bm"], k, thickness, offset, mat, subsurf=2, taper=taper)
    if curls:
        tex = bpy.data.textures.new(prefix + "curls", "VORONOI")
        tex.noise_scale = 0.018
        d = ob.modifiers.new("curls", "DISPLACE")
        d.texture, d.strength, d.mid_level = tex, curls, 0.0
        ob.modifiers.move(len(ob.modifiers) - 1, 1)
    return ob


# ---------------------------------------------------------------- bodies
class Body:
    """A body from a node graph: nodes {name: (x, y, z, radius)}, edges [(a, b)].
    Built with the skin modifier, smoothed and baked to a plain mesh."""

    def __init__(self, nodes, edges, root="pelvis"):
        self.nodes, self.edges, self.root = nodes, edges, root

    def mirror(self):
        """Add R_ copies of every L_ node and edge."""
        for n, v in list(self.nodes.items()):
            if n.startswith("L_"):
                self.nodes["R_" + n[2:]] = (-v[0], v[1], v[2], v[3])
        for a, b in list(self.edges):
            if a.startswith("L_") or b.startswith("L_"):
                self.edges.append(tuple("R_" + x[2:] if x.startswith("L_") else x for x in (a, b)))
        return self

    def build(self, name, mat_for, mats):
        """mat_for(a, b, t) -> material key for a point at fraction t along edge a-b;
        faces take the material of their nearest edge."""
        used = {n for e in self.edges for n in e}
        names = [n for n in self.nodes if n in used]      # rig-only nodes (e.g. the palm) are not skinned
        idx = {n: i for i, n in enumerate(names)}
        me = bpy.data.meshes.new(name + "_skel")
        me.from_pydata([self.nodes[n][:3] for n in names], [(idx[a], idx[b]) for a, b in self.edges], [])
        ob = link(bpy.data.objects.new(name + "_skel", me))
        sk = ob.modifiers.new("skin", "SKIN")
        sk.branch_smoothing = 0.6
        for i, n in enumerate(names):
            r = self.nodes[n][3]
            me.skin_vertices[0].data[i].radius = (r, r)
            me.skin_vertices[0].data[i].use_root = n == self.root
        ss = ob.modifiers.new("subsurf", "SUBSURF")
        ss.levels = ss.render_levels = 2
        dg = bpy.context.evaluated_depsgraph_get()
        baked = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        bpy.data.objects.remove(ob)
        if getattr(self, "shape", None):
            for v in baked.vertices:
                v.co = self.shape(v.co.copy())
        body = link(bpy.data.objects.new(name, baked))
        segs = [(Vector(self.nodes[a][:3]), Vector(self.nodes[b][:3]), a, b) for a, b in self.edges]
        keys = []
        for p in baked.polygons:
            c = p.center
            best = min(segs, key=lambda s: seg_dist(c, s[0], s[1])[0] - 0.5 * max(self.nodes[s[2]][3], self.nodes[s[3]][3]))
            t = seg_dist(c, best[0], best[1])[1]
            k = mat_for(best[2], best[3], t)
            if getattr(self, "mat_pos", None):
                k = self.mat_pos(c, k)
            if k not in keys:
                keys.append(k)
                baked.materials.append(mats[k])
            p.material_index = keys.index(k)
            p.use_smooth = True
        return body


def seg_dist(p, a, b):
    ab = b - a
    t = clamp((p - a).dot(ab) / max(ab.length_squared, 1e-9))
    return (p - (a + ab * t)).length, t


def build_rig(name, body_nodes, bones):
    """bones: [(bone, head_node_or_xyz, tail_node_or_xyz, parent)]. Returns the armature object."""
    def P(v):
        return Vector(body_nodes[v][:3]) if isinstance(v, str) else Vector(v)
    arm_d = bpy.data.armatures.new(name + "_rig")
    arm = link(bpy.data.objects.new(name + "_rig", arm_d))
    bpy.context.view_layer.objects.active = arm
    with bpy.context.temp_override(active_object=arm, object=arm, selected_objects=[arm]):
        bpy.ops.object.mode_set(mode="EDIT")
        for b, h, t, parent in bones:
            eb = arm_d.edit_bones.new(b)
            eb.head, eb.tail = P(h), P(t)
            if parent:
                eb.parent = arm_d.edit_bones[parent]
                eb.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")
    arm.show_in_front = True
    return arm


def skin_to_rig(ob, arm, only=None, falloff=4.0):
    """Weight every vertex to its two nearest bones (inverse distance), then add an armature modifier.
    only: limit to these bone names (e.g. clothing that should follow the pelvis and legs)."""
    bones = [(b.name, b.head_local.copy(), b.tail_local.copy()) for b in arm.data.bones
             if (only is None or b.name in only) and not b.name.startswith("ctl")]
    groups = {n: ob.vertex_groups.new(name=n) for n, _, _ in bones}
    mw = ob.matrix_world
    for v in ob.data.vertices:
        p = mw @ v.co
        ds = sorted(((seg_dist(p, h, t)[0], n) for n, h, t in bones))[:2]
        w = [1 / max(d, 1e-4) ** falloff for d, _ in ds]
        s = sum(w)
        for (d, n), wi in zip(ds, w):
            groups[n].add([v.index], wi / s, "REPLACE")
    mod = ob.modifiers.new("rig", "ARMATURE")
    mod.object = arm
    ob.modifiers.move(len(ob.modifiers) - 1, 0)
    return ob


def attach(ob, arm, bone):
    """Parent ob rigidly to a bone, keeping its world placement."""
    mw = ob.matrix_world.copy()
    ob.parent, ob.parent_type, ob.parent_bone = arm, "BONE", bone
    bpy.context.view_layer.update()
    ob.matrix_world = mw


def set_lids(parts, s, open_up=0.0, open_lo=0.0, tilt=0.0):
    """open_*: 0 = resting open, 1 = closed. tilt rotates both lids (sad/angry slant)."""
    up, lo = parts["lid" + s + "up"], parts["lid" + s + "lo"]
    up.rotation_euler = (math.radians(-27 + 88 * open_up), math.radians(tilt), 0)
    lo.rotation_euler = (math.radians(48 - 52 * open_lo), math.radians(tilt * 0.5), 0)
