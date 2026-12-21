"""Hands with real fingers: a fused, smoothed mesh per hand and a three-bone chain for every finger and thumb.

build_hands(prefix, rig, nodes, mat, length, style) adds finger bones to the rig and two skinned hand meshes, and
returns the bend axes that pose_hand needs. pose_hand(ch, side, curl, thumb, spread) bends a hand:
0 open, about 0.3 relaxed, 0.5 cradling, 0.8 gripping.

The hand is built in a canonical frame for the left hand (wrist at the origin, fingers down -Z, palm facing -X,
thumb forward on -Y), mirrored in x for the right, then turned onto the rig's hand bone.
"""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from lib import link, principled

FINGERS = ("index", "middle", "ring", "pinky")
JOINT_DEG = (62, 80, 55)          # MCP, PIP, DIP bend at curl 1
THUMB_DEG = (20, 35, 50)
SPREAD_DEG = (6, 1, 3, 7)         # sideways splay at spread 1
SPLAY = 0.45                      # how much the fingers fan out from the knuckles
SEG = (0.46, 0.30, 0.24)          # phalanx lengths as a share of the finger
REST_BEND = (7, 9, 6)             # a little natural curl built into the shape, degrees per joint

STYLES = {
    "adult": dict(knuck_y=(-0.155, -0.052, 0.052, 0.148), knuck_z=(-0.43, -0.45, -0.435, -0.40),
                  flen=(0.36, 0.4, 0.38, 0.29), fr=(0.052, 0.055, 0.052, 0.045), palm=(0.085, 0.205, 0.24),
                  thumb=[(-0.02, -0.1, -0.06), (-0.065, -0.2, -0.2), (-0.09, -0.255, -0.3), (-0.105, -0.285, -0.385)],
                  thumb_r=(0.07, 0.06, 0.054, 0.046), nails=True),
    "baby": dict(knuck_y=(-0.16, -0.055, 0.055, 0.15), knuck_z=(-0.47, -0.49, -0.475, -0.445),
                 flen=(0.29, 0.32, 0.30, 0.24), fr=(0.062, 0.065, 0.062, 0.055), palm=(0.115, 0.23, 0.27),
                 thumb=[(-0.025, -0.11, -0.07), (-0.07, -0.21, -0.2), (-0.09, -0.255, -0.29), (-0.1, -0.28, -0.36)],
                 thumb_r=(0.085, 0.075, 0.07, 0.062), nails=False),
}


def _finger_points(st, i):
    """Joint positions (canonical, hand-length units) and radii for finger i."""
    k = Vector((0.012, st["knuck_y"][i], st["knuck_z"][i]))
    d0 = Vector((0, st["knuck_y"][i] * SPLAY, -1)).normalized()
    palm = Vector((-1, 0, 0))
    pts, dirs, a = [k], [], 0.0
    for j in range(3):
        a += math.radians(REST_BEND[j])
        d = d0 * math.cos(a) + palm * math.sin(a)
        dirs.append(d)
        pts.append(pts[-1] + d * st["flen"][i] * SEG[j])
    fr = st["fr"][i]
    return pts, [fr * 1.1, fr, fr * 0.92, fr * 0.82], dirs, a


def _chains_mesh(name, chains):
    """Skin-modifier tubes for a list of (points, radii) chains; returns an evaluated mesh datablock."""
    verts, edges, radii, roots = [], [], [], []
    for pts, rs in chains:
        base = len(verts)
        roots.append(base)
        verts += [tuple(p) for p in pts]
        radii += rs
        edges += [(base + j, base + j + 1) for j in range(len(pts) - 1)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, edges, [])
    ob = link(bpy.data.objects.new(name, me))
    ob.modifiers.new("skin", "SKIN").branch_smoothing = 0.5
    for i, r in enumerate(radii):
        me.skin_vertices[0].data[i].radius = (r, r)
        me.skin_vertices[0].data[i].use_root = i in roots
    ss = ob.modifiers.new("ss", "SUBSURF")
    ss.levels = 2
    dg = bpy.context.evaluated_depsgraph_get()
    out = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(me)
    return out


def _ellipsoid(bm, center, radii, rot=None):
    M = Matrix.Translation(center) @ (rot or Matrix.Identity(4)) @ Matrix.Diagonal((*radii, 1.0))
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0, matrix=M)


