"""Chryses, realistic: sculpted with the farewell film's kit (scripts/cast/sculpt*.py), walking into the sea wind.

An old man's own proportions, not Hector's: narrow shoulders at a true height, a stooped back, thin arms, bare feet.
He wears an ankle-length linen chiton and a madder-red wool himation, over the left shoulder and under the right arm
(the red answers his band on the vase). Both are simulated while he walks, so the folds belong to the step and the
wind. Hair and beard are grown strand by strand under gravity and the same wind.

    blender -b --factory-startup -P scripts/iliad/chryses_real.py -- [--act walk|pray] [--frames 66:160] [--draft] [--look front,side]
bakes those frames of the walk into renders/cache/chryses_walk.blend and .npz (objects chrw_*, walking toward +X on
z = 0; player.py sets them to any frame) and, with --look, renders portraits of the last one into renders/iliad/shore/.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Quaternion, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "cast")]
import sculpt as S
import sculpt_hector as SH
import sculpt_dress as D
import sculpt_foot
import sculpt_hand
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep
import cast, hand, lib, mocap, shots
import ribbon_sim

P_, OLD = "chrx_", "chr_"
S.AT[P_] = (-0.015, 1.585, 1.0)
S.become(P_, lids=(0.72, 0.55), lips=0.7, iris=("#1c0f08", "#4b3320", "#3a2616", "#1a0e07"))
GROUND = -158.5
SHO, ELB, WRI = (18.0, 3.5, -20.0), (21.5, 5.0, -49.5), (23.5, 2.5, -74.0)
HIP, KNEE, ANK, TOE = (10.0, 1.5, -72.5), (11.0, 0.0, -110.3), (11.2, 3.5, -150.3), (12.0, -9.5, -155.6)
SETTLE, STEP0 = 26, 40                  # frames to come into the pose, and where the walk begins
CYCLE, STRIDE, PLANT0, HELD = 37.4, 0.870, 49, 0.54      # two steps: frames, metres; when the staff first goes down, how long it stands
AHEAD = 0.27                            # how far before his hips a foot comes down
WIND = Vector((-1.0, -0.30, 0.05))      # in his face, and a little off the sea


# ---------------------------------------------------------------- the sculpt

def head(Q, E):
    d = SH.head(Q, E)
    d = cut(d, ellipsoid(Q, (5.6, -4.6, -5.6), (1.5, 2.6, 2.4)), 1.7)                # hollow cheeks
    d = cut(d, ellipsoid(Q, (7.0, -3.0, 3.0), (1.1, 2.6, 2.6)), 1.5)                 # sunken temples
    d = smin(d, ellipsoid(Q, (4.5, -5.1, -2.0), (1.7, 1.7, 0.9), 0.5), 1.1)          # cheekbones left standing
    d = smin(d, chain(Q, [(0, -8.6, 0.4), (0, -9.35, -0.8), (0, -9.5, -1.8)], [0.5, 0.56, 0.5], 0.3), 0.7)      # a hooked bridge
    d = smin(d, chain(Q, [(0.8, -7.8, 1.9), (2.8, -7.75, 2.2), (4.9, -5.8, 1.5)], [0.6, 0.72, 0.6]), 0.9)       # the brow ridge
    d = smin(d, ellipsoid(Q, (3.2, -7.0, -1.75), (1.5, 0.8, 0.55)), 0.6)             # bags under the eyes
    d = cut(d, chain(Q, [(1.9, -8.6, -3.9), (2.9, -7.9, -5.4), (3.3, -7.2, -7.4)], [0.05, 0.06, 0.03]), 0.6)
    front = sstep(-2.0, -5.0, Q[:, 1])
    for z, a in ((3.9, 0.10), (4.9, 0.11), (5.9, 0.10), (6.8, 0.07)):                # a lined forehead
        d = d + a * front * np.exp(-((Q[:, 2] - z - 0.35 * np.cos(Q[:, 0] * 0.8)) / 0.16) ** 2) * sstep(5.2, 2.5, Q[:, 0])
    ear = ellipsoid(Q, (7.7, 1.5, -3.6), (0.5, 0.8, 1.1), -0.35)                     # ears go on growing
    return smin(d, ear, 0.4)


def body(Q, arms=True):
    d = cone(Q, (0, 2.0, -4.0), (0, 4.4, -18.0), 4.5, 4.9)
    d = smin(d, cone(Q, (5.0, 2.2, -5.0), (1.3, -0.6, -19.0), 0.8, 0.6), 1.2)        # cords of the neck
    d = smin(d, ball(Q, (0, -2.6, -11.4), 0.9), 1.1)
    d = smin(d, cone(Q, (1.8, 6.0, -12.0), (14.5, 5.0, -18.5), 2.2, 2.6), 3.0)
    d = smin(d, ellipsoid(Q, (0, 8.0, -24.0), (12.5, 6.0, 11.0)), 4.0)               # the stoop
    d = smin(d, cone(Q, (0, 4.4, -22.0), (13.0, 4.0, -21.0), 6.0, 4.4), 2.5)
    d = smin(d, ellipsoid(Q, (0, 3.6, -34.0), (13.6, 8.6, 16.0)), 3.0)
    d = smin(d, chain(Q, curve([(1.6, -1.6, -19.6), (6.0, -1.7, -19.2), (11.0, 0.4, -18.4), (16.0, 2.8, -18.4)], 9),
                      [0.7] * 9), 1.1)                                               # collarbones
    d = cut(d, ball(Q, (0, -3.4, -18.6), 1.0), 1.4)
    d = smin(d, ellipsoid(Q, (0, 3.2, -53.0), (12.2, 8.8, 13.0)), 3.0)
    d = smin(d, ellipsoid(Q, (0, 3.0, -67.0), (14.6, 9.6, 10.5)), 3.0)
    if arms:
        d = smin(d, ellipsoid(Q, (18.0, 3.6, -21.5), (4.3, 4.7, 5.6)), 2.2)
        d = smin(d, chain(Q, [SHO, (19.8, 4.2, -35.0), ELB, (22.6, 3.8, -58.5), (23.2, 2.8, -68.0), WRI],
                          [3.7, 3.2, 2.9, 3.0, 2.3, 2.15], 1.0), 1.4)
        d = smin(d, ellipsoid(Q, (19.2, 2.4, -34.5), (2.4, 2.4, 6.0), 0.1), 1.1)
        d = smin(d, ellipsoid(Q, (22.9, 3.0, -56.5), (2.4, 2.6, 6.0)), 1.1)
        d = smin(d, ball(Q, (21.4, 7.9, -50.0), 1.1), 1.0)
    d = smin(d, chain(Q, [HIP, (10.6, 0.6, -92.0), KNEE], [7.4, 6.0, 4.6], 1.5), 2.5)
    d = smin(d, chain(Q, curve([KNEE, (11.0, 2.4, -118.0), (11.2, 3.2, -127.0), (11.2, 3.2, -138.0), (11.2, 2.9, -149.0)], 13),
                      list(np.interp(np.linspace(0, 1, 13), [0, 0.22, 0.45, 0.72, 1], [4.5, 4.5, 4.0, 2.9, 2.5]))), 1.2)
    d = smin(d, ball(Q, (11.1, -3.4, -110.5), 2.6), 1.6)                             # kneecap
    # a bare foot: heel, arch, ball, toes, the ankle bones and the tendon behind
    d = smin(d, chain(Q, curve([(11.2, 5.8, -133.0), (11.2, 6.3, -142.0), (11.2, 6.7, -148.0), (11.2, 7.9, -153.5)], 9),
                      list(np.linspace(0.8, 1.5, 9))), 2.2)
    return smin(d, foot(Q), 1.8)


FOOT = 0.95                             # size of the foot against the shared one in sculpt_foot.py
TOE_Y = -7.3                            # where the toes hinge


def foot(Q):
    """A bare left foot standing on the ground, on the bones of the farewell film's sandalled ones."""
    P = np.stack([(Q[:, 0] - ANK[0]) / FOOT, (Q[:, 1] - ANK[1]) / FOOT, (Q[:, 2] - GROUND) / FOOT], 1).astype(np.float32)
    d = chain(P, [(0, 0.0, 10.0), (0, 0.2, 6.4)], [2.4, 2.8], 0.8)
    d = smin(d, ellipsoid(P, (0, 2.9, 3.0), (2.7, 3.4, 3.4)), 2.4)                          # heel
    d = smin(d, cone(P, (-0.3, -1.0, 6.0), (-1.1, -9.6, 2.6), 2.8, 1.8), 2.2)               # the high inner side
    d = smin(d, cone(P, (1.0, 2.0, 2.4), (2.9, -9.6, 1.6), 2.4, 1.5), 2.2)                  # the low outer one, on the ground all along
    d = smin(d, ellipsoid(P, (0.4, -10.4, 1.6), (4.5, 3.1, 1.6)), 1.4)
    d = cut(d, ellipsoid(P, (-3.6, -3.6, -0.2), (2.4, 4.2, 1.3)), 1.4)                      # a low arch
    d = smin(d, ball(P, (-2.8, -0.2, 8.0), 1.05), 1.1)                                      # ankle bones
    d = smin(d, ball(P, (2.8, 0.9, 6.9), 1.0), 1.1)
    for a, b, _, _ in sculpt_foot.TOES[:4]:                                                 # tendons to the toes
        d = smin(d, chain(P, [(a[0] * 0.25, -3.0, 6.7), (a[0], a[1] + 1.0, 2.9)], [0.28, 0.28], 0), 0.9)
    T = None
    for a, b, c, r in sculpt_foot.TOES:
        a, b, c = ((q[0] * 1.06, q[1], q[2] - 0.95) for q in (a, b, c))
        t = smin(chain(P, [a, b, c], [r * 1.05, r * 0.92, r * 0.9], 0.3), ball(P, c, r), 0.3)
        T = t if T is None else np.minimum(T, t)
    d = smin(d, T, 0.5)
    return -smin(-d, P[:, 2], 0.45) * FOOT                                                  # flat where it stands, round at the rim


S.head, S.body = head, body
D.SK, D.SR = np.array((0, 0.9, 3.2)), np.array((7.3, 9.2, 8.1))
D.BROW.update(color=("#6e5a43", "#cbb48e"), z=(1.5, 2.2, 2.3, 1.2), count=760, wide=1.9, radius=0.00011)
D.LASH = 0.5


def beard_mask(P):
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    a = np.arctan2(x, np.maximum(0.4 - y, 0.01))
    line = np.interp(a, [0, 0.2, 0.33, 0.55, 0.8, 1.0, 1.2, 1.35, 1.5], [-5.0, -5.2, -6.0, -5.8, -4.6, -3.2, -1.2, 1.0, 2.2])
    under = np.interp(y, [-8, -5, -1.5, 0.5], [-12.6, -12.4, -11.0, -8.0])
    k = sstep(0.4, -0.6, z - line) * sstep(1.8, 0.4, y) * sstep(under - 0.5, under + 0.5, z)
    u, l = S.lips(np.stack([x, y, z], 1).astype(np.float32), dict(S.NEUTRAL))
    return k * sstep(0.05, 0.25, np.minimum(u, l)) * (y < 1.8)


