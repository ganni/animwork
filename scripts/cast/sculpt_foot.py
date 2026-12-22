"""Sculpted feet in sandals, on the old foot bones. The old feet were short pegs that ended above the ground.

replace(rig, prefix, pre, style, base, mat) removes the old ones and puts in <pre>L_foot, <pre>L_sandal and the right
pair. Built once as a left foot in centimetres: the ankle joint over the origin, the ground at z = 0, toes toward -y,
the big toe on the -x side. When the foot bone is at its rest height and level, the sole is exactly on the ground.
"""
import bpy, bmesh
import numpy as np
import sculpt as S
from sculpt import ball, chain, cone, cut, ellipsoid, smin, sstep

SIZE = {"man": 1.0, "woman": 0.88}
SOLE = 0.9
# each toe: where it starts, bends and ends, and how thick it is
TOES = [((-2.5, -11.6, 2.5), (-2.4, -14.9, 2.45), (-2.1, -17.6, 2.15), 1.35),
        ((-0.3, -12.2, 2.6), (-0.1, -15.4, 2.75), (0.0, -17.7, 1.85), 0.92),
        ((1.25, -11.9, 2.5), (1.55, -14.8, 2.6), (1.65, -16.8, 1.8), 0.86),
        ((2.7, -11.3, 2.4), (3.0, -13.8, 2.4), (3.1, -15.6, 1.75), 0.82),
        ((4.0, -10.4, 2.2), (4.3, -12.6, 2.2), (4.35, -14.1, 1.7), 0.8)]


def foot(P, bone):
    d = chain(P, [(0, 0.9, 17.0), (0, 0.3, 11.0), (0, 0.7, 6.5)], [3.7, 3.25, 3.3], 1.0)
    d = smin(d, ellipsoid(P, (0, 3.3, 4.0), (3.0, 3.5, 3.4)), 1.6)                          # heel
    d = smin(d, cone(P, (-0.3, -1.0, 7.0), (-1.0, -9.6, 3.7), 2.9, 1.9), 2.0)               # the high inner side
    d = smin(d, cone(P, (1.0, 2.0, 3.6), (2.9, -9.6, 2.6), 2.5, 1.6), 2.0)                  # and the low outer one
    d = smin(d, ellipsoid(P, (0.4, -10.4, 2.6), (4.5, 3.2, 1.75)), 1.4)
    d = smin(d, ball(P, (-3.0, -0.2, 9.2), 1.05), 1.1)                                      # ankle bones
    d = smin(d, ball(P, (2.9, 0.8, 8.0), 1.0), 1.1)
    for a, b, _, _ in TOES[:4]:                                                             # tendons to the toes
        d = smin(d, chain(P, [(a[0] * 0.25, -3.0, 7.9), (a[0], a[1] + 1.0, 4.0)], [0.3, 0.3], 0), 0.9 + 0.7 * (1 - bone))
    T = np.stack([smin(chain(P, [a, b, c], [r * 1.05, r * 0.95, r * 0.9], 0.3), ball(P, c, r), 0.3) for a, b, c, r in TOES])
    d = smin(d, T.min(0), 0.55)
    return np.maximum(d, SOLE - P[:, 2])                                                    # it stands on the sandal


def sandal(P, d):
    """The sole follows the foot's outline; the straps are bands lying on the skin."""
    Q = P.copy()
    Q[:, 2] = 0
    out = smin(cone(Q, (0, 3.2, 0), (0.6, -10.8, 0), 3.3, 4.7), cone(Q, (0.6, -10.8, 0), (-0.4, -15.3, 0), 4.7, 3.5), 1.0)
    sole = np.maximum(out, np.abs(P[:, 2] - SOLE / 2) - SOLE / 2)
    x, y, z = P.T
    band = np.abs(y + 9.2 - 0.12 * x) - 0.6                                                 # over the ball of the foot
    for s in (-1, 1):                                                                       # crossed on the instep
        band = np.minimum(band, np.maximum(np.abs((y + 4.8) * 0.82 + s * x * 0.57) - 0.5, y - 1.0))
    band = np.minimum(band, np.abs(z - 10.6 + 0.12 * y) - 0.55)                             # tied round the ankle
    band = np.minimum(band, np.maximum(np.abs(y - 2.6 - 0.1 * z) - 0.5, z - 10.6))          # and down behind the heel
    straps = np.maximum(np.maximum(np.abs(d - 0.1) - 0.2, band), SOLE * 0.5 - z)
    thong = chain(P, [(-1.25, -13.4, 1.0), (-1.2, -12.6, 4.1), (-0.4, -9.0, 5.6)], [0.3, 0.3, 0.3], 0)
    return smin(np.minimum(sole, thong), straps, 0.12)


