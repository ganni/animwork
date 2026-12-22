"""Strand hair: thousands of thin curves grown from a hair or beard shell, so hair has a soft, broken edge
and catches light along its length instead of reading as moulded plastic.

grow() samples roots over the outward-facing surface of a shell (evaluated, at rest, in world space), sends
each strand along a flow field with a little gravity, winds an optional curl round it, and pulls the tips of
neighbouring strands together into clumps. The result is one hair-curves object, to be attached to the head
bone like the shell it grows from.
"""
import bpy, math, random
import numpy as np
from mathutils import Vector
from lib import link, lin


def strand_mat(name, root, tip, rough=0.55, sheen=0.3, spec=0.22):
    """Root-dark to tip-light along each strand (Hair Info intercept), with a soft sheen. Specular is kept low:
    thousands of thin cylinders all catching the sky turn dark hair silver."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Sheen Weight"].default_value = sheen
    b.inputs["Specular IOR Level"].default_value = spec
    hi = N.new("ShaderNodeHairInfo")
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = lin(root)
    ramp.color_ramp.elements[1].color = lin(tip)
    L.new(hi.outputs["Intercept"], ramp.inputs[0])
    # strand-to-strand variation so the mass is not one flat colour
    noise = N.new("ShaderNodeMath"); noise.operation = "MULTIPLY"
    L.new(hi.outputs["Random"], noise.inputs[0]); noise.inputs[1].default_value = 0.3
    mix = N.new("ShaderNodeMix"); mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    L.new(noise.outputs[0], mix.inputs[0])
    L.new(ramp.outputs[0], mix.inputs[6])
    mix.inputs[7].default_value = (0.6, 0.55, 0.5, 1)
    L.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def _surface(ob, center, outward=0.15):
    """Triangles of ob's evaluated mesh (world space) that face away from center."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    mw = ob.matrix_world
    co = np.array([tuple(mw @ v.co) for v in me.vertices])
    tris = np.array([tuple(t.vertices) for t in me.loop_triangles])
    ev.to_mesh_clear()
    a, b, c = co[tris[:, 0]], co[tris[:, 1]], co[tris[:, 2]]
    n = np.cross(b - a, c - a)
    area = np.linalg.norm(n, axis=1) * 0.5
    n /= np.maximum(np.linalg.norm(n, axis=1)[:, None], 1e-12)
    radial = (a + b + c) / 3 - np.array(center)
    radial /= np.maximum(np.linalg.norm(radial, axis=1)[:, None], 1e-12)
    keep = np.einsum("ij,ij->i", n, radial) > outward
    return a[keep], b[keep], c[keep], n[keep], area[keep]


def grow(name, shell, center, count, length, flow, mat, radius=0.0007, points=7, curl=0.0, curl_turns=1.5,
         clump=0.5, clump_size=0.012, gravity=0.3, lift=0.25, length_jitter=0.35, keep=None, outward=0.15,
         hug=None, seed=1):
    """Grow `count` strands from `shell`.
    flow(p, n) -> Vector: the combing direction at root p (world) with surface normal n.
    keep(p) -> bool: optional mask on roots (world point).
    outward: keep only faces turned at least this far away from center (-1 keeps all).
    hug: for sleek hair, keep each strand this far above its root's distance from center as it grows, re-aiming
    it along the flow at every step, so it lies on the head instead of leaving it in a straight line."""
    rng = np.random.default_rng(seed)
    a, b, c, n, area = _surface(shell, center, outward)
    if keep:
        mid = (a + b + c) / 3
        m = np.array([bool(keep(Vector(p))) for p in mid])
        a, b, c, n, area = a[m], b[m], c[m], n[m], area[m]
    idx = rng.choice(len(area), size=count, p=area / area.sum())
    u, v = rng.random(count), rng.random(count)
    flip = u + v > 1
    u[flip], v[flip] = 1 - u[flip], 1 - v[flip]
    roots = a[idx] + (b[idx] - a[idx]) * u[:, None] + (c[idx] - a[idx]) * v[:, None]
    normals = n[idx]
    # clumps: roots near one another share a tip direction and wind the same way
    k = max(1, int(count / max(4, clump_size * 2500)))
    centers = roots[rng.choice(count, size=k, replace=False)]
    d2 = ((roots[:, None, :] - centers[None, :, :]) ** 2).sum(-1)
    owner = d2.argmin(1)
    phase = rng.random(k) * 2 * math.pi
    pos = np.zeros((count, points, 3))
    for i in range(count):
        p0, nn = Vector(roots[i]), Vector(normals[i])
        d = flow(p0, nn)
        d = (d - nn * d.dot(nn)).normalized() * (1 - lift) + nn * lift
        d.normalize()
        L = length * (1 + length_jitter * (rng.random() - 0.5) * 2)
        side = d.cross(nn).normalized()
        up = side.cross(d).normalized()
        ph = phase[owner[i]] + rng.random() * 0.6
        cp = Vector(centers[owner[i]])
        p = p0.copy()
        dd = d.copy()
        C = Vector(center)
        r0 = (p0 - C).length
        for j in range(points):
            t = j / (points - 1)
            if j:
                dd = (dd + Vector((0, 0, -gravity / points))).normalized()
                p = p + dd * (L / (points - 1))
                if hug is not None:
                    radial = (p - C).normalized()
                    p = C + radial * (r0 + hug * t)
                    f = flow(p, radial)
                    f = f - radial * f.dot(radial)
                    if f.length > 1e-6:
                        dd = f.normalized()
            q = p.copy()
            if curl:
                ang = ph + curl_turns * 2 * math.pi * t
                q += (side * math.cos(ang) + up * math.sin(ang)) * curl * min(1.0, t * 3)
            if clump:
                # tips drift toward the clump's own strand
                q += (cp - p0) * clump * t * t * 0.6
            pos[i, j] = q
    hc = bpy.data.hair_curves.new(name)
    hc.add_curves([points] * count)
    hc.position_data.foreach_set("vector", pos.reshape(-1))
    rad = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    taper = np.tile(np.linspace(1.0, 0.35, points), count) * radius
    rad.data.foreach_set("value", taper)
    hc.materials.append(mat)
    ob = link(bpy.data.objects.new(name, hc))
    return ob