def scalp_mask(P):
    """The long fringe that is left to him: from the temples round the back; the crown is nearly bare."""
    a = np.arctan2(np.abs(P[:, 0]), -(P[:, 1] - 0.9))
    lo = np.interp(a, [0, 1.0, 1.25, 1.5, 1.8, 2.4, 3.15], [9, 7.6, 5.2, 2.6, -1.2, -6.0, -7.2])
    hi = np.interp(a, [0, 0.9, 1.3, 2.0, 3.15], [6.5, 7.2, 8.2, 9.6, 10.2])
    ear = np.exp(-(((np.abs(P[:, 0]) - 7.6) / 1.4) ** 2 + ((P[:, 1] - 1.3) / 1.9) ** 2 + ((P[:, 2] + 1.4) / 3.0) ** 2))
    full = sstep(lo - 0.3, lo + 0.7, P[:, 2]) * sstep(hi + 1.2, hi - 1.2, P[:, 2]) * (1 - np.clip(1.6 * ear, 0, 1))
    thin = 0.13 * sstep(5.5, 7.5, P[:, 2]) * sstep(0.35, 0.8, a)
    return np.maximum(full, thin) * (P[:, 2] > -9)


def paint(P, E):
    Q = P.copy()
    Q[:, 0] = np.abs(Q[:, 0])
    col = np.tile(S.srgb("#b27a56"), (len(P), 1))
    g = lambda c, r: np.exp(-(((Q - np.array(c)) / np.array(r)) ** 2).sum(1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    mix("#9c5540", 0.6 * g((4.4, -6.0, -2.4), (2.3, 3, 1.6)))
    mix("#9a4f3c", 0.6 * g((0, -10.2, -3.9), (1.4, 1.6, 1.3)))
    mix("#9a4a38", 0.6 * g((7.7, 1.2, -1.6), (0.9, 2.2, 3.4)))
    mix("#6d3f32", 0.5 * g((S.EX, -7.6, 0.6), (2.1, 1.7, 1.3)))
    mix("#8a5840", 0.5 * sstep(-30, -46, Q[:, 2]) * (Q[:, 0] > 15))
    n = np.sin(P[:, 0] * 2.7 + 1.3 * np.sin(P[:, 2] * 1.9)) * np.sin(P[:, 2] * 2.3 + 1.7 * np.sin(P[:, 1] * 2.1))
    mix("#7d4a32", 0.35 * sstep(0.72, 0.95, n))                                      # age spots
    u, l = S.lips(Q.astype(np.float32), E)
    lm = sstep(0.16, 0.02, np.minimum(u, l)) * (Q[:, 1] < -7.4) * sstep(2.15, 1.7, Q[:, 0])
    mix("#8a4f42", 0.55 * lm)
    sd = chain(Q.astype(np.float32), S.lip_curves(E)[2], [0.1] * 9)
    mix("#250b0b", 0.85 * sstep(0.17, 0.02, sd) * (Q[:, 1] < -7.0) * sstep(2.2, 1.6, Q[:, 0]))
    col = col * np.array((0.80, 0.76, 0.73))
    mix("#8d857b", 0.55 * beard_mask(P))
    mix("#8d857b", 0.5 * scalp_mask(P))
    foot = sstep(-150, -156, P[:, 2])
    mix("#6f4a34", 0.5 * foot)
    r = np.sqrt(((Q - np.array((S.EX, S.EY, S.EZ))) ** 2).sum(1))
    up, lo = S.lid_lines(Q[:, 0] - S.EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.1) ** 2) * (r < S.ER + S.LID + 0.12) \
        * (np.abs(Q[:, 0] - S.EX) < 1.75) * (Q[:, 1] < S.EY - 0.3)
    mix("#8f4238", 0.7 * rim)
    return np.concatenate([col, np.maximum(np.maximum(lm * 0.12, rim * 0.8), 0.32 * foot)[:, None]], 1)


S.paint = paint


def sculpt_skin(h):
    E = dict(S.NEUTRAL)
    f = lambda p: S.field(p, E)
    P, F = S.nets(f, (-30, -18, -160), (30, 18, 14), h)
    P = S.relax(f, P, F, h)
    ng = []
    for k, w in enumerate((lambda c: (c[:, 2] > -11) | (c[:, 2] < -148),
                           lambda c: (c[:, 1] < -4.5) & (c[:, 2] > -9) & (c[:, 2] < 4) & (np.abs(c[:, 0]) < 6.4))):
        P, F, g = S.refine(f, P, F, w, h / 2 ** k)
        ng += g
    return S.mesh(P_ + "bust", P, F, S.skin_material(), {"skin": paint(P, E)}, ng), P


# ---------------------------------------------------------------- rig

def make_rig():
    H, R = 1.72, 0.142
    b, hc = cast.adult(H, R, sh=0.18, hip=0.1)
    w = lambda p: tuple(S.to_world(np.array([p], float))[0])
    n = b.nodes
    for s, sx in (("L", 1), ("R", -1)):
        for k, p in (("shoulder", SHO), ("elbow", ELB), ("wrist", WRI), ("hip", HIP), ("knee", KNEE), ("ankle", ANK), ("toe", TOE)):
            q = w(p)
            n[f"{s}_{k}"] = (sx * q[0], q[1], q[2], n[f"{s}_{k}"][3])
        q = w((23.8, 1.6, -79.0))
        n[f"{s}_palm"] = (sx * q[0], q[1], q[2], n[f"{s}_palm"][3])
    n["chest"] = (0, 0.02, 1.21, n["chest"][3])
    n["spine"] = (0, 0.01, 1.07, n["spine"][3])
    n["neck"] = (0, 0.03, 1.395, n["neck"][3])
    n["neck_top"] = (0, 0.012, 1.505, n["neck_top"][3])
    b.mat_for = lambda *a: "skin"
    F = lib.Face(R=R, skin="#b27a56")
    ch = cast.finish_character("chr", b, {"skin": lib.skin_mat("chr_skin", "#b27a56")}, F, hc)
    for o in list(bpy.data.objects):
        if o.name.startswith(OLD) and o.type != "ARMATURE" and "_hand" not in o.name:
            bpy.data.objects.remove(o)
    ch["objs"] = {}
    # the shared rig's foot is one stiff piece: give each a joint across the toes
    rig = ch["rig"]
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    a, c = w((12.0, TOE_Y, GROUND + 1.6)), w((12.0, TOE_Y - 6.0, GROUND + 1.6))
    for s, sx in (("L", 1), ("R", -1)):
        e = rig.data.edit_bones.new(f"{s}_toes")
        e.head, e.tail = (sx * a[0], a[1], a[2]), (sx * c[0], c[1], c[2])
        e.parent = rig.data.edit_bones[f"{s}_foot"]
    bpy.ops.object.mode_set(mode="OBJECT")
    return ch


ARMS = [f"{s}_{b}" for s in "LR" for b in ("clav", "upperarm", "forearm")]
LEGS = [f"{s}_{b}" for s in "LR" for b in ("thigh", "shin", "foot")]


def skin(o, rig, names, neck=True):
    """Weights: the head whole above the jaw, the neck, then the nearest bones, blended without creases."""
    W = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", W)
    W = W.reshape(-1, 3)
    P = S.from_world(W)
    ds = []
    for b in names:
        a, c = (np.array(v) for v in (rig.data.bones[b].head_local, rig.data.bones[b].tail_local))
        t = np.clip(((W - a) @ (c - a)) / ((c - a) @ (c - a)), 0, 1)
        d = np.linalg.norm(W - a - t[:, None] * (c - a), axis=1)
        if b[1:2] == "_":                        # nothing on one side follows the other side's limb
            d = d + 0.25 * np.clip(-W[:, 0] * (1 if b[0] == "L" else -1), 0, 1)
        ds.append(d)
    ds = np.array(ds).T
    inv = 1 / np.maximum(ds, 1e-4) ** 4
    for i, b in enumerate(names):
        if "arm" in b:
            inv[:, i] *= sstep(0.095, 0.06, ds[:, i])
    if "L_thigh" in names:
        # at rest his arms hang close by his sides: below the armpit, what is trunk stays trunk and what is arm, arm
        side = np.interp(-P[:, 2], [30, 35, 45, 60, 80], [14.5, 15.4, 16.6, 18.6, 19.6])
        k = sstep(-0.4, 0.4, np.abs(P[:, 0]) - side) * (P[:, 2] > -92)
        low = sstep(-29, -34, P[:, 2])
        for i, b in enumerate(names):
            inv[:, i] *= 1 - low * ((1 - k) if "arm" in b else k)
    elif "L_forearm" in names:                   # linen: only the sleeve goes with the arm, never the belt or the hips
        low = sstep(-33, -41, P[:, 2])
        for i, b in enumerate(names):
            if "arm" in b:
                inv[:, i] *= 1 - low
    if len(names) > 3:
        inv = np.maximum(inv - np.sort(inv, 1)[:, -4][:, None], 0) + 1e-9
    low = inv / inv.sum(1, keepdims=True)
    h = sstep(-14.0, -8.0, P[:, 2] - 0.45 * np.clip(P[:, 1], -8, 8)) * neck
    k = sstep(-20.5, -13.0, P[:, 2]) * (1 - h) * neck * sstep(13, 8, np.abs(P[:, 0]))
    G = {"head": h, "neck": k}
    for i, b in enumerate(names):
        G[b] = G.get(b, 0) + low[:, i] * (1 - h - k)
    for s in "LR":
        if f"{s}_foot" in G and f"{s}_toes" in rig.data.bones:
            t = sstep(TOE_Y + 1.6, TOE_Y - 1.6, P[:, 1])
            G[f"{s}_toes"], G[f"{s}_foot"] = G[f"{s}_foot"] * t, G[f"{s}_foot"] * (1 - t)
    for b, w in G.items():
        vg = o.vertex_groups.new(name=b)
        q = np.round(w * 2000).astype(int)
        order = np.argsort(q, kind="stable")
        vals, first = np.unique(q[order], return_index=True)
        for v, idx in zip(vals, np.split(order, first[1:])):
            if v:
                vg.add(idx.tolist(), float(v) / 2000, "REPLACE")
    o.parent = rig
    md = o.modifiers.new("rig", "ARMATURE")
    md.object = rig
    o.modifiers.move(len(o.modifiers) - 1, 0)


# ---------------------------------------------------------------- the walk

# Each foot over one cycle, from the moment the heel comes down: how far the toes point up (degrees). It lands on the
# heel, lies flat while he goes over it, rolls up over the toes, leaves the ground at OFF, and is carried low to the next.
OFF = 0.63
ROLL = ((0.0, 9), (0.075, 0), (0.36, 0), (0.50, -17), (OFF, -42), (0.70, -47), (0.82, -20), (0.93, 6), (1.0, 9))
SOLE = {"heel": (-0.045, -0.082), "ball": (0.108, -0.082), "tip": (0.178, -0.082)}      # from the ankle: ahead, up
TURNOUT = 0.13                          # his feet point a little outward
# his raised hands: how far out, forward and up the wrists are (m); which way the hands point, and which way the palms
WIDE, OPEN, SKY = (0.51, 0.09, 1.58), (0.62, 0.02, 0.66), (0.50, 0.32, 0.80)


def curve_at(keys, x):
    """A smooth line through the keys that never overshoots them."""
    k = np.array(keys, float)
    h, s = np.diff(k[:, 0]), np.diff(k[:, 1]) / np.diff(k[:, 0])
    m = np.zeros(len(k))
    q = s[1:] * s[:-1] > 0
    m[1:-1][q] = 2 * s[1:][q] * s[:-1][q] / (s[1:][q] + s[:-1][q])
    i = int(np.clip(np.searchsorted(k[:, 0], x, "right") - 1, 0, len(h) - 1))
    u = (x - k[i, 0]) / h[i]
    return (2 * u ** 3 - 3 * u ** 2 + 1) * k[i, 1] + (u ** 3 - 2 * u ** 2 + u) * h[i] * m[i] \
        + (3 * u ** 2 - 2 * u ** 3) * k[i + 1, 1] + (u ** 3 - u ** 2) * h[i] * m[i + 1]


def step(p):
    """The foot at phase p (0..1) of its cycle: ankle ahead of where it stands flat, ankle height, pitch, toe bend (degrees)."""
    def turn(q, a):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        return np.array((q[0] * c - q[1] * s, q[0] * s + q[1] * c))

    def on(p):
        a = curve_at(ROLL, p)
        q = SOLE["heel" if a > 0 else "ball"]
        return np.array(q) + (0, 0.082) - turn(q, a)                 # turning about the part that is on the ground
    a = curve_at(ROLL, p)
    # the toes let go as soon as the weight is off them, and lift a little before he lands
    bend = -min(a, 0) * float(sstep(0.71, OFF - 0.03, p)) + 4 * float(sstep(0.80, 0.95, p) + sstep(0.10, 0.0, p))
    if p <= OFF:
        at = on(p)
    else:
        u, e = (p - OFF) / (1 - OFF), 1e-3
        p0, p1 = on(OFF), on(1.0 - 1e-9) + (STRIDE, 0)
        v0, v1 = (p0 - on(OFF - e)) / e * (1 - OFF), np.array((0.10, -0.10))
        at = (2 * u ** 3 - 3 * u ** 2 + 1) * p0 + (u ** 3 - 2 * u ** 2 + u) * v0 + (3 * u ** 2 - 2 * u ** 3) * p1 + (u ** 3 - u ** 2) * v1
        # an old man's feet barely clear the sand
        ball = turn(SOLE["ball"], a)
        low = at[1] + min(turn(SOLE["heel"], a)[1], ball[1], ball[1] + 0.07 * math.sin(math.radians(a + bend)))
        need = 0.016 * math.sin(math.pi * u) ** 0.7 - low
        at = at + (0, 0.004 * math.log1p(math.exp(np.clip(need / 0.004, -40, 40))) * math.sin(math.pi * u) ** 0.25)
    return at[0], at[1], a, bend


def turned(pb, R, at=None):
    """Set a bone to its rest direction turned by R (armature space), its head where it is or at `at`."""
    pb.matrix = Matrix.Translation(at or pb.head.copy()) @ (R @ pb.bone.matrix_local.to_3x3()).to_4x4()
    bpy.context.view_layer.update()


def leg(ch, s, at, pitch, bend, yaw=0.0):
    """Put the ankle of leg s at `at` (world), its foot pitched toes up, its toes bent up from the foot (degrees), the
    whole leg turned to the left by yaw (radians)."""
    bones, sx = ch["rig"].pose.bones, 1 if s == "L" else -1
    thigh, shin = bones[f"{s}_thigh"].bone.length, bones[f"{s}_shin"].bone.length
    A, H = shots.to_arm(ch, at), bones[f"{s}_thigh"].head.copy()
    d = A - H
    far, dn = min(d.length, (thigh + shin) * 0.9995), d.normalized()
    about = Matrix.Rotation(yaw, 3, "Z")
    knee = about @ Vector((sx * 0.10, -1, 0))                # (armature space: he faces -Y)
    knee = (knee - dn * knee.dot(dn)).normalized()
    c = (thigh ** 2 + far ** 2 - shin ** 2) / (2 * thigh * far)
    K = H + dn * thigh * c + knee * thigh * math.sqrt(max(1 - c * c, 0))
    out = Matrix.Rotation(yaw + sx * TURNOUT, 3, "Z")
    for b, v in (("thigh", K - H), ("shin", H + dn * far - K)):
        pb = bones[f"{s}_{b}"]
        r = about @ (pb.bone.tail_local - pb.bone.head_local)
        turned(pb, r.rotation_difference(v).to_matrix() @ about @ Matrix.Rotation(sx * TURNOUT * 0.6, 3, "Z"))
    turned(bones[f"{s}_foot"], out @ Matrix.Rotation(math.radians(-pitch), 3, "X"))
    turned(bones[f"{s}_toes"], out @ Matrix.Rotation(math.radians(-pitch - bend), 3, "X"))


# ---------------------------------------------------------------- the prayer

# frames: the staff is in the sand; his hands leave it; they are up. Then, with the words (which begin at 144): he
# reaches up a little further ("hear me"), and at the last ("my tears") his head goes down and his hands sink.
# When it is said his hands come down; and long after, when the wind has gone, he looks up.
DRIVEN, LETGO, LIFTED, HEAR, TEARS, LOWER, LOOK = 98, 114, 170, (366, 392), (440, 492), (488, 532), (775, 825)
# the answer, on the same clock: the wind stirs harder once, begins to fail, and is gone
STIR, DROP, STILL = 536, 564, 612
# his last two steps, (foot, lifted, down, from, to), each place an ankle (x, y) and a heading: 0 is out to sea
STEPS = (("R", 45, 64, (-0.74, -0.30, -1.10), (0.115, -0.06, -0.12)), ("L", 66, 83, (-0.32, -0.02, -0.95), (-0.105, 0.05, 0.0)))


def pray(ch, last):
    """He comes to a stop, turning to the sea (+Y). The staff goes into the sand; then his hands lift, slowly, palms to
    the sky, and his back and head with them. Returns the staff's foot and its place, frame by frame, and his footprints."""
    rig, bones, sc = ch["rig"], ch["rig"].pose.bones, bpy.context.scene
    finger = lambda pb: any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb"))
    rig.rotation_euler = (0, 0, math.pi)
    for pb in bones:
        pb.rotation_mode = "QUATERNION"
        pb.keyframe_insert("rotation_quaternion", frame=1)
    bones["pelvis"].keyframe_insert("location", frame=1)
    tips, staffs = {}, {}
    ease = lambda f, a, b: float(sstep(a, b, f))
    mix = lambda a, b, k: a + (b - a) * k

    def foot_at(s, f):
        """Where the ankle is, how the foot is pitched and its toes bent, and its heading."""
        _, a, b, p, q = next(k for k in STEPS if k[0] == s)
        u = float(np.clip((f - a) / (b - a), 0, 1))
        k = float(sstep(0, 1, u))
        heel = ease(f, a - 9, a) * (1 - ease(u, 0.05, 0.55))             # the heel leaves first, the toes last
        pitch = -30 * heel + 9 * ease(u, 0.6, 0.92) * (1 - ease(f, b - 1, b + 4))
        z = 0.082 + 0.050 * heel + 0.045 * math.sin(math.pi * u) ** 1.2
        return Vector((mix(p[0], q[0], k), mix(p[1], q[1], k), z)), pitch, 26 * heel * (1 - u), mix(p[2], q[2], float(sstep(0.1, 0.9, u)))
    for f in [SETTLE] + list(range(STEP0, last + 1)):
        g = max(f, STEP0)
        for pb in bones:
            if not finger(pb):
                pb.matrix_basis = Matrix.Identity(4)
        bpy.context.view_layer.update()
        t = g / 24
        drive = ease(g, DRIVEN - 9, DRIVEN) * (1 - ease(g, DRIVEN + 6, LETGO + 8))        # his weight goes into it
        up, back = ease(g, LETGO, LIFTED), ease(g, LETGO + 4, LIFTED + 10)
        plead, bow, look = ease(g, *HEAR), ease(g, *TEARS), ease(g, *LOOK)
        breath = math.sin(t * 1.55)
        sway = 0.6 * math.sin(t * 0.83 + 1) + 0.4 * math.sin(t * 1.37)            # nobody stands quite still
        come, turn = ease(g, STEP0 - 14, 90), 1 - ease(g, 42, 92)
        yaw = -1.05 * turn
        pv = bones["pelvis"]
        M = Matrix.Rotation(yaw, 4, "Z") @ pv.matrix
        dip = 0.014 * (math.exp(-((g - 66) / 6) ** 2) + math.exp(-((g - 85) / 6) ** 2))
        M.translation = shots.to_arm(ch, Vector((-0.50 * (1 - come) + 0.012 * sway, -0.17 * (1 - come) + 0.02 * drive,
                                                 0.850 + 0.018 * ease(g, 70, 92) - dip - 0.020 * drive + 0.008 * back - 0.006 * bow)))
        pv.matrix = M
        bpy.context.view_layer.update()
        cy, sy = math.cos(yaw), math.sin(yaw)
        for b, stoop, tall, low in (("spine", 8, 3, 4), ("chest", 11, 1, 6), ("neck", 15, 4, 15), ("head", 14, -13, 13)):
            d = mix(mix(stoop, tall, back) - (3 if b in ("chest", "head") else 0) * plead, low, bow) - {"neck": 8, "head": 13}.get(b, 0) * look
            shots.rotate(ch, b, (cy, sy, 0), d + (4 * drive if b in ("spine", "chest") else 0) - 0.5 * breath * (b == "chest"))
            if b in ("neck", "head"):                                              # he looks to the sea before he turns to it
                shots.rotate(ch, b, (0, 0, 1), 20 * ease(g, 40, 66) * turn)
        for s in "LR":
            leg(ch, s, *foot_at(s, g))
        # the staff: carried round beside him, driven a hand's breadth into the wet sand, and left standing, trembling a little
        a = ease(g, DRIVEN - 11, DRIVEN) ** 1.6
        free = max(0.0, (g - LETGO - 1) / 24)
        shake = 0.010 * math.exp(-free * 2.6) * math.sin(free * 34) * (g > LETGO + 1)
        c = ease(g, 58, 84)
        tip = Vector((0.10, -0.30, 0)) * (1 - c) ** 2 + Vector((0.58, -0.16, 0)) * 2 * c * (1 - c) + Vector((0.60, 0.28, 0)) * c ** 2
        tip.z = 0.15 * ease(g, 58, 80) * (1 - a) - 0.10 * a
        lean = Vector((mix(-0.10, 0.055, c) + shake, 0.035 - 0.05 * (1 - a), 1)).normalized()
        S_ = Matrix.Translation(tip) @ Vector((0, 0, 1)).rotation_difference(lean).to_matrix().to_4x4()
        tips[f], staffs[f] = tip, S_
        # his hands: one on the staff, one holding the mantle closed; then out and up either side of the light
        for s, sx, lag in (("R", 1, 0), ("L", -1, 6)):
            fall = ease(g, LOWER[0] + lag, LOWER[1] + lag)
            shots.rotate(ch, f"{s}_clav", (0, 1, 0), sx * 9 * up * (1 - fall))
            k = ease(g, LETGO + lag, LIFTED + lag)
            old = 0.004 * k * math.sin(t * 27 + (sx > 0) * 2) + 0.003 * math.sin(t * 19 + sx)               # an old man's hands
            face = Matrix.Rotation(yaw, 3, "Z")                                    # what is said of his front turns with him
            if s == "R":
                into = face @ Vector((0.45, 0.9, 0.05)).normalized()
                p0 = S_ @ Vector((0, 0, 1.15)) - into * 0.085
            else:
                into = face @ Vector((0.75, 0.55, 0.12)).normalized()
                p0 = shots.wpos(ch, "pelvis") * 1.0
                p0.z = 1.02 - 0.02 * drive
                p0 += face @ Vector((-0.10, 0.26, 0))
            drift = Vector((0.010 * math.sin(t * 0.7 + sx), 0.012 * math.sin(t * 0.53 + 2 * sx), 0.012 * breath + 0.010 * math.sin(t * 0.61 + sx)))
            # (the right one a little nearer, clear of the staff)
            p2 = Vector((sx * WIDE[0] - 0.08 * (s == "R"), WIDE[1], WIDE[2])) + drift + Vector((old, 0, old)) + Vector((0, 0.03, 0.045)) * plead * (1 - bow) \
                + Vector((-sx * 0.05, 0.05, -0.15)) * bow
            p1 = Vector((sx * 0.36, 0.46, 1.18))
            at = p0 * (1 - k) ** 2 + p1 * 2 * k * (1 - k) + p2 * k ** 2
            way = into.lerp(Vector((sx * OPEN[0], OPEN[1] + 0.25 * bow, OPEN[2])), float(sstep(0.10, 0.85, k))).normalized()
            pole = Vector((sx * (0.35 + 0.15 * k), -0.35 + 0.15 * k, -1))
            # at the end the right arm hangs, and the left hand is back at the mantle
            down, hang = (Vector((0.33, 0.03, 0.86)), Vector((0.08, 0.16, -1))) if s == "R" else (Vector((-0.12, 0.25, 1.01)), Vector((0.75, 0.55, 0.0)))
            at = at.lerp(down + drift * 0.5 + Vector((old, 0, 0)) * 0.5, fall)
            way = way.lerp(hang.normalized(), fall).normalized()
            pole = pole.lerp(Vector((sx * 0.35, -1, -0.4)), fall)
            shots.reach(ch, s, at, pole_world=tuple(pole), hand_dir=tuple(way))
            # palms turned to the sky: a little over half of it in the forearm, the rest in the wrist
            for b, share in ((f"{s}_forearm", 0.6), (f"{s}_hand", 1.0)):
                pb, hd = bones[b], bones[f"{s}_hand"]
                axis = (hd.tail - hd.head).normalized()
                now = (hd.matrix.to_3x3() @ hd.bone.matrix_local.to_3x3().inverted() @ Vector((-1 if s == "L" else 1, 0, 0)))
                want = shots.to_arm(ch, Vector((-sx * SKY[0], SKY[1], SKY[2])), point=False)
                now, want = ((v - axis * v.dot(axis)).normalized() for v in (now, want))
                ang = math.atan2(now.cross(want).dot(axis), now.dot(want)) * float(sstep(0.15, 0.95, k)) * (1 - fall) * share
                q = pb.matrix.copy()
                pb.matrix = Matrix.Translation(q.translation) @ Matrix.Rotation(ang, 4, (pb.tail - pb.head).normalized()) @ Matrix.Translation(-q.translation) @ q
                bpy.context.view_layer.update()
                if share < 1:
                    shots.aim(ch, f"{s}_hand", shots.to_arm(ch, way, point=False))
            let = ease(g, LETGO - 5, LETGO + 14)
            curl = mix(mix(0.80, 0.14, let), 0.40, bow)
            hand.pose_hand(ch, s, curl, thumb=mix(mix(0.75, 0.10, let), 0.25, bow), fingers=[curl + 0.05 * i * let for i in range(4)])
        for pb in bones:
            pb.scale = (1, 1, 1)
            pb.keyframe_insert("rotation_quaternion", frame=f)
        pv.keyframe_insert("location", frame=f)
    for f in range(SETTLE + 1, STEP0):
        tips[f], staffs[f] = tips[SETTLE], staffs[SETTLE]
    # the prints: where he stood before each step, and where he stands after it, with the way each foot points
    steps = []
    for i, when in ((3, (-22, -3)), (4, (STEPS[0][2], STEPS[1][2]))):
        for k, w in zip(STEPS, when):
            x, y, h = k[i]
            h += math.pi / 2 + (TURNOUT if k[0] == "L" else -TURNOUT)
            steps.append((w, x - 0.062 * math.cos(h), y - 0.062 * math.sin(h), k[0], h))
    return tips, steps, staffs


# As the vase leaves him he stands in mid-stride, both feet down (STOOD, on the walk's own clock), until frame SETS_OUT;
# then he comes to his pace over PICKS_UP frames.
STOOD, SETS_OUT, PICKS_UP = 51.0, 113, 34


def walked(f):
    """The frame of the steady walk that he is in at frame f."""
    u = min(max((f - SETS_OUT) / PICKS_UP, 0.0), 1.0)
    return STOOD + PICKS_UP * (u ** 3 - u ** 4 / 2) + max(f - SETS_OUT - PICKS_UP, 0)


def walk(ch, last):
    """He stands, sets out, and walks on to frame `last`. Returns the staff's foot at each frame, and his footprints."""
    rig, bones, sc = ch["rig"], ch["rig"].pose.bones, bpy.context.scene
    end = int(walked(last)) + 2
    tips, steps = steady(ch, end)
    held = {}
    for w in [1] + list(range(int(STOOD), end + 1)):
        sc.frame_set(w)
        held[w] = {pb.name: (pb.rotation_quaternion.copy(), pb.location.copy()) for pb in bones}
    rig.animation_data_clear()
    foot = {}
    for f in [1] + list(range(SETTLE, last + 1)):
        w = walked(f)
        a, b, u = (held[1], held[1], 0) if f == 1 else (held[int(w)], held[int(w) + 1], w - int(w))
        if f > 1:
            foot[f] = tips[int(w)].lerp(tips[int(w) + 1], u)
        if SETTLE < f < SETS_OUT:
            continue
        for pb in bones:
            (p, x), (q, y) = a[pb.name], b[pb.name]
            pb.rotation_quaternion, pb.location, pb.scale = p.slerp(q if p.dot(q) >= 0 else -q, u), x.lerp(y, u), (1, 1, 1)
            pb.keyframe_insert("rotation_quaternion", frame=f)
        bones["pelvis"].keyframe_insert("location", frame=f)
    when = np.array([walked(f) for f in range(SETS_OUT, last + 1)])
    return foot, [(1.0 if s[0] <= STOOD else float(np.interp(s[0], when, np.arange(SETS_OUT, last + 1))), *s[1:]) for s in steps if s[0] < when[-1]]


def steady(ch, last):
    """An old man's pace, from frame STEP0 on. Everything is keyed, so the cloth can run."""
    rig, bones = ch["rig"], ch["rig"].pose.bones
    fingers = lambda pb: any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb"))
    for pb in bones:
        pb.rotation_mode = "QUATERNION"
        pb.keyframe_insert("rotation_quaternion", frame=1)
    bones["pelvis"].keyframe_insert("location", frame=1)
    clip = os.path.join(ROOT, "mocap", "hector_walk.fbx")
    mocap.apply(rig, clip, STEP0, last - STEP0 + 1, speed=0.66)
    rig.rotation_euler = (0, 0, math.radians(90))        # turned only now: the clip is copied in its own direction
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    frames = range(STEP0, last + 1)
    hips, joints, across = [], [], {"L": [], "R": []}
    thigh, shin = bones["L_thigh"].bone.length, bones["L_shin"].bone.length

    def clean():
        """Posing by matrices leaves a little scale and shift in a bone each time; over a long walk that adds up."""
        for pb in bones:
            pb.scale = (1, 1, 1)
            if pb.name != "pelvis":
                pb.location = (0, 0, 0)
    for f in frames:
        clean()
        sc.frame_set(f)
        # from the clip: how his body sways and travels. The legs are planned below.
        bones["pelvis"].location *= 0.55
        bow = 1.0 + 0.10 * math.sin(f * 0.13)
        for b, d in (("spine", 7), ("chest", 9), ("neck", 11 * bow), ("head", 9 * bow)):
            shots.rotate(ch, b, (1, 0, 0), d)
        hips.append(shots.wpos(ch, "pelvis").copy())
        joints.append({s: shots.wpos(ch, f"{s}_thigh") - hips[-1] for s in "LR"})
        for s in "LR":
            across[s].append(shots.wpos(ch, f"{s}_foot").y)
        for pb in bones:
            if not fingers(pb):
                pb.keyframe_insert("rotation_quaternion", frame=f)
        bones["pelvis"].keyframe_insert("location", frame=f)
    # where each foot comes down (ground is z = 0), half a cycle apart, just ahead of his hips
    hx = np.array([h.x for h in hips])
    lands = {"L": PLANT0, "R": PLANT0 + CYCLE / 2}
    pace = np.polyfit(np.array(frames) - PLANT0, hx, 1)
    stand = {s: float(pace[1]) + (lands[s] - PLANT0) * STRIDE / CYCLE + AHEAD for s in "LR"}
    line = {s: float(np.mean(across[s])) for s in "LR"}
    print(f"PACE {pace[0] * CYCLE:.3f} m a cycle, feet apart {line['L'] - line['R']:.3f} m", flush=True)

    def planted(s, f):
        k, p = divmod((f - lands[s]) / CYCLE, 1.0)
        dx, z, pitch, bend = step(p)
        return Vector((stand[s] + k * STRIDE + dx, line[s], z)), pitch, bend
    # his hips go as high as his legs let them, knees never quite straight, and no higher
    full = (thigh + shin) * 0.989
    top = []
    for i, f in enumerate(frames):
        z = []
        for s in "LR":
            d = planted(s, f)[0] - (hips[i] + joints[i][s])
            z.append(planted(s, f)[0].z + math.sqrt(max(full ** 2 - d.x ** 2 - d.y ** 2, 0.2)) - joints[i][s].z)
        top.append(min(z))
    top = np.array([min(top[max(i - 3, 0):i + 4]) for i in range(len(top))])
    w = np.exp(-0.5 * (np.arange(-3, 4) / 1.6) ** 2)
    top = np.convolve(np.pad(top, 3, mode="edge"), w / w.sum(), "valid")
    print(f"HIPS {top[18:].min():.3f} to {top[18:].max():.3f} m high", flush=True)
    at_x = lambda f: float(np.interp(f, frames, hx)) if f <= last else float(hx[-1] + (f - last) * STRIDE / CYCLE)
    tips = []
    for i, f in enumerate(frames):
        clean()
        sc.frame_set(f)
        pv = bones["pelvis"]
        M = pv.matrix.copy()
        M.translation.z += top[i] - hips[i].z
        pv.matrix = M
        bpy.context.view_layer.update()
        for s in "LR":
            leg(ch, s, *planted(s, f))
        base = Vector((hips[i].x, hips[i].y, 0))
        fwd, left = Vector((1, 0, 0)), Vector((0, 1, 0))
        # the staff goes down with the far foot, stands while he passes it, and is swung on to the next place
        k, u = divmod((f - PLANT0) / CYCLE, 1.0)
        down = at_x(PLANT0 + k * CYCLE) + 0.56 if k >= 0 else at_x(PLANT0) + 0.56 - STRIDE
        g = sstep(HELD, 1.0, u)
        tip = Vector((down + STRIDE * g, base.y - 0.20, 0.055 * math.sin(math.pi * np.clip((u - HELD) / (1 - HELD), 0, 1)) ** 1.2))
        ahead = 0.47 - 0.09 * sstep(0.0, HELD, u) + 0.09 * g
        dx = base.x + ahead - tip.x
        grip = tip + Vector((dx, 0.02, math.sqrt(1.12 ** 2 - min(dx * dx, 0.3))))
        tips.append(tip)
        shots.reach(ch, "R", grip - fwd * 0.085 + left * 0.01, pole_world=tuple(-fwd * 0.5 - left * 0.25 + Vector((0, 0, -1))),
                    hand_dir=tuple(fwd + Vector((0, 0, 0.10)) + left * 0.12))
        # the other hand is under the mantle, holding it closed at the waist
        shots.reach(ch, "L", base + fwd * 0.13 + left * 0.15 + Vector((0, 0, 0.98)), pole_world=tuple(left * 0.45 + fwd * 0.1 + Vector((0, 0, -1))),
                    hand_dir=tuple(-left * 0.6 + fwd * 0.45 + Vector((0, 0, -0.35))))
        for b in ("pelvis", *ARMS, *LEGS, "L_toes", "R_toes", "L_hand", "R_hand"):
            bones[b].keyframe_insert("rotation_quaternion", frame=f)
        pv.keyframe_insert("location", frame=f)
    for f in (1, SETTLE):
        hand.pose_hand(ch, "R", 0.0 if f == 1 else 0.80, thumb=0.0 if f == 1 else 0.75)
        hand.pose_hand(ch, "L", 0.0 if f == 1 else 0.55)
        for pb in bones:
            if fingers(pb):
                pb.keyframe_insert("rotation_quaternion", frame=f)
    # hold the first pose of the walk until it begins
    clean()
    sc.frame_set(STEP0)
    for pb in bones:
        if not fingers(pb):
            pb.keyframe_insert("rotation_quaternion", frame=SETTLE)
    bones["pelvis"].keyframe_insert("location", frame=SETTLE)
    # the prints they leave: (frame, back of the heel x, y, side)
    steps = [(lands[s] + k * CYCLE, stand[s] + k * STRIDE - 0.062, line[s], s, TURNOUT if s == "L" else -TURNOUT) for s in "LR" for k in range(int(last / CYCLE) + 1) if lands[s] + k * CYCLE < last]
    print("STEPS", [(q[0], round(q[1], 2), q[3]) for q in sorted(steps)], flush=True)
    return dict(zip(frames, tips)), sorted(steps)


# ---------------------------------------------------------------- cloth

def collider(rig):
    f = lambda P: S.field(P, dict(S.NEUTRAL)) - 0.35
    P, F = S.nets(f, (-30, -18, -160), (30, 18, 14), 1.9, polish=2)
    o = S.mesh("chrc_body", P, F)
    skin(o, rig, ["pelvis", "spine", "chest"] + ARMS + LEGS)
    o.modifiers.new("collision", "COLLISION")
    o.collision.thickness_outer, o.collision.cloth_friction = 0.005, 0.4
    o.hide_render = True
    return o


def sheet(name, G, closed, dead=None):
    """A garment from a grid of points (cm), its cloth coordinates kept in 'cuv' (cm). closed: wraps round."""
    n, k, _ = G.shape
    i, j = np.meshgrid(np.arange(n if closed else n - 1), np.arange(k - 1), indexing="ij")
    i1 = (i + 1) % n
    F = np.stack([i * k + j, i1 * k + j, i1 * k + j + 1, i * k + j + 1], -1).reshape(-1, 4)
    if dead is not None:
        F = F[~dead(i.reshape(-1), j.reshape(-1))]           # by column and row, so that holes have clean edges
    seg = np.linalg.norm(np.diff(G, axis=0, append=G[:1]), axis=2).mean(1)
    u = np.repeat(np.concatenate([[0], np.cumsum(seg)[:-1]]), k)
    v = np.concatenate([np.zeros((n, 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2), 1)], 1).reshape(-1)
    o = S.mesh(name, G.reshape(-1, 3), F)
    a = o.data.attributes.new("cuv", "FLOAT_VECTOR", "POINT")
    a.data.foreach_set("vector", np.stack([u, v, 0 * u], 1).astype(np.float32).ravel())
    return o


def simulate(o, rig, pin, names, last, mass, bend, quality, tension=14.0, damp=1.0, neck=False):
    skin(o, rig, names, neck=neck)
    vg = o.vertex_groups.new(name="pin")
    vals = np.round(pin * 20).astype(int)
    for q in np.unique(vals):
        if q:
            vg.add(np.nonzero(vals == q)[0].tolist(), q / 20, "REPLACE")
    cl = o.modifiers.new("cloth", "CLOTH")
    s = cl.settings
    s.quality, s.mass, s.air_damping = quality, mass, damp
    s.tension_stiffness = s.compression_stiffness = tension
    s.shear_stiffness, s.bending_stiffness = tension * 0.3, bend
    s.vertex_group_mass, s.pin_stiffness = "pin", 3.0
    c = cl.collision_settings
    c.distance_min, c.collision_quality, c.use_self_collision = 0.008, 5, False
    cl.point_cache.frame_start, cl.point_cache.frame_end = 1, last


def chiton(rig, last, seg, rows, quality, hem=-145.0):
    """The linen, to `hem` cm (his feet stay clear of it)."""
    ph = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    yoke = 14                                               # rows from the neckline over the shoulders
    z = np.concatenate([np.full(yoke, -22.0), np.linspace(-22.0, hem, rows - yoke + 1)[1:]])
    ring = [(24.8, 12.4, -22), (25.0, 13.0, -34), (19.0, 13.0, -45), (13.8, 11.2, -53), (15.4, 13.0, -61),
            (18.8, 16.0, -74), (21.0, 21.0, -110), (23.0, 28.0, -154)]      # (wide at the foot: narrow, it bagged round his calf)
    rx, ry = (np.interp(-z, [-r[2] for r in ring], [r[i] for r in ring]) for i in (0, 1))
    # folds of every width, no two alike, that wander a little on their way down; and a hem that is not cut with a ruler
    deep = 0.055 + 0.030 * np.sin(5 * ph + 1.3) + 0.018 * np.sin(11 * ph + 0.4)
    drift = 0.10 * np.sin(3 * ph + 2)[:, None] * sstep(-60, -145, z)[None]
    p_ = ph[:, None] + drift
    pl = 1 + deep[:, None] * (0.72 * np.sin(21 * p_ + 1.7 * np.sin(3 * p_ + 0.7)) + 0.42 * np.sin(33 * p_ + 2.1 * np.sin(4 * p_))) * sstep(-14, -30, z)[None]
    ragged = (1.3 * np.sin(4 * ph + 1) + 0.9 * np.sin(9 * ph + 2.2))[:, None] * sstep(-100, -145, z)[None]
    G = np.stack([np.cos(ph)[:, None] * rx * pl, 4.6 + np.sin(ph)[:, None] * ry * pl, z[None] + ragged], -1)
    # over the shoulders it is laid on his body: a wide loose neck, lower in front, gathered into small folds
    s, c = np.sin(ph), np.cos(ph)
    neck = np.stack([9.6 * c, 3.8 + np.where(s > 0, 6.6, 6.2) * s, -16.4 - 5.2 * np.clip(-s, 0, 1) ** 1.6 + 1.0 * np.clip(s, 0, 1) + 4.8 * c ** 2], 1)
    k = (np.arange(yoke) / yoke)[None, :, None]
    Y = neck[:, None] * (1 - k) + G[:, yoke][:, None] * k
    Y[..., 2] += 7.0 * np.sin(math.pi * k[..., 0]) ** 0.8 * np.abs(c)[:, None]         # let down onto the shoulders from above
    Y = Y.reshape(-1, 3)
    f = lambda q: S.field(q.astype(np.float32), dict(S.NEUTRAL), False)
    fold = 0.85 + (0.12 + 0.30 * k) * (1 + np.sin(41 * ph + 1.1 * np.sin(5 * ph)))[:, None, None]
    fold, hold = np.broadcast_to(fold, (seg, yoke, 1)).reshape(-1), np.broadcast_to(1 - k ** 2, (seg, yoke, 1)).reshape(-1)
    for _ in range(14):
        d = f(Y) - fold
        g = S.grad(f, Y.astype(np.float32))
        g = g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-5)
        Y = Y - g * (d * np.where(d < 0, 1.0, hold) * 0.7)[:, None]
    G[:, :yoke] = Y.reshape(seg, yoke, 3)
    # (the arm holes start halfway to the elbow, so the linen covers the shoulder like a short sleeve)
    o = sheet("chrx_chiton", G, True, dead=lambda i, j: (np.abs(np.cos(ph[i])) > 0.74) & (z[j] < -32.5) & (z[j] > -51))
    row = np.tile(np.arange(rows), seg)
    pin = np.maximum(row < 2, (row < yoke) & (np.abs(G.reshape(-1, 3)[:, 0]) > 9.0)).astype(float)      # the neckline, and the shoulder seams
    # and a belt: without one the linen climbs a little with every step (Blender takes the fourth power of these)
    pin = np.maximum(pin, 0.85 * np.exp(-((np.tile(z, seg) + 54.0) / 1.6) ** 2))
    pin = np.maximum(pin, 0.60 * np.exp(-((np.tile(z, seg) + 92.0) / 11.0) ** 2))
    # (weighted like his skin, so that what lies on the shoulder goes with the shoulder)
    simulate(o, rig, pin, ["pelvis", "spine", "chest"] + ARMS, last, 0.34, 0.05, quality, neck=True)
    return o


