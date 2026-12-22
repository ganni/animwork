"""The baby's sleeveless linen tunic, cut from his own shape: the body of sculpt_baby.py (same units: BK, BZ) let out
by a finger's width, open at the neck and arms, with a skirt to the middle of his thighs. It is bound to the bones by
the same rule as his skin, so the two move together and the skin cannot come through.
"""
import math
import numpy as np
import sculpt as S
from sculpt import chain, cone, ellipsoid, smin, sstep

BK, BZ = 0.909, 7.05
EASE, THICK = 0.7, 0.13
SHO = (11.0, 1.5, -22.8)


def units(P):
    return np.stack([np.abs(P[:, 0]) / BK, P[:, 1] / BK, (P[:, 2] - BZ) / BK], 1).astype(np.float32)


def torso(Q):
    d = cone(Q, (0, 1.6, -21.5), (9.0, 1.5, -22.6), 4.6, 3.6)
    d = smin(d, ellipsoid(Q, (0, 1.4, -30.0), (8.2, 6.8, 9.0)), 2.5)
    d = smin(d, ellipsoid(Q, (0, 0.3, -40.0), (9.7, 7.9, 8.6)), 2.5)
    d = smin(d, ellipsoid(Q, (0, 1.8, -48.5), (9.6, 7.8, 6.2)), 2.5)
    return smin(d, ellipsoid(Q, (4.6, 5.2, -50.0), (4.6, 4.4, 4.8)), 1.4)


def arm(Q):
    return chain(Q, [SHO, (12.8, 1.0, -30.0), (13.8, 0.4, -35.6), (14.6, 0.1, -41.5), (15.2, 0.0, -46.4)],
                 [3.6, 3.35, 2.9, 3.1, 2.2], 1.0)


def arm_share(P):
    """1 for the skin of his arms, 0 for his body's, even where they lie side by side."""
    Q = units(P)
    return sstep(-0.9, 0.9, torso(Q) - arm(Q)) * sstep(-21.0, -25.0, Q[:, 2] - 0.9 * (Q[:, 0] - 11.0))


def field(P):
    Q = units(P)
    x, y, z = Q.T
    d = torso(Q)
    d = smin(d, chain(Q, [(6.0, 1.5, -50.1), (6.7, 0.4, -56.5), (7.2, -0.1, -64.0)], [5.5, 5.8, 5.6], 1.2), 1.6)
    d = smin(d, cone(Q, (0, 0.9, -48.0), (0, 0.2, -64.0), 6.4, 6.0), 2.5) - EASE      # the cloth spans his legs
    a = np.arctan2(P[:, 0], -(y - 0.8))
    d = d - sstep(-34.0, -54.0, z) * (0.30 * np.sin(a * 11 + 0.8 * np.sin(a * 3)) + 0.16 * np.sin(a * 19 + 1.7))
    hem = -60.0 + 0.35 * np.sin(a * 5) - z
    neck = -ellipsoid(Q, (0, -0.6, -17.0), (7.0, 7.4, 5.2))
    hole = 0.55 - chain(Q, [(12.0, 1.5, -21.5), SHO, (12.6, 1.0, -28.0)], [3.6, 3.6, 3.35], 1.0)
    edge = np.maximum(np.maximum(hole, hem), neck)
    cloth = np.maximum(np.abs(d) - THICK, edge)
    roll = np.hypot(d, edge) - THICK * 1.9                                            # the turned hem
    return (BK * np.minimum(cloth, roll)).astype(np.float32)


# ---------------------------------------------------------------- the gown: loose linen, live cloth
# One sheet with wide sleeves past the elbow and a skirt below the knee. At rest his arms hang against his sides, where
# sleeve and body would melt together, so it is cut with the arms lifted by LIFT and folded back down with them.