def _hand_mesh(name, st, L, sx, r_wrist, forearm):
    """The fused hand surface in canonical space (metres), mirrored by sx. Returns (mesh, joints).
    forearm: (points, radii) already in this hand's canonical frame: the lower forearm down to the wrist, which
    the hand mesh carries so that the wrist is one continuous surface."""
    P = lambda v: Vector((v[0] * sx, v[1], v[2])) * L
    chains, joints = [], {}
    for i, f in enumerate(FINGERS):
        pts, rs, dirs, bend = _finger_points(st, i)
        joints[f] = ([P(p) for p in pts], [r * L for r in rs], [Vector((d.x * sx, d.y, d.z)) for d in dirs], bend)
        chains.append(([P(p) for p in pts], [r * L for r in rs]))
    tp = [P(p) for p in st["thumb"]]
    joints["thumb"] = (tp, [r * L for r in st["thumb_r"]], None, 0)
    chains.append((tp, [r * L for r in st["thumb_r"]]))
    # lower forearm and wrist, slimming a little at the wrist bones before the heel of the hand
    fp, fr = forearm
    chains.append((fp + [Vector((0, 0, -0.05 * L))], fr + [r_wrist * 0.9]))
    # knuckle ridge
    ks = [joints[f][0][0] for f in FINGERS]
    chains.append((ks, [joints[f][1][0] * 1.05 for f in FINGERS]))
    me = _chains_mesh(name + "_tubes", chains)
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    pw = st["palm"]
    _ellipsoid(bm, P((0.0, 0.0, -0.23)), (pw[0] * L, pw[1] * L, pw[2] * L))
    _ellipsoid(bm, P((-0.035, -0.12, -0.16)), (0.065 * L, 0.085 * L, 0.13 * L),
               Matrix.Rotation(math.radians(25 * sx), 4, "X"))          # the thumb's pad
    _ellipsoid(bm, P((-0.015, 0.135, -0.24)), (0.055 * L, 0.06 * L, 0.15 * L))   # the heel below the little finger
    _ellipsoid(bm, P((0.0, 0.0, -0.08)), (0.075 * L, 0.15 * L, 0.1 * L))          # wrist into palm
    raw = bpy.data.meshes.new(name + "_raw")
    bm.to_mesh(raw)
    bm.free()
    ob = link(bpy.data.objects.new(name + "_raw", raw))
    rm = ob.modifiers.new("remesh", "REMESH")
    rm.mode, rm.voxel_size, rm.adaptivity = "VOXEL", L * 0.0085, 0.0
    sm = ob.modifiers.new("smooth", "LAPLACIANSMOOTH")
    sm.lambda_factor, sm.iterations, sm.use_volume_preserve = 0.8, 10, True
    dg = bpy.context.evaluated_depsgraph_get()
    out = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    out.name = name
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(raw)
    for p in out.polygons:
        p.use_smooth = True
    return out, joints


def _nails(bm, joints, sx, L):
    """Small glossy nails on the backs of the fingertips."""
    for f in FINGERS:
        pts, rs, dirs, bend = joints[f]
        d = dirs[2]
        # the back of the finger: the canonical +x, made square to the last phalanx
        back = (Vector((sx, 0, 0)) - d * Vector((sx, 0, 0)).dot(d)).normalized()
        r = rs[3]
        c = pts[3] - d * r * 0.55 + back * r * 0.5
        rot = Matrix((back, d.cross(back), d)).transposed().to_4x4()      # columns: back, side, along
        _ellipsoid(bm, c, (r * 0.28, r * 0.7, r * 0.95), rot)
    tp, tr = joints["thumb"][0], joints["thumb"][1]
    d = (tp[3] - tp[2]).normalized()
    out = (Vector((sx * 0.4, -0.9, 0.2)) - d * Vector((sx * 0.4, -0.9, 0.2)).dot(d)).normalized()
    c = tp[3] - d * tr[3] * 0.5 + out * tr[3] * 0.5
    _ellipsoid(bm, c, (tr[3] * 0.28, tr[3] * 0.72, tr[3] * 0.95), Matrix((out, d.cross(out), d)).transposed().to_4x4())