def himation(rig, last, seg, rows, quality, free=False):
    """The mantle: a loop from the left shoulder, under the right arm and back, hung in deep slanting folds.
    free: his left arm comes out of it too, below where it goes over the shoulder."""
    a = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    c, s = np.cos(a), np.sin(a)
    left = 0.5 + 0.5 * c                                     # 1 over his left shoulder, 0 under his right arm
    top = -37.0 + 24.0 * sstep(0.08, 0.80, left)
    hem = -139.0 + 5.0 * np.sin(a - 0.5) + 4 * c
    v = np.linspace(0, 1, rows)
    Z = top[:, None] + (hem - top)[:, None] * v[None]
    # the top edge lies close; lower down there is far more cloth than body
    rx0, ry0 = np.where(c > 0, 24.5, 19.6), 15.2 + 0 * a
    # over the shoulder the edge runs in toward the neck
    inn = sstep(-23, -15, top)
    rx0 = rx0 - 8.5 * inn
    grow = sstep(0.0, 0.18, v)[None]
    wide = np.where(c > 0, 29.0, 22.0)[:, None] + 6.0 * v[None]
    if free:
        # (below the opening it lies in against his waist, and widens again from there)
        low = 17.5 + (22.0 + 6.0 * v[None] - 17.5) * sstep(-52, -92, Z)
        wide = np.where((c > 0)[:, None], 27.0 + (low - 27.0) * sstep(-30, -48, Z), wide)
    RX = rx0[:, None] * (1 - grow) + wide * grow
    RY = ry0[:, None] * (1 - grow) + (18.0 + 14.0 * v[None]) * grow
    slant = 23 * a[:, None] + 2.4 * v[None] * np.sin(a)[:, None] * 3 + 0.9 * np.sin(2 * a)[:, None]
    pl = 1 + (0.105 * np.sin(slant) + 0.03 * np.sin(2.3 * slant + 1)) * sstep(0.0, 0.12, v)[None]
    if free:                                                 # folds that differ, some deep, some hardly there, and wander
        b_ = a[:, None] + 0.07 * np.sin(2 * a + 1)[:, None] * v[None] + 0.05 * np.sin(5 * a)[:, None] * v[None] ** 2
        deep = 0.085 + 0.045 * np.sin(3 * a + 0.6) + 0.030 * np.sin(8 * a + 2)
        pl = 1 + deep[:, None] * (0.75 * np.sin(17 * b_ + 1.9 * np.sin(3 * b_ + 0.5)) + 0.40 * np.sin(29 * b_ + 2.3 * np.sin(4 * b_ + 1))) * sstep(0.0, 0.12, v)[None]
    G = np.stack([c[:, None] * RX * pl, 4.8 + s[:, None] * RY * pl, Z], -1)
    o = sheet("chrx_himation", G, True, dead=(lambda i, j: (c[i] > 0.80) & (Z[i, j] < -25.0) & (Z[i, j] > -52.0)) if free else None)
    pin = np.broadcast_to(sstep(0.030, 0.010, v)[None], G.shape[:2])
    # held, loosely, round the hips by the arm inside it, or it too would ride up as he goes
    pin = np.maximum(pin, (0.50 if free else 0.66) * np.exp(-((Z + 72.0) / 8.0) ** 2)).reshape(-1)
    simulate(o, rig, pin, ["pelvis", "spine", "chest", "L_clav"], last, 0.50 if free else 0.58, 0.12 if free else 0.22, quality, tension=16.0)
    return o