def _follow_group(surface, fold=0.0):
    """Geometry nodes: shift every strand by how far its anchor vertex on `surface` has moved from rest. fold: how far
    the tips drop, in metres, when the group's value node "shut" is 1 (lashes point up from an open lid, and down
    from a closed one)."""
    g = bpy.data.node_groups.new("strand_follow_" + surface.name, "GeometryNodeTree")
    g.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    g.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = g.nodes, g.links
    gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
    oi = N.new("GeometryNodeObjectInfo"); oi.transform_space = "RELATIVE"
    oi.inputs["Object"].default_value = surface
    si = N.new("GeometryNodeSampleIndex"); si.data_type, si.domain = "FLOAT_VECTOR", "POINT"
    L.new(oi.outputs["Geometry"], si.inputs["Geometry"])
    L.new(N.new("GeometryNodeInputPosition").outputs[0], si.inputs["Value"])
    anc = N.new("GeometryNodeInputNamedAttribute"); anc.data_type = "INT"
    anc.inputs["Name"].default_value = "anchor"
    L.new(anc.outputs["Attribute"], si.inputs["Index"])
    rest = N.new("GeometryNodeInputNamedAttribute"); rest.data_type = "FLOAT_VECTOR"
    rest.inputs["Name"].default_value = "rest"
    sub = N.new("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
    L.new(si.outputs[0], sub.inputs[0]); L.new(rest.outputs["Attribute"], sub.inputs[1])
    sp = N.new("GeometryNodeSetPosition")
    L.new(gi.outputs["Geometry"], sp.inputs["Geometry"])
    off = sub.outputs[0]
    if fold:
        shut = N.new("ShaderNodeValue"); shut.name = "shut"
        shut.outputs[0].default_value = 0.0
        k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"
        L.new(shut.outputs[0], k.inputs[0])
        L.new(N.new("GeometryNodeSplineParameter").outputs["Factor"], k.inputs[1])
        sc = N.new("ShaderNodeVectorMath"); sc.operation = "SCALE"
        sc.inputs[0].default_value = (0, -0.1 * fold, -fold)
        L.new(k.outputs[0], sc.inputs["Scale"])
        ad = N.new("ShaderNodeVectorMath"); ad.operation = "ADD"
        L.new(off, ad.inputs[0]); L.new(sc.outputs[0], ad.inputs[1])
        off = ad.outputs[0]
    L.new(off, sp.inputs["Offset"])
    L.new(sp.outputs[0], go.inputs[0])
    return g


def follow(ob, surface, fold=0.0):
    """Make strands `ob` (still at rest, in world space) ride on `surface` as its shape keys move it, e.g. a
    beard opening with the jaw. Each strand is pinned to the evaluated surface vertex nearest its root."""
    from mathutils.kdtree import KDTree
    dg = bpy.context.evaluated_depsgraph_get()
    ev = surface.evaluated_get(dg)
    me = ev.to_mesh()
    mw = surface.matrix_world
    pts = [mw @ v.co for v in me.vertices]
    ev.to_mesh_clear()
    kd = KDTree(len(pts))
    for i, p in enumerate(pts):
        kd.insert(p, i)
    kd.balance()
    hc = ob.data
    n = len(hc.curves)
    pos = np.zeros(len(hc.points) * 3)
    hc.position_data.foreach_get("vector", pos)
    pos = pos.reshape(-1, 3)
    first = np.array([c.first_point_index for c in hc.curves])
    anchor = np.zeros(n, dtype=np.int32)
    rest = np.zeros((n, 3))
    for i, r in enumerate(pos[first]):
        co, idx, _ = kd.find(Vector(r))
        anchor[i], rest[i] = idx, co
    a = hc.attributes.new("anchor", "INT", "CURVE"); a.data.foreach_set("value", anchor)
    r = hc.attributes.new("rest", "FLOAT_VECTOR", "CURVE"); r.data.foreach_set("vector", rest.reshape(-1))
    md = ob.modifiers.new("follow", "NODES")
    md.node_group = _follow_group(surface, fold)
    return ob


def tangent_flow(direction):
    """A flow field that combs along a fixed world direction, projected onto the surface."""
    dv = Vector(direction).normalized()
    return lambda p, n: (dv - n * dv.dot(n)) if (dv - n * dv.dot(n)).length > 1e-4 else n.orthogonal()
