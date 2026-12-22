"""Sculpted hands on the finger bones the old hands already have (hand.py), so every pose_hand() still works.

replace(rig, prefix, pre, style) swaps the mesh of <prefix>L_hand and <prefix>R_hand for a sculpted one: knuckles,
tendons, pads, nails and creases, coloured from the character's own wrist, and hides the arm's stump behind it.

Built once as a left hand, in shares of the hand's length: wrist at the origin, fingers down -z, the palm facing -x,
the thumb forward on -y; mirrored for the right.
"""
import bpy, math
import numpy as np
from mathutils import Matrix, Vector
import sculpt as S
import sculpt_foot
from sculpt import ball, chain, cone, cut, ellipsoid, smin, sstep

NAMES = ("index", "middle", "ring", "pinky", "thumb")
# radius of a finger, how strongly bones and tendons show, how full the pads are, how tapered the fingers are
STYLES = {"man": dict(r=0.047, bone=1.0, pad=1.0, tip=0.8, h=0.0062),
          "woman": dict(r=0.0435, bone=0.16, pad=0.95, tip=0.68, h=0.0062),
          "baby": dict(r=0.058, bone=0.0, pad=1.25, tip=0.74, h=0.0085)}
SIZE = {"index": 0.98, "middle": 1.0, "ring": 0.95, "pinky": 0.84, "thumb": 1.18}


def frame(a, b, out):
    """Along a finger bone, square to it towards the back of the hand, and sideways."""
    d = (b - a) / np.linalg.norm(b - a)
    o = out - d * (out @ d)
    o = o / np.linalg.norm(o)
    return d, o, np.cross(d, o)


def finger(P, J, r, st, out):
    """One finger: a tapering chain, fuller at the joints and pads, creased where it bends, with its nail."""
    R = [r * 1.06, r, r * 0.9, r * st["tip"]]
    d = chain(P, J, R, 0.012)
    b = st["bone"]
    nail = np.zeros(len(P), np.float32)
    for k in range(3):
        dr, o, s = frame(J[k], J[k + 1], out)
        ln = np.linalg.norm(J[k + 1] - J[k])
        mid = J[k] + dr * ln * (0.5 if k < 2 else 0.62) - o * R[k + 1] * 0.34
        d = smin(d, ellipsoid(P, mid, (R[k + 1] * 0.78 * st["pad"],) * 3), 0.02)            # the pads
        q = P - J[k].astype(np.float32)
        al, up, sd = q @ dr, q @ o, q @ s
        if k:
            d = smin(d, ball(P, J[k] + o * R[k] * 0.16, R[k] * (0.9 + 0.07 * b)), 0.014)    # the joint's knuckle
            near = np.exp(-((sd / R[k]) ** 2) * 0.6) * (d < 0.03)
            for z in (-0.32, 0, 0.32):                                                      # wrinkles over it
                d = d + 0.0011 * (0.4 + b) * np.exp(-((al - z * R[k]) / (0.09 * R[k])) ** 2) * sstep(0.3, 0.9, up / R[k]) * near
            d = d + 0.0035 * np.exp(-(al / (0.13 * R[k])) ** 2) * sstep(-0.2, -0.8, up / R[k]) * near      # the crease under it
        if k == 2:
            tip = ln + R[3]
            u = (al - (tip - 1.95 * R[3])) / (1.75 * R[3])                                  # 0 at the cuticle, 1 at the edge
            w = np.abs(sd) / (R[3] * 0.78)
            e = np.maximum(np.abs(u - 0.5) * 2, 0) ** 3 + w ** 3
            nail = sstep(1.0, 0.86, e) * (up > R[3] * 0.25)
            groove = np.exp(-((e - 1.06) / 0.14) ** 2) * (up > R[3] * 0.2)
            d = d + 0.0022 * groove - 0.0012 * nail
    return d, nail