def _cuff(name, w, f, rw, rf, spec, mat):
    """A rigid band round the wrist (cuff, bracer or bangle) that also hides where the hand mesh meets the arm.
    spec: down (towards the hand) and up (towards the elbow) in metres from the wrist joint, thick, gap."""
    a = (f - w).normalized()
    span = (f - w).length
    r_at = lambda z: (rw + (rf - rw) * min(max(z / span, 0.0), 1.0)) * 1.0 + spec.get("gap", 0.001)
    lo, hi, th = -spec["down"], spec["up"], spec["thick"]
    e = min(th * 0.9, (hi - lo) * 0.2)
    zs = [lo + (hi - lo) * i / 12 for i in range(13)]
    inner = [(r_at(z), z) for z in reversed(zs)]
    outer = [(r_at(z) + th, z) for z in zs]
    bot = [(r_at(lo) + th * 0.5 - th * 0.5 * math.cos(t), lo - e * math.sin(t)) for t in
           [math.pi * k / 6 for k in range(1, 6)]]
    top = [(r_at(hi) + th * 0.5 + th * 0.5 * math.cos(t), hi + e * math.sin(t)) for t in
           [math.pi * k / 6 for k in range(1, 6)]]
    prof = inner + bot + outer + top + [inner[0]]
    from lib import lathe
    ob = lathe(name, prof, mat, seg=40, subsurf=0)
    ob.matrix_world = Matrix.Translation(w) @ Vector((0, 0, 1)).rotation_difference(a).to_matrix().to_4x4()
    return ob


def nail_color(skin_hex):
    """Nails: the skin, lighter and pinker."""
    a = [int(skin_hex[i:i + 2], 16) for i in (1, 3, 5)]
    b = (0xf2, 0xc9, 0xbd)
    return "#" + "".join(f"{int(x * 0.7 + y * 0.3):02x}" for x, y in zip(a, b))


def _seg_dist(P, a, b):
    """Distances from points P (n,3) to segment a-b."""
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)