def tail(rig, last, n, k, quality):
    """The mantle's free end, thrown back over the left shoulder and hanging behind him."""
    u, v = np.linspace(-1, 1, n), np.linspace(0, 1, k)
    U, V = np.meshgrid(u, v, indexing="ij")
    x = 9.5 + 9.5 * U * (0.62 + 0.38 * V) + 0.8 * np.sin(U * 13)
    y = 2.0 + 15.0 * sstep(0, 0.16, V) + 3.0 * V + 1.2 * np.sin(U * 13 + 1) * sstep(0.02, 0.2, V)
    z = -13.0 - 1.0 * np.abs(U) ** 2 * 3 - 78.0 * np.maximum(V - 0.07, 0) - 5 * V * U
    o = sheet("chrx_tail", np.stack([x, y, z], -1), False)
    pin = (V < 0.10).astype(float).reshape(-1)
    simulate(o, rig, pin, ["chest", "L_clav"], last, 0.26, 0.2, quality)
    return o


def wool(name, base, shade, edge=None, weave=9.0, rough=0.9, pleat=0.0, through=0.25, wet=None):
    """Cloth: thread, slubs, uneven dye, light coming through where it is one layer thick; a woven border at the hem
    (edge: from, to, colour, in cm up the cloth) and, by height off the ground, what the sea has soaked."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    import shore
    Sh, nt = shore.Sh, m.node_tree
    at = N.new("ShaderNodeAttribute")
    at.attribute_name = "cuv"
    uv = Sh(nt, at.outputs["Vector"])
    x, y, _ = uv.xyz()
    n1, n2 = shore.noise(nt, uv, 0.16, 5.0), shore.noise(nt, uv.v("MULTIPLY", (3.0, 0.35, 1.0)), 0.9, 4.0)
    rgb = lambda c: tuple(float(q) for q in S.srgb(c))
    col = shore.mix(nt, ((n1 - 0.3) * 1.7).clamp(), rgb(base), rgb(shade))
    col = shore.mix(nt, ((n2 - 0.5) * 1.6).clamp() * 0.5, col, rgb(shade))
    for lo, hi, c in edge or ():
        k = y.m("GREATER_THAN", lo) * y.m("LESS_THAN", hi)
        col = shore.mix(nt, k, col, rgb(c))
    ro = None
    if wet:
        z = Sh(nt, N.new("ShaderNodeNewGeometry").outputs["Position"]).xyz()[2]
        w = ((wet - z + (shore.noise(nt, uv, 0.12, 4.0) - 0.5) * 0.22) * 9.0).clamp()
        col = shore.mix(nt, w * 0.72, col, tuple(q * 0.28 for q in rgb(shade)))
        ro = rough - w * 0.5
    L.new(col.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    if ro:
        L.new(ro.s, b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.18
    b.inputs["Sheen Weight"].default_value, b.inputs["Sheen Roughness"].default_value = 0.35, 0.45
    t = 2 * math.pi * weave / 2
    h = (x * t).m("SINE") * (y * t).m("SINE") * 0.5 + n2 * 1.6
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.35, 0.0009
    L.new(h.s, bp.inputs["Height"])
    if pleat:
        q = N.new("ShaderNodeBump")
        q.inputs["Distance"].default_value = 0.0022
        L.new((((y - 6.0) / 30.0).clamp() * 0.42 + 0.06).s, q.inputs["Strength"])         # hardly any at the neck
        L.new((x * (math.pi / pleat) + (y * 0.09).m("SINE") * 0.9 + n1 * 3.0).m("SINE").m("ABSOLUTE").s, q.inputs["Height"])
        L.new(q.outputs[0], bp.inputs["Normal"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    tr, mx = N.new("ShaderNodeBsdfTranslucent"), N.new("ShaderNodeMixShader")
    L.new(col.s, tr.inputs[0])
    L.new(bp.outputs[0], tr.inputs["Normal"])
    mx.inputs[0].default_value = through
    L.new(b.outputs[0], mx.inputs[1])
    L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs[0])
    return m


# ---------------------------------------------------------------- strands

def grow(name, P, Nr, w, count, locks, length, K, grav, wind, mat, seed, radius, stiff=0.35, wave=0.35, clump=0.75, flow=(0, 0, 0), fly=0.05, uneven=0.0):
    """Strands from skin points P (normals Nr, chance w): each sets out along the skin, then bends to weight and wind,
    is kept off his body, and draws in toward the lock it belongs to. All in his rest space, cm.
    uneven: how much the locks differ in length; their strands then end all along them, so that they thin to a point."""
    rng = np.random.default_rng(seed)
    p = w / w.sum()
    r = rng.choice(len(P), count, p=p)
    c = rng.choice(len(P), locks, p=p)
    R, NN = P[r] + rng.normal(0, 0.06, (count, 3)), Nr[r]
    own = np.concatenate([((R[i:i + 2000, None] - P[c][None]) ** 2).sum(-1).argmin(1) for i in range(0, count, 2000)])
    E = dict(S.NEUTRAL)
    field = lambda q: S.field(q.astype(np.float32), E, False)
    unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
    lj = rng.normal(0, 1, (locks, 3))

    def run(p0, n0, L, jit, ph, gust):
        q, d, out = p0.copy(), unit(n0 * 0.75 + np.array(flow) + 0.16 * jit), [p0.copy()]
        side = unit(np.cross(n0, np.array(grav) + 1e-3))
        for j in range(1, K):
            v = j / (K - 1)
            pull = unit(np.array(grav) + np.array(wind) * gust[:, None] * (0.45 + 0.75 * v) + 0.10 * jit)
            d = unit(d * (1 - stiff) + pull * stiff + side * (wave * 0.33 * np.cos(ph + v * 9.5))[:, None])
            q = q + d * (L / (K - 1))[:, None]
            s = field(q)
            low = s < 0.12 + 0.25 * min(1, v * 4)
            if low.any():
                g = S.grad(field, q[low].astype(np.float32))
                q[low] += unit(g) * (0.12 + 0.25 * min(1, v * 4) - s[low])[:, None]
            out.append(q.copy())
        return np.stack(out, 1)
    lnL = length(P[c]) * (0.75 + 0.5 * rng.random(locks))
    phase = rng.random(locks) * 6.28
    gust = 0.75 + 0.5 * rng.random(locks)
    lnS = length(R) * (0.7 + 0.5 * rng.random(count))
    if uneven:
        lnL = lnL * np.exp(uneven * rng.normal(0, 1, locks)).clip(0.45, 1.75)
        lnS = lnL[own] * (0.35 + 0.70 * rng.random(count) ** 0.7)
    C = run(P[c], Nr[c], lnL, lj, phase, gust)
    A = run(R, NN, lnS, lj[own] * 0.7 + rng.normal(0, 0.5, (count, 3)), phase[own], gust[own] * (0.85 + 0.3 * rng.random(count)))
    v = np.linspace(0, 1, K)[None, :, None]
    k = clump * sstep(0.05, 0.75, v)
    stray = (rng.random(count) < fly)[:, None, None]
    C = C[own]
    if uneven:                                      # a short strand draws in to the part of the lock that it reaches
        at = np.clip(v[..., 0] * (lnS / lnL[own])[:, None], 0, 1) * (K - 1)
        i0 = np.minimum(at.astype(int), K - 2)
        fr, n_ = (at - i0)[..., None], np.arange(count)[:, None]
        C = C[n_, i0] * (1 - fr) + C[n_, i0 + 1] * fr
    X = A * (1 - k * ~stray) + (C + (R - P[c][own])[:, None] * (1 - v) * 0.55) * k * ~stray
    return D.curves(name, X, radius, mat, taper=0.25)


def groom(o, rig, dens, blow=1.0):
    """His hair and beard, as they lie for the way he holds his head now; blow: how much of the wind is in them."""
    P = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", P)
    P = S.from_world(P.reshape(-1, 3))
    N = np.empty(len(P) * 3, np.float32)
    o.data.vertices.foreach_get("normal", N)
    N = N.reshape(-1, 3)
    hd = np.nonzero((P[:, 2] > -14) & (np.abs(P[:, 0]) < 9))[0]
    ar = np.zeros(len(P))
    for p in o.data.polygons:
        if p.center.z > S.EYE_Z - 0.15:
            for v in p.vertices:
                ar[v] += p.area / len(p.vertices)
    Q, Nr, ar = P[hd], N[hd], ar[hd]
    # down and downwind, as his bowed head feels them
    M = (rig.matrix_world @ rig.pose.bones["head"].matrix @ rig.data.bones["head"].matrix_local.inverted()).to_3x3().inverted()
    g, w = np.array(M @ Vector((0, 0, -1))), np.array(M @ WIND.normalized()) * blow
    # (warmer than grey hair is: the evening sky that fills his shadow side is violet, and turns true grey blue)
    grey = D.hair_material("chrx_hair", "#7d6a52", "#ead9bd", 0.5, 0.25)
    white = D.hair_material("chrx_beard", "#93806a", "#f3e6cf", 0.5, 0.25)
    for m in (grey, white):                      # against the sun, old hair lights up from behind
        N, L = m.node_tree.nodes, m.node_tree.links
        b, out = (next(n for n in N if n.type == t) for t in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"))
        tr, mx = N.new("ShaderNodeBsdfTranslucent"), N.new("ShaderNodeMixShader")
        tr.inputs[0].default_value, mx.inputs[0].default_value = (1.0, 0.86, 0.68, 1), 0.30
        L.new(b.outputs[0], mx.inputs[1])
        L.new(tr.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], out.inputs[0])
    n = lambda k: int(k * dens)
    bm, sm = beard_mask(Q) * ar, scalp_mask(Q) * ar
    st = (Q[:, 2] > -6.7) & (np.abs(Q[:, 0]) < 2.9) & (Q[:, 1] < -7.0)
    ln = lambda q: np.interp(q[:, 2], [-11, -8, -4, 1], [15.5, 14.5, 7.0, 3.0]) * (1 - 0.35 * sstep(2, 6, np.abs(q[:, 0])))
    out = [grow("chrx_beard", Q, Nr, bm * ~st + 1e-12, n(17000), 210, ln, 16, g, w * 0.62, white, 3, 0.00024 if dens < 1 else 0.00015, wave=0.75, clump=0.74, flow=0.7 * g, fly=0.12,
                uneven=0.24),
           grow("chrx_stache", Q, Nr, bm * st + 1e-12, n(3000), 36, lambda q: 4.6 + 0 * q[:, 0], 10, g, w * 0.35, white, 4, 0.00024,
                wave=0.3, clump=0.6, flow=0.5 * g)]
    # combed back off the face by the wind he walks into, so his profile stands clear
    hl = lambda q: np.interp(q[:, 2], [-8, -3, 4, 10], [15.0, 16.0, 15.0, 11.0]) * (0.62 + 0.50 * sstep(-3, 6, q[:, 1]))
    back = np.array((0.0, 1.0, 0.0))
    out.append(grow("chrx_hair", Q, Nr, sm + 1e-12, n(19000), 230, hl, 18, g, w * 1.05 + back * 0.30, grey, 5, 0.00024 if dens < 1 else 0.00014, wave=0.8, clump=0.80,
                    flow=0.35 * w + 0.7 * back + 0.25 * g, fly=0.16, uneven=0.34))
    return out


# ---------------------------------------------------------------- staff and wool

def staff_at(rig, tip):
    """Where the staff is: its foot where the walk has put it, leaning through his closed hand."""
    B, W = rig.pose.bones, rig.matrix_world
    pts = [W @ B[f"R_{f}{k}"].head for f in ("index", "middle", "ring", "pinky") for k in (1, 3)]
    grip = (sum(pts, Vector()) / len(pts)).lerp(W @ B["R_middle3"].tail, 0.30)
    tip = Vector(tip) - Vector((0, 0, 0.02))
    q = Vector((0, 0, 1)).rotation_difference((grip - tip).normalized())
    return Matrix.Translation(tip) @ q.to_matrix().to_4x4()


def air(f, act):
    """How much of the wind there is at frame f: all of it, until his prayer is heard; then, in two breaths, none."""
    return 1.0 if act != "pray" else 1 - 0.62 * float(sstep(DROP, DROP + 20, f)) - 0.38 * float(sstep(DROP + 22, STILL, f))


def breeze(f, act="walk"):
    """How fast the air goes past the ribbons at frame f, m/s (enough to carry them over his bowed head)."""
    s = 4.1 * (0.60 + 0.40 * gust(f / 24))
    if act == "pray":
        s += 2.0 * float(sstep(STIR, STIR + 10, f) * sstep(DROP + 6, DROP - 6, f))
    return s * air(f, act)


def ribbons(staffs, heads, first, act):
    """Both ribbons through a run of frames, given the matrices of the staff and of his head, which they must not go
    through: each (frames, points along, two across, 3)."""
    S_, H_ = np.array(staffs, float), np.array(heads, float)
    skull = np.append(S.to_world(D.SK[None])[0], 1)

    def of(A, f):
        q = min(max(f - first, 0), len(A) - 1)
        i = min(int(q), len(A) - 2)
        return A[i] + (A[i + 1] - A[i]) * (q - i)
    return [X.transpose(0, 2, 1, 3) for X in ribbon_sim.pair(lambda f: of(S_, f), tuple(WIND), lambda f: breeze(f, act), range(first, first + len(S_)),
                                                             ball=lambda f: ((of(H_, f) @ skull)[:3], 0.128))]


def staff(near=False):
    """Apollo's golden staff, its top bound in wool, with two ribbons; standing on the origin of its own space.
    near: for a close shot, with the wool as fine as wool is."""
    L, n, k = 1.86, 700, 28
    gold = D.mat("chrx_gold", "#b98436", 0.30, 1.0)[0]
    z = np.linspace(0, L, n)
    r = 0.0125 + 0.0006 * np.sin(z * 31) + 0.004 * np.exp(-((z - 0.02) / 0.02) ** 2)
    for c, h, w in ((1.50, 0.006, 0.010), (1.53, 0.004, 0.006), (1.80, 0.006, 0.010), (1.835, 0.017, 0.022)):
        r = r + h * np.exp(-((z - c) / w) ** 2)
    r[-1] = 0.0005
    a = np.linspace(0, 2 * math.pi, k, endpoint=False)
    V = np.stack([(r[:, None] * np.cos(a)).ravel(), (r[:, None] * np.sin(a)).ravel(), np.repeat(z, k)], 1)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(k), indexing="ij")
    F = np.stack([i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j], -1).reshape(-1, 4)

    def mesh(name, V, F, m):
        me = bpy.data.meshes.new(name)
        me.from_pydata(np.asarray(V).tolist(), [], np.asarray(F).tolist())
        me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
        me.materials.append(m)
        o = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(o)
        return o
    out = [mesh("chrx_staff", V, F, gold)]
    # the fillet: one loosely spun strand as thick as a finger, wound round and round, its fibres twisting along it
    # (every frame sends all the fibres to the renderer: from afar, the fine ones cost 1.8 s a frame and nobody saw them)
    rng = np.random.default_rng(12)
    cnt, K, thick = (64000, 13, 0.00012) if near else (9000, 9, 0.00032)
    turns = 13 * 2 * math.pi
    t0, ln = rng.random((cnt, 1)) * 1.04 - 0.04, 0.030 + 0.045 * rng.random((cnt, 1))
    T = np.clip(t0 + ln * np.linspace(0, 1, K), 0, 1)
    ends = np.minimum(1, np.minimum(T, 1 - T) / 0.05) ** 0.5
    deep = 0.0072 * rng.random((cnt, 1)) ** 0.45 * (1 + 0.16 * np.sin(T * 47) + 0.10 * np.sin(T * 113 + 1))
    stray = (rng.random((cnt, 1)) ** 9) * 0.003 * np.sin(np.linspace(0, math.pi, K)) ** 1.5
    spin = rng.random((cnt, 1)) * 2 * math.pi + T * turns * 1.6 + rng.normal(0, 0.25, (cnt, 1)) * np.linspace(-1, 1, K)
    wobble = 0.0005 * np.sin(np.linspace(0, 9, K) + 6.28 * rng.random((cnt, 1)))
    rr = 0.0130 + 0.0040 * ends * np.abs(np.sin(T * 4 * math.pi)) ** 0.7 + (deep + stray) * np.cos(spin) * ends + stray + wobble
    X = np.stack([rr * np.cos(T * turns), rr * np.sin(T * turns), 1.60 + 0.165 * T + deep * np.sin(spin) * ends + wobble], -1)
    hc = D.curves("chrx_fillet", S.from_world(X.reshape(-1, 3)).reshape(cnt, K, 3), thick, D.hair_material("chrx_wool", "#a58a62", "#d8bf94", 0.85, 0.05), taper=0.5)
    out.append(hc)
    m = wool("chrx_ribbonmat", "#a8281e", "#7c1a16", through=0.45)
    for s, length in enumerate(ribbon_sim.LENGTHS):        # (hanging straight; each frame puts them where the wind has them)
        n = ribbon_sim.N
        V = [(-0.02 - ribbon_sim.WIDTH * j, 0, ribbon_sim.TIE - length * i / (n - 1)) for i in range(n) for j in range(2)]
        o = mesh(f"chrx_ribbon{s}", V, [(2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i) for i in range(1, n)], m)
        c = o.data.attributes.new("cuv", "FLOAT_VECTOR", "POINT")
        c.data.foreach_set("vector", np.array([(2.5 * (i % 2), i // 2, 0) for i in range(2 * n)], np.float32).ravel())
        ss = o.modifiers.new("ss", "SUBSURF")
        ss.levels = ss.render_levels = 2
        out.append(o)
    return out


def roll(H, seg, rows):
    """The mantle's rolled upper edge, laid along the simulated one: points (seg, 22, 3) and the length along it."""
    P = H.reshape(seg, rows, 3)[:, 1].astype(float)
    for _ in range(6):
        P = (np.roll(P, 1, 0) + 2 * P + np.roll(P, -1, 0)) / 4
    n, k = len(P), 22
    T = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    out = P - P.mean(0)
    out -= T * (out * T).sum(1)[:, None]
    out /= np.linalg.norm(out, axis=1)[:, None]
    up = np.cross(out, T)
    a = np.linspace(0, 2 * math.pi, k, endpoint=False)
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    r = 0.017 * (1 + 0.30 * np.sin(5 * a[None] + L[:, None] * 34) + 0.18 * np.sin(3 * a[None] - L[:, None] * 21 + 1)) \
        * (1 + 0.22 * np.sin(L * 17 + 0.5) + 0.12 * np.sin(L * 41))[:, None]
    return P[:, None] + out[:, None] * (r * np.cos(a))[..., None] + up[:, None] * (r * np.sin(a) * 1.35)[..., None] + out[:, None] * 0.006, L