def rim(P):
    x, y, z = P.T
    mid = -1.35 + 0.17 * (z - 13.0)                         # the shin slopes back as it rises
    r = np.hypot(x / 4.3, (y - mid) / 5.3)
    d = (r - 1) * 4.8                                       # distance out from the greave, near enough
    low = 9.2 + 0.1 * (y + 1.3)                             # cut higher behind, over the heel
    band = np.maximum(np.abs(d) - 0.16, np.maximum(low - z, z - 13.6))
    roll = np.hypot(d, z - low) - 0.34
    return smin(band, roll, 0.2)


def paint(P, base):
    C = np.tile(base, (len(P), 1))

    def mix(c, k):
        nonlocal C
        k = np.clip(k, 0, 1)[:, None]
        C = C * (1 - k) + np.asarray(c) * k
    red, wet = base * np.array((1.02, 0.68, 0.62)), np.zeros(len(P))
    for a, b, c, r in TOES:
        mix(red, 0.4 * np.exp(-((P - np.array(c)) ** 2).sum(1) / (1.6 * r) ** 2))
        q = P - np.array(c)                                                                 # the nail
        n = sstep(1.0, 0.8, (q[:, 0] / (0.66 * r)) ** 2 + ((q[:, 1] + 0.35 * r) / (0.62 * r)) ** 2) * (q[:, 2] > 0.35 * r)
        mix(base * 0.35 + np.array((0.46, 0.27, 0.22)) * 0.65, 0.75 * n)
        wet = np.maximum(wet, 0.5 * n)
    mix(red, 0.35 * np.exp(-((P - np.array((0, 6.0, 3.0))) ** 2).sum(1) / 9))
    mix(np.array((0.30, 0.21, 0.14)), 0.35 * sstep(3.5, 0.9, P[:, 2]))                      # dust of the square
    return np.concatenate([C, wet[:, None]], 1)


def replace(rig, prefix, pre, style, base, mat):
    k, bone = SIZE[style], 1.0 if style == "man" else 0.3
    old = bpy.data.objects[prefix + "body"]
    slot = next(i for i, m in enumerate(old.data.materials) if "sandal" in m.name)
    leather = old.data.materials[slot]
    if old.data.users > 1:
        old.data = old.data.copy()
    bm = bmesh.new()
    bm.from_mesh(old.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == slot or f.calc_center_median().z < 0.105], context="FACES")
    bm.to_mesh(old.data)
    bm.free()
    f = lambda P: foot(P, bone).astype(np.float32)
    lo, hi = (-7.0, -21.0, -0.8), (7.5, 9.0, 16.0)
    PF, FF = S.nets(f, lo, hi, 0.2)
    PS, FS = S.nets(lambda P: sandal(P, foot(P, bone)).astype(np.float32), lo, hi, 0.16)
    parts = [("foot", PF, FF, mat, {"skin": paint(PF, base)}), ("sandal", PS, FS, leather, None)]
    bronze = next((m for m in old.data.materials if "bronze" in m.name), None)
    if bronze:                                              # the greave ends in a rolled rim round the ankle
        parts.append(("rim", *S.nets(lambda P: rim(P).astype(np.float32), (-7, -8, 6), (7, 9, 16), 0.16), bronze, None))
    for name, P, F, m, attrs in parts:
        for s, sx in (("L", 1), ("R", -1)):
            ob = S.mesh(f"{pre}{s}_{name}", P, F if sx > 0 else F[:, ::-1], m, attrs)
            a = np.array(rig.data.bones[f"{s}_foot"].head_local)
            X = P * 0.01 * k * np.array((sx, 1, 1)) + np.array((a[0], a[1], 0))
            ob.data.vertices.foreach_set("co", X.reshape(-1).astype(np.float32))
            ob.data.update()
            ob.matrix_world = old.matrix_world
            ob.parent, ob.matrix_parent_inverse = old.parent, old.matrix_parent_inverse
            ob.matrix_basis = old.matrix_basis
            w = np.round(sstep(9.5, 14.5, P[:, 2]) * 20).astype(int)                        # bends at the ankle only
            if name == "rim":
                w[:] = 20
            shin, ft = ob.vertex_groups.new(name=f"{s}_shin"), ob.vertex_groups.new(name=f"{s}_foot")
            for v in np.unique(w):
                i = np.nonzero(w == v)[0].tolist()
                shin.add(i, v / 20, "REPLACE")
                ft.add(i, 1 - v / 20, "REPLACE")
            ob.modifiers.new("rig", "ARMATURE").object = rig
    print(f"FEET {pre} {len(PF)} + {len(PS)} verts, {25.7 * k:.1f} cm long", flush=True)