def build_hands(prefix, rig, nodes, mat, length, style="adult", skin_hex="#e3a986", cuff=None):
    """Add both hands to a character. nodes: the body graph ({name: (x, y, z, r)}) with <s>_elbow, <s>_fore,
    <s>_wrist and <s>_palm. The hand mesh starts inside the body's forearm and comes out at the wrist; cuff
    (a _cuff spec with "mat") puts a band over that join; without one it reads as a wrist crease.
    Returns {bone: (curl_axis, spread_axis)} in each bone's local space, and the hand objects."""
    st = STYLES[style]
    axes, objs = {}, []
    nail_mat = principled(prefix + "nail", nail_color(skin_hex), rough=0.45, sss=0.3) if st["nails"] else None
    for s, sx in (("L", 1), ("R", -1)):
        w = Vector(nodes[f"{s}_wrist"][:3])
        d = (Vector(nodes[f"{s}_palm"][:3]) - w).normalized()
        q = Vector((0, 0, -1)).rotation_difference(d)
        M = Matrix.Translation(w) @ q.to_matrix().to_4x4()
        R3 = q.to_matrix()
        Mi = M.inverted()
        fo, rf = Vector(nodes[f"{s}_fore"][:3]), nodes[f"{s}_fore"][3]
        el = Vector(nodes[f"{s}_elbow"][:3])
        rw = nodes[f"{s}_wrist"][3]
        start = fo + (w - fo) * 0.45                   # well inside the body's forearm
        forearm = ([Mi @ start, Mi @ w], [(rf * 0.55 + rw * 0.45) * 0.84, rw * 0.88])
        me, joints = _hand_mesh(f"{prefix}{s}_hand", st, length, sx, nodes[f"{s}_wrist"][3], forearm)
        if st["nails"]:
            bm = bmesh.new()
            bm.from_mesh(me)
            nb = bmesh.new()
            _nails(nb, joints, sx, length)
            for fc in nb.faces:
                fc.smooth = True
            tmp = bpy.data.meshes.new("tmpnails")
            nb.to_mesh(tmp)
            nb.free()
            bm.from_mesh(tmp)                       # appended faces get material index 0 for now
            bpy.data.meshes.remove(tmp)
            n_hand = len(me.polygons)
            bm.to_mesh(me)
            bm.free()
        me.transform(M)
        me.materials.append(mat)
        if st["nails"]:
            me.materials.append(nail_mat)
            for p in me.polygons[n_hand:]:
                p.material_index = 1
        ob = link(bpy.data.objects.new(f"{prefix}{s}_hand", me))
        # bones: three per finger and thumb, parented to the hand bone
        chains = {f: [M @ p for p in joints[f][0]] for f in (*FINGERS, "thumb")}
        bpy.context.view_layer.objects.active = rig
        with bpy.context.temp_override(active_object=rig, object=rig, selected_objects=[rig]):
            bpy.ops.object.mode_set(mode="EDIT")
            eb_hand = rig.data.edit_bones[f"{s}_hand"]
            for f, pts in chains.items():
                parent = eb_hand
                for k in range(3):
                    eb = rig.data.edit_bones.new(f"{s}_{f}{k + 1}")
                    eb.head, eb.tail = pts[k], pts[k + 1]
                    eb.parent = parent
                    eb.use_connect = False
                    parent = eb
            bpy.ops.object.mode_set(mode="OBJECT")
        # bend axes, from the rest geometry, in each bone's local frame
        palm_dir = R3 @ Vector((-sx, 0, 0))
        thumb_to = (R3 @ Vector((-0.3 * sx, 1.0, -0.15))).normalized()
        for f, pts in chains.items():
            for k in range(3):
                name = f"{s}_{f}{k + 1}"
                bd = (pts[k + 1] - pts[k]).normalized()
                curl = bd.cross(thumb_to if f == "thumb" else palm_dir).normalized()
                if f == "thumb":
                    spread = curl
                else:
                    i = FINGERS.index(f)
                    side = R3 @ Vector((0, -1 if i < 2 else 1, 0))
                    spread = bd.cross(side).normalized()
                Bi = rig.data.bones[name].matrix_local.to_3x3().inverted()
                axes[name] = ((Bi @ curl).normalized(), (Bi @ spread).normalized())
        # weights: palm and wrist to the hand bone; each finger to its bones, blended at the joints
        segs = [(f"{s}_hand", w, chains[f][0]) for f in (*FINGERS, "thumb")]
        segs += [(f"{s}_hand", w, w + d * length * 0.3), (f"{s}_forearm", el, w)]
        for f, pts in chains.items():
            segs += [(f"{s}_{f}{k + 1}", pts[k], pts[k + 1]) for k in range(3)]
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)
        D = np.stack([_seg_dist(co, np.array(a), np.array(b)) for _, a, b in segs], axis=1)
        names = [n for n, _, _ in segs]
        groups = {}
        order = np.argsort(D, axis=1)[:, :2]
        for vi in range(len(co)):
            i0, i1 = order[vi]
            n0, n1 = names[i0], names[i1]
            d0, d1 = max(D[vi, i0], 1e-5), max(D[vi, i1], 1e-5)
            w0, w1 = d0 ** -6, d1 ** -6
            if n0 == n1:
                w0, w1 = 1.0, 0.0
            for n, wt in ((n0, w0 / (w0 + w1)), (n1, w1 / (w0 + w1))):
                if wt <= 0:
                    continue
                if n not in groups:
                    groups[n] = ob.vertex_groups.new(name=n)
                groups[n].add([vi], wt, "ADD")
        mod = ob.modifiers.new("rig", "ARMATURE")
        mod.object = rig
        ob.parent = rig
        objs.append(ob)
        if cuff:
            band = _cuff(f"{prefix}{s}_cuff", w, fo, rw, rf, cuff, cuff["mat"])
            from lib import attach
            attach(band, rig, f"{s}_forearm")
            objs.append(band)
    return axes, objs


def pose_hand(ch, s, curl=0.3, thumb=None, spread=0.0, fingers=None):
    """Bend one hand. curl: 0 open .. 1 fist; thumb defaults to a little less; fingers: per-finger curls."""
    rig, axes = ch["rig"], ch.get("hand_axes")
    if not axes:
        return
    th = curl * 0.7 if thumb is None else thumb
    for i, f in enumerate(FINGERS):
        c = curl if fingers is None else fingers[i]
        for k in range(3):
            name = f"{s}_{f}{k + 1}"
            ca, sa = axes[name]
            qq = Quaternion(ca, math.radians(JOINT_DEG[k] * c))
            if k == 0 and spread:
                qq = Quaternion(sa, math.radians(SPREAD_DEG[i] * spread)) @ qq
            pb = rig.pose.bones[name]
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = qq
    for k in range(3):
        name = f"{s}_thumb{k + 1}"
        pb = rig.pose.bones[name]
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion(axes[name][0], math.radians(THUMB_DEG[k] * th))