def roll_mesh(V, L):
    n, k, _ = V.shape
    a = np.linspace(0, 2 * math.pi, k, endpoint=False)
    i, j = np.meshgrid(np.arange(n), np.arange(k), indexing="ij")
    F = np.stack([i * k + j, i * k + (j + 1) % k, (i + 1) % n * k + (j + 1) % k, (i + 1) % n * k + j], -1).reshape(-1, 4)
    me = bpy.data.meshes.new("chrx_roll")
    me.from_pydata(V.reshape(-1, 3).tolist(), [], F.tolist())
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    c = me.attributes.new("cuv", "FLOAT_VECTOR", "POINT")
    c.data.foreach_set("vector", np.stack([np.repeat(L * 100, k), np.tile(a * 2.5, n) + 30, 0 * np.tile(a, n)], 1).astype(np.float32).ravel())
    o = bpy.data.objects.new("chrx_roll", me)
    bpy.context.scene.collection.objects.link(o)
    return o


# ---------------------------------------------------------------- all of it, over a run of frames

def tuck(I, O, quads, rows):
    """Keep the linen (points I) inside the wool (points O): the two were simulated without knowing of each other. Every
    point of the linen that lies at or beyond the wool, seen from the middle of the body at its height, is drawn in: a
    little at the wool's edges, where both are seen, and well out of the way deep under it."""
    from mathutils.bvhtree import BVHTree
    tree = BVHTree.FromPolygons(O.tolist(), quads)
    # (the linen goes all the way round him at every height; at the shoulders the wool does not)
    zs = np.linspace(max(I[:, 2].min(), 0), I[:, 2].max(), 40)
    mid = np.array([(lambda q: (q.max(0) + q.min(0)) / 2)(I[np.argsort(np.abs(I[:, 2] - z))[:150], :2]) for z in zs])
    cx, cy = np.interp(I[:, 2], zs, mid[:, 0]), np.interp(I[:, 2], zs, mid[:, 1])
    C = np.stack([cx, cy, I[:, 2]], 1)
    D = I - C
    R = np.linalg.norm(D, axis=1)
    D = D / np.maximum(R, 1e-6)[:, None]
    out = I.copy()
    for i in np.nonzero(R > 1e-4)[0]:
        p, _, face, far = tree.ray_cast(C[i].tolist(), D[i].tolist(), 1.0)
        if p is None:
            continue
        v = (face % (rows - 1)) / (rows - 1)
        gap = 0.013 + 0.037 * float(sstep(0.03, 0.13, min(v, 1 - v)))
        if far - gap < R[i] < far + (0.45 if I[i, 2] < 1.05 else 0.28 if I[i, 2] < 1.17 else 0.10):
            out[i] = C[i] + D[i] * max(far - gap, 0.02)
    return out