def field(P, J, st, wrist):
    """Distance, nail mask, and distance to each finger, at points P (shares of the hand's length)."""
    out, b = np.array((1.0, 0, 0)), st["bone"]
    # the palm: four long bones side by side, with the ball of the thumb and the heel of the hand on them
    d = None
    for i, n in enumerate(NAMES[:4]):
        k = J[n][0]
        c = cone(P, (0.004, k[1] * 0.5, -0.05), k + np.array((-0.004, 0, 0.012)), 0.066, st["r"] * SIZE[n] * 1.2)
        d = c if d is None else smin(d, c, 0.05)
    d = smin(d, ellipsoid(P, (-0.036, -0.085, -0.185), (0.048 * st["pad"], 0.064, 0.115)), 0.05)
    d = smin(d, ellipsoid(P, (-0.030, 0.098, -0.21), (0.042 * st["pad"], 0.046, 0.14)), 0.04)
    d = cut(d, ellipsoid(P, (-0.115, 0.0, -0.29), (0.055, 0.06, 0.12)), 0.05)
    for i, n in enumerate(NAMES[:4]):
        k = J[n][0]
        d = smin(d, ball(P, k + np.array((0.012, 0, 0.004)), st["r"] * SIZE[n] * (0.92 + 0.1 * b)), 0.022)
        t = np.clip(P[:, 2] / k[2], 0, 1)                                                   # tendons fan from the wrist
        d = d - 0.0065 * b * np.exp(-((P[:, 1] - k[1] * (0.35 + 0.65 * t)) / 0.011) ** 2) * sstep(0.15, 0.5, t) \
            * sstep(1.0, 0.85, t) * (P[:, 0] > 0.02)
        if not b:
            d = d + 0.007 * np.exp(-(((P - (k + np.array((0.05, 0, 0)))) / 0.022) ** 2).sum(1))   # a baby's dimples
    # wrist and forearm: wider than deep
    (w1, r1), (w2, r2) = wrist
    for s in (-1, 1):
        y = np.array((0, 0.22 * s, 0))
        d = smin(d, chain(P, [np.array((0, 0.045 * s, -0.09)), w1 + y * r1, w2 + y * r2], [0.058, r1 * 0.9, r2 * 0.92], 0.02), 0.04)
    d = smin(d, ball(P, w1 + np.array((r1 * 0.35, r1 * 0.75, 0.03)), r1 * 0.42), 0.03) if b else d       # the wrist bone
    if not b:
        d = d + 0.012 * np.exp(-((P[:, 2] - 0.005) / 0.03) ** 2) * sstep(0.03, -0.05, P[:, 0])       # the fold at a baby's wrist, inside only
    # lines of the palm
    for A, B, C in (((-0.02, -0.17, -0.33), (-0.05, -0.02, -0.27), (-0.05, 0.02, -0.08)),
                    ((-0.05, -0.15, -0.36), (-0.06, 0.0, -0.32), (-0.05, 0.13, -0.27))):
        c = S.curve([A, B, C], 9)
        q = np.min([np.hypot(*(P[:, 1:] - p[1:]).T) for p in S.curve(c, 40)], axis=0)
        d = d + 0.0032 * np.exp(-(q / 0.006) ** 2) * (P[:, 0] < -0.02)
    D, nails = [], np.zeros(len(P), np.float32)
    for n in NAMES:
        o = out if n != "thumb" else np.array((0.5, -0.85, 0.1))
        f, nl = finger(P, J[n], st["r"] * SIZE[n], st, o)
        nails = np.maximum(nails, nl * (f < 0.02))
        D.append(f)
    fingers = np.minimum.reduce(D[:4])
    d = smin(d, fingers, 0.018)
    d = smin(d, D[4], 0.045)
    # the web between thumb and first finger
    d = smin(d, chain(P, [J["thumb"][1], (J["thumb"][1] + J["index"][0]) / 2 + np.array((0.0, 0.03, 0.05)), J["index"][0]],
                      [0.03, 0.018, 0.026]), 0.05)
    return d, nails, D


def ring_radius(W, a, b, t0, t1):
    """Mean distance of arm points W from the line a-b, for those between shares t0 and t1 of it."""
    ab = b - a
    t = (W - a) @ ab / (ab @ ab)
    m = (t > t0) & (t < t1)
    r = np.linalg.norm(W - a - t[:, None] * ab, axis=1)
    m &= r < 0.07
    return float(np.median(r[m])), m