LIFT, HEM, NECK = math.radians(75), -71.0, ((0, -0.6, -16.6), (6.6, 6.9, 5.0))
CUFF = 19.5                                 # how far down the arm the sleeve reaches (elbow 14.6, wrist 23.9)
_c, _s = math.cos(LIFT), math.sin(LIFT)
AXIS = np.array((4.2, -1.5, -23.6)) / np.linalg.norm((4.2, -1.5, -23.6))
AXIS = np.array((_c * AXIS[0] - _s * AXIS[2], AXIS[1], _s * AXIS[0] + _c * AXIS[2]))        # the lifted arm


def _along(Q):
    return (Q - np.array(SHO)) @ AXIS


def _sleeved(Q):
    """How much each point of the lifted gown belongs to the arm."""
    return sstep(-1.5, 4.5, _along(Q)) * sstep(-32.0, -27.0, Q[:, 2])


def gown_field(P):
    Q = units(P)
    z = Q[:, 2]
    d = torso(Q) - 0.7 - 1.2 * sstep(-24.0, -44.0, z)
    d = smin(d, cone(Q, (3.6, 1.2, -47.0), (5.4, 0.6, -75.0), 8.0, 9.4), 3.0)
    at = lambda t: tuple(np.array(SHO) + AXIS * t)
    d = smin(d, chain(Q, [at(-2.0), at(8.0), at(16.0), at(24.0)], [4.3, 4.7, 5.2, 5.7], 1.0), 2.2)
    return (BK * d).astype(np.float32)


def gown(rig, mat, h=0.85):
    """The sheet, bound to the bones it starts from; its vertex group "pin" holds it at the shoulders."""
    P, F = S.nets(gown_field, (-35, -13, -64), (35, 15, -5), h)
    Q = units(P)
    neck = np.linalg.norm((Q - np.array(NECK[0])) / np.array(NECK[1]), axis=1)
    t = _along(Q)
    keep = (Q[:, 2] > HEM) & (neck > 1) & (t < CUFF)
    F = F[keep[F].all(1)]
    # the cut edges, evened out: each point of a hem goes to the line it was cut along
    e = np.sort(np.concatenate([F[:, [i, (i + 1) % 4]] for i in range(4)]), 1)
    u, n = np.unique(e, axis=0, return_counts=True)
    rim = np.zeros(len(P), bool)
    rim[u[n == 1]] = True
    side = np.sign(P[:, 0])
    low, top, cuff = (rim & m for m in (Q[:, 2] < HEM + 3, neck < 1.3, t > CUFF - 3))
    Q[low, 2] = HEM
    Q[top] = np.array(NECK[0]) + (Q[top] - np.array(NECK[0])) / neck[top, None]
    Q[cuff] += (CUFF - t[cuff])[:, None] * AXIS
    t = _along(Q)
    arm = _sleeved(Q)
    # arms down again
    D = Q - np.array(SHO)
    down = np.stack([_c * D[:, 0] + _s * D[:, 2], D[:, 1], -_s * D[:, 0] + _c * D[:, 2]], 1) + np.array(SHO)
    R = Q * (1 - arm[:, None]) + down * arm[:, None]
    X = np.stack([R[:, 0] * side * BK, R[:, 1] * BK, R[:, 2] * BK + BZ], 1)
    used = np.unique(F)
    new = np.full(len(P), -1)
    new[used] = np.arange(len(used))
    F, X, Q, t, arm, side, neck = new[F], X[used], Q[used], t[used], arm[used], side[used], neck[used]
    ob = S.mesh("astx_gown", X.astype(np.float32), F, mat)
    W = S.to_world(X, S.AT["astx_"])
    ob.data.vertices.foreach_set("co", W.reshape(-1).astype(np.float32))
    ob.data.update()
    # which bones it starts out with
    G = {}

    def give(bone, w):
        G[bone] = G.get(bone, 0) + w
    trunk, leg = 1 - arm, sstep(-46.0, -56.0, Q[:, 2]) * (1 - arm)
    trunk = trunk - leg
    seg = []
    for b in ("pelvis", "spine", "chest"):
        a, c = np.array(rig.data.bones[b].head_local), np.array(rig.data.bones[b].tail_local)
        k = np.clip(((W - a) @ (c - a)) / ((c - a) @ (c - a)), 0, 1)
        seg.append(np.maximum(np.linalg.norm(W - a - k[:, None] * (c - a), axis=1), 1e-4) ** -4)
    for b, w in zip(("pelvis", "spine", "chest"), seg):
        give(b, trunk * w / np.sum(seg, 0))
    x = Q[:, 0] * side
    for s, sx in (("L", 1), ("R", -1)):
        on = arm * (side == sx)
        low_ = sstep(12.0, 17.5, t)
        give(f"{s}_upperarm", on * (1 - low_))
        give(f"{s}_forearm", on * low_)
        half = sstep(-5.0, 5.0, x * sx)
        shin = sstep(-60.0, -69.0, Q[:, 2])
        give(f"{s}_thigh", leg * half * (1 - shin))
        give(f"{s}_shin", leg * half * shin)
    # held at the shoulders; the rest only leans back to where the bones carry it, or it rides up when he is lifted
    G["pin"] = np.maximum.reduce([sstep(1.65, 1.25, neck), sstep(-22.0, -19.5, Q[:, 2]) * sstep(6.0, 1.0, t),
                                  0.4 * arm, 0.2 * leg, np.full(len(Q), 0.08)])
    for g, w in G.items():
        vg = ob.vertex_groups.new(name=g)
        q = np.round(np.clip(w, 0, 1) * 200).astype(int)
        for v in np.unique(q):
            if v:
                vg.add(np.nonzero(q == v)[0].tolist(), v / 200, "REPLACE")
    ob.parent = rig
    ob.modifiers.new("rig", "ARMATURE").object = rig
    # threads run round him (u) and up from the hem (v), in centimetres
    a = np.arctan2(X[:, 0], -X[:, 1])
    uv = np.stack([a * 9.0 * (1 - arm) + arm * 9.0 * np.arctan2(Q[:, 1], Q[:, 2] + 23), (Q[:, 2] - HEM) * BK + arm * 60], 1)
    lay = ob.data.uv_layers.new(name="cloth")
    vi = np.zeros(len(ob.data.loops), np.int32)
    ob.data.loops.foreach_get("vertex_index", vi)
    lay.data.foreach_set("uv", uv[vi].reshape(-1).astype(np.float32))
    so = ob.modifiers.new("solidify", "SOLIDIFY")
    so.thickness, so.offset = 0.0018, 0.0
    ss = ob.modifiers.new("subsurf", "SUBSURF")
    ss.levels = ss.render_levels = 2
    print(f"GOWN {len(X)} verts", flush=True)
    return ob