def off_skin(I, C, quads, rows, gap=0.0065):
    """Lift the linen over neck, chest and shoulders (its top rows) wherever it has sunk into his skin (points C): the
    body it was simulated against is too coarse there."""
    from mathutils.bvhtree import BVHTree
    tree = BVHTree.FromPolygons(C.tolist(), quads)
    out = I.copy()
    for i in np.nonzero(np.arange(len(I)) % rows < 34)[0]:
        p = I[i].tolist()
        q, n, _, d = tree.find_nearest(p, 0.05)
        if q is not None:
            s = (Vector(p) - q).dot(n)
            if s < gap:
                out[i] = np.array(p) + np.array(n) * (gap - s)
    return out


def coords(o, dg=None):
    e = o.evaluated_get(dg) if dg else o
    X = np.empty(len(e.data.vertices) * 3, np.float32)
    e.data.vertices.foreach_get("co", X)
    M = np.array(o.matrix_world, np.float32)
    return X.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


def freeze(o, dg):
    """A plain object holding o as it stands now."""
    if o.type == "CURVES":
        return o
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
    me.transform(o.matrix_world)
    q = bpy.data.objects.new(o.name.replace(P_, "chrw_"), me)
    bpy.context.scene.collection.objects.link(q)
    return q


def cut_away(o, gone):
    """Take out what is always covered: gone says so for points in rest space."""
    import bmesh
    b = bmesh.new()
    b.from_mesh(o.data)
    k = gone(S.from_world(np.array([v.co for v in b.verts])))
    b.verts.ensure_lookup_table()
    bmesh.ops.delete(b, geom=[b.verts[i] for i in np.nonzero(k)[0]], context="VERTS")
    b.to_mesh(o.data)
    b.free()