def replace(rig, prefix, pre, style):
    st, bones = STYLES[style], rig.data.bones
    at = lambda n, tail=False: np.array(bones[n].tail_local if tail else bones[n].head_local)
    bust = bpy.data.objects[pre + "bust"]
    me = bust.data
    W = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", W)
    W = W.reshape(-1, 3)
    col = np.empty(len(me.vertices) * 4, np.float32)
    me.color_attributes["skin"].data.foreach_get("color", col)
    col = col.reshape(-1, 4)
    w, el = at("L_hand"), at("L_forearm")
    t = (W - el) @ (w - el) / ((w - el) @ (w - el))
    on = np.linalg.norm(W - el - t[:, None] * (w - el), axis=1) < 0.07
    end = min(float(t[on].max()), 1.0)                      # how far down the forearm the sculpted arm goes
    if end > 0.95:
        end, top = 0.93, 0.42
        r1, m1 = ring_radius(W, el, w, 0.86, 0.94)
        r2, _ = ring_radius(W, el, w, 0.55, 0.65)
    else:                                                   # it is cut off short: the hand brings the rest of the arm
        top = 1 - end + 0.1
        r2, m1 = ring_radius(W, el, w, end - 0.1, end - 0.02)
        r1 = 0.0225
        for s in "LR":                                      # and the bangle sits a little loose on it
            band = bpy.data.objects.get(f"{prefix}{s}_cuff")
            if band:
                band.data.transform(Matrix.Diagonal((1.1, 1.1, 0.8, 1)))
        r2 *= 1.03
    base = col[m1][:, :3].mean(0)
    # the left hand's own frame
    knuck = np.mean([at(f"L_{n}1") for n in NAMES[:4]], axis=0)
    M = {}
    for s, sx in (("L", 1), ("R", -1)):
        ws = Vector(at(f"{s}_hand"))
        d = (Vector(at(f"{s}_hand", True)) - ws).normalized()
        M[s] = Matrix.Translation(ws) @ Vector((0, 0, -1)).rotation_difference(d).to_matrix().to_4x4()
    Li = np.array(M["L"].inverted())
    loc = lambda p: Li[:3, :3] @ p + Li[:3, 3]
    J = {n: [loc(at(f"L_{n}{k}")) for k in (1, 2, 3)] + [loc(at(f"L_{n}3", True))] for n in NAMES}
    L = np.linalg.norm(J["middle"][0]) + sum(np.linalg.norm(J["middle"][k + 1] - J["middle"][k]) for k in range(3))
    L /= 0.85                                               # the bones' own unit (hand.py: knuckle 0.45 + finger 0.4)
    J = {n: [p / L for p in v] for n, v in J.items()}
    arm = (loc(el) / L)
    # (the baby's goes into his arm at a slant: nearly the same size, its end showed as a ring round the forearm)
    wrist = ((np.zeros(3), r1 * 0.99 / L), (arm * top, r2 * (0.74 if style == "baby" else 0.95) / L))
    f = lambda P: field(P, J, st, wrist)[0].astype(np.float32)
    lo = np.array((-0.36, -0.42, -1.0))
    hi = np.maximum(np.array((0.30, 0.34, 0.02)), arm * top + 0.32)
    lo = np.minimum(lo, arm * top - 0.32)
    U = L * 100                                             # the mesher works in centimetres
    P, F = S.nets(lambda p: f(p / U) * U, tuple(lo * U), tuple(hi * U), st["h"] * U)
    P = P / U
    _, nail, D = field(P, J, st, wrist)
    # colour: her own wrist's, redder on knuckles, tips and pads, paler in the palm
    C = np.tile(base, (len(P), 1))

    def mix(c, k):
        nonlocal C
        k = np.clip(k, 0, 1)[:, None]
        C = C * (1 - k) + np.asarray(c) * k
    red = base * np.array((1.02, 0.66, 0.6))
    for n in NAMES:
        for k, a in ((0, 0.35), (1, 0.4), (2, 0.3), (3, 0.5)):
            mix(red, a * np.exp(-((P - J[n][k]) ** 2).sum(1) / 0.045 ** 2))
    palm = sstep(-0.01, -0.05, P[:, 0]) * sstep(0.0, -0.08, P[:, 2])
    mix(base * np.array((1.12, 0.98, 0.94)), 0.55 * palm)
    mix(base * 0.35 + np.array((0.46, 0.27, 0.22)) * 0.65, 0.75 * nail)
    A = np.concatenate([C, 0.55 * nail[:, None]], 1)
    # weights: every point belongs to the hand and to its nearest finger, never to a neighbouring one
    near = np.argmin(np.stack(D, 1), 1)
    seg = lambda a, b: np.linalg.norm(P - (a + np.clip(((P - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)[:, None] * (b - a)), axis=1)
    k0 = J["middle"][0]
    dh = np.minimum.reduce([seg(np.zeros(3), J[n][0]) for n in NAMES[:4]] + [seg(np.zeros(3), J["thumb"][0])])
    G = {"hand": np.maximum(dh, 1e-4) ** -6, "forearm": np.maximum(seg(arm * top, arm * 0.02), 1e-4) ** -6}
    for i, n in enumerate(NAMES):
        for k in range(3):
            G[f"{n}{k + 1}"] = np.where(near == i, np.maximum(seg(J[n][k], J[n][k + 1]), 1e-4) ** -6, 0)
    tot = np.sum(list(G.values()), axis=0)
    mat = bpy.data.materials[pre + "skin"].copy()
    mat.name = pre + "handskin"
    b = next(q for q in mat.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
    b.inputs["Subsurface Scale"].default_value = 0.002 if style == "baby" else 0.0035
    for s, sx in (("L", 1), ("R", -1)):
        old = bpy.data.objects[f"{prefix}{s}_hand"]
        ob = S.mesh(f"tmp_{s}", P * L * 100, F if sx > 0 else F[:, ::-1], mat, {"skin": A})
        X = np.concatenate([P * L * np.array((sx, 1, 1)), np.ones((len(P), 1))], 1) @ np.array(M[s]).T
        ob.data.vertices.foreach_set("co", X[:, :3].reshape(-1).astype(np.float32))
        ob.data.update()
        old.data, new = ob.data, ob.data
        old.vertex_groups.clear()
        for g, v in G.items():
            vg = old.vertex_groups.new(name=f"{s}_{g}")
            q = np.round(v / tot * 200).astype(int)
            order = np.argsort(q, kind="stable")
            vals, first = np.unique(q[order], return_index=True)
            for x, idx in zip(vals, np.split(order, first[1:])):
                if x:
                    vg.add(idx.tolist(), x / 200, "REPLACE")
        bpy.data.objects.remove(ob)
        new.name = f"{pre}{s}_hand"
    # the sculpted arm stops where the hand's own forearm takes over
    # (its last points are drawn inside; none may be removed, since the hairs are pinned to them by number)
    for s in "LR":
        a, b_ = at(f"{s}_forearm"), at(f"{s}_hand")
        t = (W - a) @ (b_ - a) / ((b_ - a) @ (b_ - a))
        off = np.linalg.norm(W - a - t[:, None] * (b_ - a), axis=1)
        stop = 0.78 if style == "man" else 0.93             # (his under the bracer, which ends short of the wrist)
        i = np.nonzero((t > stop) & (t < 1.4) & (off < r1 * (1.25 if style == "baby" else 1.7)))[0]
        W[i] = a + (b_ - a) * (stop - 0.03) +(W[i] - a - t[i, None] * (b_ - a)) * 0.3
        for kb in (me.shape_keys.key_blocks if me.shape_keys else ()):
            X = np.empty(W.size, np.float32)
            kb.data.foreach_get("co", X)
            X = X.reshape(-1, 3)
            X[i] = W[i]
            kb.data.foreach_set("co", X.reshape(-1))
    me.vertices.foreach_set("co", W.reshape(-1))
    me.update()
    # what still shows of the old body (his legs, her feet) takes the same skin
    old = bpy.data.objects.get(prefix + "body")
    if old and not old.hide_render:
        n = len(old.data.vertices)
        a = old.data.color_attributes.new("skin", "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", np.tile(np.append(base, 0).astype(np.float32), n))
        X = np.empty(n * 3, np.float32)
        old.data.vertices.foreach_get("co", X)
        old.data.attributes.new("rest", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", X * 100)
        for sl in old.material_slots:
            if sl.material and sl.material.name.startswith(prefix + "skin"):
                sl.material = mat
        if style != "baby":
            sculpt_foot.replace(rig, prefix, pre, style, base, mat)
    print(f"HANDS {pre} {len(P)} verts, length {L * 100:.1f} cm, wrist {r1 * 100:.1f} cm", flush=True)