def body_field(P):
    Q = units(P)
    d = smin(torso(Q), arm(Q), 0.3)
    leg = chain(Q, [(6.0, 1.5, -50.1), (6.7, 0.4, -56.5), (7.2, -0.1, -64.0), (7.3, 1.2, -70.5), (7.25, 2.0, -78.0)],
                [5.4, 5.6, 4.2, 4.1, 2.9], 1.2)
    return (BK * smin(d, leg, 1.6)).astype(np.float32)


def dummy():
    """A plain light copy of his body for the cloth to fall on; never rendered."""
    P, F = S.nets(body_field, (-20, -13, -69), (20, 14, -5), 1.3)
    ob = S.mesh("astx_dummy", P, F)
    ob.data.vertices.foreach_set("co", S.to_world(P, S.AT["astx_"]).reshape(-1).astype(np.float32))
    ob.data.update()
    ob.hide_render = True
    return ob


def make(mat):
    P, F = S.nets(field, (-17, -13, -50), (17, 15, -5), 0.17)
    ob = S.mesh("astx_tunic", P, F, mat)
    W = S.to_world(P, S.AT["astx_"])
    ob.data.vertices.foreach_set("co", W.reshape(-1).astype(np.float32))
    ob.data.update()
    print(f"TUNIC {len(P)} verts", flush=True)
    return ob