GALE = 5000.0     # Blender's cloth hardly feels a wind below about a thousand (measured: at 62 a sheet of wool hangs straight)


def gust(t):
    """The strength of the wind at time t (s), about 1: it comes in gusts, with lulls between."""
    s = 0.5 * math.sin(1.15 * t) + 0.35 * math.sin(2.05 * t + 1.3) + 0.25 * math.sin(3.7 * t + 0.4)
    return 1.05 + 0.75 * s


def join_wrists(o, rig):
    """The hands come with a sleeve of forearm that lay at the same depth as his own arm, so that the two broke through
    each other in a ring. Now his arm goes in under the sleeve gradually, and the sleeve's upper end under his skin."""
    for s, sx in (("L", 1), ("R", -1)):
        bn = rig.data.bones[f"{s}_forearm"]
        a, b = np.array(bn.head_local), np.array(bn.tail_local)
        L = np.linalg.norm(b - a)
        u = (b - a) / L
        for ob, sleeve in ((o, False), (bpy.data.objects[f"{OLD}{s}_hand"], True)):
            W = np.empty(len(ob.data.vertices) * 3, np.float32)
            ob.data.vertices.foreach_get("co", W)
            W = W.reshape(-1, 3)
            t = (W - a) @ u / L
            axis = a + (t * L)[:, None] * u
            r = np.linalg.norm(W - axis, axis=1)
            k = 1 - 0.25 * sstep(0.76, 0.52, t) if sleeve else 1 - 0.30 * sstep(0.60, 0.84, t)
            at = (t > 0.4) & (t < 1.2) & (r < 0.045) & (W[:, 0] * sx > 0)
            W[at] = (axis + (W - axis) * k[:, None])[at]
            ob.data.vertices.foreach_set("co", W.astype(np.float32).ravel())
            ob.data.update()


def build(first=66, last=66, draft=False, act="walk"):
    """Bakes frames first..last of what he does ("walk" or "pray"). Returns his objects and the arrays player.Man reads."""
    T = time.time()
    frame = last
    say = lambda s: print(f"{s} {time.time() - T:.1f} s", flush=True)
    sc = lib.reset()
    sc.render.fps = 24
    ch = make_rig()
    rig = ch["rig"]
    o, _ = sculpt_skin(0.75 if draft else 0.42)
    eyes = S.eyes()
    D.brows_lashes(o, dict(S.NEUTRAL))
    skin(o, rig, ["pelvis", "spine", "chest"] + ARMS + LEGS)
    sculpt_hand.replace(rig, OLD, P_, "man")
    join_wrists(o, rig)
    say("SCULPT")
    col = collider(rig)
    staffs = None
    if act == "pray":
        tips, steps, staffs = pray(ch, frame)
    else:
        tips, steps = walk(ch, frame)
    say("ACT")
    q = 5
    seg, rows = 170, 80                 # (a finer mesh hung worse: it caught on the calves and bunched)
    # (walking, he has it hitched up out of the wet; longer, it bagged round the calf he lifts)
    clothes = [chiton(rig, frame, seg, rows, q, -145.0 if act == "pray" else -136.0), himation(rig, frame, seg, rows - 20, q, act == "pray"), tail(rig, frame, 30, 56, q)]
    wd = bpy.data.objects.new("wind", None)
    sc.collection.objects.link(wd)
    bpy.context.view_layer.objects.active = wd
    with bpy.context.temp_override(active_object=wd, object=wd):
        bpy.ops.object.forcefield_toggle()
    wd.field.type, wd.field.strength, wd.field.noise, wd.field.flow = "WIND", 62.0, 1.6, 0.6
    wd.rotation_euler = WIND.to_track_quat("Z", "Y").to_euler()
    for f in range(1, last + 1, 4):
        wd.field.strength = GALE * gust(f / 24) * air(f, act)
        wd.field.keyframe_insert("strength", frame=f)
    quads = [tuple(p.vertices) for p in clothes[1].data.polygons]
    rest = S.from_world(np.array([v.co for v in o.data.vertices]))
    upper = np.nonzero((rest[:, 2] > -48) & (rest[:, 2] < -11))[0]
    new = np.full(len(rest), -1)
    new[upper] = np.arange(len(upper))
    bodyq = [q for q in (tuple(int(new[v]) for v in p.vertices) for p in o.data.polygons) if min(q) >= 0]
    head = lambda: rig.matrix_world @ rig.pose.bones["head"].matrix @ rig.data.bones["head"].matrix_local.inverted()
    kept = {k: [] for k in ("head", "staff", "hip", "chrw_chiton", "chrw_himation", "chrw_tail", "chrw_roll")}
    for f in range(1, last + 1):
        sc.frame_set(f)
        if f < first:
            continue
        dg = bpy.context.evaluated_depsgraph_get()
        L_, H_, T_ = (coords(c, dg) for c in clothes)
        L_ = off_skin(tuck(L_, H_, quads, rows - 20), coords(o, dg)[upper], bodyq, rows)
        R_, along = roll(H_, seg, rows - 20)
        M = staffs[f] if staffs else staff_at(rig, tips[f])
        for k, v in (("head", head()), ("staff", M), ("hip", rig.matrix_world @ rig.pose.bones["pelvis"].head), ("chrw_chiton", L_),
                     ("chrw_himation", H_), ("chrw_tail", T_), ("chrw_roll", R_.reshape(-1, 3))):
            kept[k].append(np.array(v, np.float32))
    say("CLOTH")
    data = {k: np.stack(v) for k, v in kept.items()}
    for s, X in enumerate(ribbons(data["staff"], data["head"], first, act)):
        data[f"chrw_ribbon{s}"] = X.reshape(len(X), -1, 3)
    say("RIBBONS")
    data["frames"] = np.arange(first, last + 1)
    data["steps"] = np.array([(a, b, c, 1 if s == "L" else -1, h) for a, b, c, s, h in steps], float)
    data["tips"] = np.array([tuple(tips[f]) for f in range(first, last + 1)])
    keep = []
    flat = [freeze(c, dg) for c in clothes]
    r = roll_mesh(R_, along)
    red = wool("chrx_himmat", "#8c3324", "#54190f", edge=[(92.0, 93.2, "#c9a567"), (94.5, 99.0, "#2c1210")], through=0.16, wet=0.30)
    lin = wool("chrx_linmat", "#d8c9ac", "#a9967a", weave=16.0, pleat=1.3, through=0.38, wet=0.34)
    for c, m, th in ((flat[0], lin, 0.0012), (flat[1], red, 0.0028), (flat[2], red, 0.0028), (r, red, 0)):
        c.data.materials.clear()
        c.data.materials.append(m)
        c.data.polygons.foreach_set("use_smooth", np.ones(len(c.data.polygons), bool))
        if th:
            so = c.modifiers.new("solidify", "SOLIDIFY")
            so.thickness, so.offset = th, 0.0
        ss = c.modifiers.new("ss", "SUBSURF")
        ss.levels = ss.render_levels = 1 if r is c else 2
        c["follows"] = "baked"
        keep.append(c)
    r.name = "chrw_roll"
    # the head's own things are grown in rest space, and carried to each pose by the player
    if last > STILL and act == "pray":  # and once more as they hang when the wind has gone: the player goes from one to the other
        sc.frame_set(min(last, LOOK[0]))
        data["air"] = np.array([air(f - 5, act) for f in range(first, last + 1)])
        for c in groom(o, rig, 0.35 if draft else 1.0, 0.0):
            X = np.empty(len(c.data.points) * 3, np.float32)
            c.data.position_data.foreach_get("vector", X)
            data["slack_" + c.name.replace(P_, "chrw_")] = X
            bpy.data.objects.remove(c)
        sc.frame_set(TEARS[1])
    hair = groom(o, rig, 0.35 if draft else 1.0)
    say("GROOM")
    for c in hair:
        c["sway"] = 1
    for c in hair + [bpy.data.objects[P_ + "brows"], bpy.data.objects[P_ + "lashes"]] + eyes:
        c["follows"] = "head"
        c.name = c.name.replace(P_, "chrw_")
        c.visible_shadow = not any(k in c.name for k in ("brow", "lash"))
        keep.append(c)
    for c in staff():
        c["follows"] = "baked" if "ribbon" in c.name else "staff"
        c.name = c.name.replace(P_, "chrw_")
        keep.append(c)
    hands = "LR"
    if act == "walk":                   # there his left hand never leaves the mantle
        hands = "R"
        cut_away(o, lambda q: (q[:, 0] > 18.4) & (q[:, 2] < -54) & (q[:, 2] > -84))
    o.name, rig.name = "chrw_bust", "chrw_rig"
    for s in hands:
        h = bpy.data.objects[f"{OLD}{s}_hand"]
        h.name = f"chrw_{s}_hand"
        keep.append(h)
    keep += [o, rig]
    for x in list(bpy.data.objects):
        if x not in keep:
            bpy.data.objects.remove(x)
    for c in keep:
        c["base"] = [v for row in c.matrix_world for v in row]
    say("DONE")
    return keep, data


def portraits(man, f, views):
    import shore
    sc = bpy.context.scene
    hip = Vector(man.d["hip"][man.frames.index(f)].tolist())
    man.pose(f, Vector((-hip.x, -hip.y, 0)))
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.30, 0.27, 0.33, 1), 0.8
    sc.world = w
    for name, d, e, c in (("key", (0.9, -1.0, 0.7), 3.2, (1, 0.8, 0.6)), ("rim", (0.3, 1.0, 0.25), 5.0, (1, 0.62, 0.35))):
        ld = bpy.data.lights.new(name, "SUN")
        ld.energy, ld.color, ld.angle = e, c, 0.03
        x = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(x)
        x.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    V = {"side": ((0, -1, 0.05), 4.6, (0.12, 0, 0.92), 50), "front": ((1, -0.35, 0.08), 4.6, (0.0, 0, 0.92), 50), "back": ((-0.9, -0.5, 0.12), 4.6, (0, 0, 0.92), 50),
         "head": ((0.35, -1, 0.02), 1.5, (0.24, 0, 1.42), 85), "profile": ((0, -1, 0.0), 1.5, (0.24, 0, 1.42), 85), "feet": ((0.25, -1, 0.25), 1.6, (0.0, 0, 0.12), 60),
         "hand": ((0.2, -1, 0.1), 1.3, (0.50, 0, 1.15), 85)}
    shore.setup(sc, (560, 760), 16)
    sc.view_settings.exposure = 0
    cd = bpy.data.cameras.new("c")
    cam = bpy.data.objects.new("c", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    argv = sys.argv
    out = argv[argv.index("--looks") + 1] if "--looks" in argv else os.path.join(ROOT, "renders", "iliad", "shore")
    os.makedirs(out, exist_ok=True)
    for v in views:
        d, dist, at, lens = V[v]
        d = Vector(d).normalized()
        cam.location, cd.lens = Vector(at) + d * dist, lens
        cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"look_{v}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    a, b = (int(v) for v in (opt("--frames", "66:66") + ":").split(":")[:2])
    act_, GALE = opt("--act", "walk"), float(opt("--gale", GALE))
    kept, data = build(a, b, "--draft" in argv, act_)
    path = opt("--save", os.path.join(ROOT, "renders", "cache", f"chryses_{act_}.blend"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.data.libraries.write(path, set(kept), fake_user=True)
    np.savez(path[:-6] + ".npz", **data)
    if "--look" in argv:
        import player
        portraits(player.Man(path, kept), b, opt("--look", "side").split(","))
        print("LOOKED", flush=True)
