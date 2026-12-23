"""The three men of Episode 1, scene 9, besides Achilles; always from behind or from some way off.

    hera, herb   the two heralds: older men, long linen and a dark wool mantle, a plain staff in the right hand. They stand
                 before Achilles, ashamed, and later walk away with Briseis between them.
    patr         Patroclus: a strong man of about thirty, 1.75 m, upright; short dark hair and beard, a knee-length ochre
                 wool tunic with a belt, bare arms, legs and feet. (Red and fair hair belong to Achilles.)

    blender -b --factory-startup -P scripts/iliad/men.py -- --who hera --act stand|walk|sit|hold [--frames 60:90] [--draft] [--look front,back,side,yard]
bakes those frames into renders/cache/<who>_<act>.blend and .npz (walking or looking toward +X on z = 0) and, with --look,
renders tests into renders/iliad/men/. In a scene they are briseis.Woman(path), as she is.

The heralds are Chryses' body in Chryses' clothes, dyed and combed otherwise; the walk is hers (briseis.walk), made older or
stronger. Nothing in chryses_real.py or scripts/cast is changed.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "cast")]
import chryses_real as CR
import sculpt as S
import sculpt_dress as D
import sculpt_hector as SH
_kit = {k: getattr(S, k) for k in ("EX", "EY", "EZ", "ER", "EW", "LID", "LIDS", "LIPS", "IRIS", "head", "body", "lip_curves", "paint", "skin_material", "HAIR_Z")}
_brow, _lash, _skull = dict(D.BROW), D.LASH, (D.SK, D.SR)
_own = {k: getattr(CR, k) for k in ("SHO", "ELB", "WRI", "HIP", "KNEE", "ANK", "TOE", "STRIDE", "body", "paint")}
import briseis as B                         # (sets the kit up for herself: what was there before is put back below)
import lib, sculpt_hand
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

for k_, v_ in _kit.items():
    setattr(S, k_, v_)
for k_, v_ in _own.items():
    setattr(CR, k_, v_)
D.BROW.clear()
D.BROW.update(_brow)
D.LASH, (D.SK, D.SR) = _lash, _skull

WHO = {
    "hera": dict(size=0.99, bow=(5, 7, 14, 25, 33), walkbow=(5, 6, 11, 18, 22), stride=0.96, girth=0.0, linen=("#8f8069", "#6a5c49"), mantle=("#5a4b42", "#392e28"), edge="#8a7150",
                 hair=("#6d655c", "#c9c0b2"), beard=("#77706a", "#d9d1c4"), wood="#4a3524", seed=0),
    "herb": dict(size=0.94, bow=(4, 6, 12, 28, 37), walkbow=(5, 7, 12, 20, 25), stride=0.94, girth=1.6, linen=("#7d7466", "#585045"), mantle=("#4b525b", "#2e343b"), edge="#837c6c",
                 hair=("#33291f", "#857767"), beard=("#3c3128", "#9a8c7a"), wood="#3c2e22", seed=5),
    "patr": dict(size=1.02, bow=(1, 1, 2, 7, 10), walkbow=(2, 2, 3, 8, 11), stride=1.18, girth=0.0, wool=("#94866f", "#6f6250"), edge="#3a2a1c", seed=2),
}


# ---------------------------------------------------------------- Patroclus' body

P_SHO, P_ELB, P_WRI = (19.8, 3.2, -22.6), (23.4, 4.4, -50.5), (25.2, 2.2, -75.0)
P_HIP, P_KNEE = (10.4, 1.5, -72.5), (11.0, 0.0, -110.3)


def strong(Q, arms=True):
    d = cone(Q, (0, 2.0, -4.0), (0, 3.4, -20.0), 5.4, 6.2)
    d = smin(d, cone(Q, (2.0, 5.0, -11.0), (15.5, 4.2, -20.5), 2.5, 3.2), 3.0)
    d = smin(d, cone(Q, (0, 3.6, -24.0), (14.5, 3.0, -23.0), 7.0, 5.4), 2.5)
    d = smin(d, ellipsoid(Q, (0, 3.6, -36.0), (16.0, 9.6, 16.0)), 3.0)
    d = smin(d, ellipsoid(Q, (8.0, -3.6, -31.0), (7.6, 4.0, 6.0)), 2.6)
    d = smin(d, ellipsoid(Q, (0, 3.2, -53.0), (12.6, 8.4, 13.0)), 3.5)
    d = smin(d, ellipsoid(Q, (0, 3.0, -67.0), (14.6, 9.6, 10.5)), 3.0)
    d = smin(d, ellipsoid(Q, (6.6, 7.8, -73.0), (7.4, 6.4, 7.6)), 2.6)
    d = smin(d, chain(Q, [P_HIP, (11.0, 0.2, -92.0), P_KNEE], [9.0, 7.8, 5.2], 1.5), 2.5)
    d = smin(d, chain(Q, curve([P_KNEE, (11.0, 2.6, -118.0), (11.2, 3.8, -126.0), (11.2, 3.4, -138.0), (11.2, 2.9, -149.0)], 13),
                      list(np.interp(np.linspace(0, 1, 13), [0, 0.22, 0.45, 0.72, 1], [4.9, 5.2, 5.0, 3.2, 2.6]))), 1.2)
    d = smin(d, ellipsoid(Q, (13.0, 5.6, -122.5), (2.6, 2.6, 6.4)), 1.6)              # calf
    d = smin(d, ellipsoid(Q, (8.9, 5.8, -124.0), (2.4, 2.6, 6.8)), 1.6)
    d = smin(d, ball(Q, (11.0, -3.6, -110.5), 2.8), 1.6)
    d = smin(d, chain(Q, curve([(11.2, 6.0, -133.0), (11.2, 6.5, -142.0), (11.2, 6.7, -148.0), (11.2, 7.9, -153.5)], 9), list(np.linspace(0.9, 1.6, 9))), 2.2)
    d = smin(d, CR.foot(Q), 1.8)
    if arms:                                                         # joined to him at the shoulder only: where arm and side touched, the skin between them was a web when he raised it
        a = chain(Q, [P_SHO, (21.6, 3.8, -37.0), P_ELB, (24.6, 3.4, -58.5), (25.0, 2.6, -68.0), P_WRI], [4.3, 4.0, 3.4, 3.6, 2.7, 2.4], 1.2)
        a = smin(a, ellipsoid(Q, (20.0, 3.2, -26.0), (5.2, 5.6, 7.2), -0.1), 2.0)
        a = smin(a, ellipsoid(Q, (21.2, 1.0, -37.0), (3.1, 3.0, 6.6)), 1.3)
        a = smin(a, ellipsoid(Q, (22.0, 6.4, -36.0), (3.1, 2.6, 7.6)), 1.3)
        a = smin(a, ellipsoid(Q, (25.0, 2.6, -57.0), (2.9, 3.2, 6.6)), 1.3)
        low = sstep(-27.5, -33.0, Q[:, 2])
        d = d + 1.3 * low * sstep(9.0, 15.0, np.abs(Q[:, 0])) * (Q[:, 2] > -80)          # (and his side a little in, to leave room)
        d = smin(d, a, 2.4 - 2.3 * low)
    return d


def short_scalp(P):
    a = np.arctan2(np.abs(P[:, 0]), -(P[:, 1] - 0.9))
    ear = np.exp(-(((np.abs(P[:, 0]) - 7.7) / 1.2) ** 2 + ((P[:, 1] - 1.2) / 2.0) ** 2 + ((P[:, 2] + 1.2) / 3.2) ** 2))
    return sstep(-0.2, 0.7, P[:, 2] - S.HAIR_Z(a)) * (1 - np.clip(1.6 * ear, 0, 1)) * (P[:, 2] > -9)


def cropped(o, dens):
    """His hair and beard: short thick locks, a little curl."""
    n = len(o.data.vertices)
    P, N, ar = np.empty(n * 3, np.float32), np.empty(n * 3, np.float32), np.zeros(n)
    o.data.vertices.foreach_get("co", P)
    o.data.vertices.foreach_get("normal", N)
    P, N = S.from_world(P.reshape(-1, 3)), N.reshape(-1, 3)
    for p in o.data.polygons:
        if p.center.z > S.EYE_Z - 0.15:
            for v in p.vertices:
                ar[v] += p.area / len(p.vertices)
    g, m = np.array((0, 0.25, -1.0)), D.hair_material("patx_hair", "#150e09", "#4a3222", 0.5, 0.15)
    r = 0.00022 / math.sqrt(dens)
    return [CR.grow("patx_hair", P, N, ar * short_scalp(P) + 1e-12, int(24000 * dens), 420, lambda q: np.interp(q[:, 2], [-8, 0, 8], [5.0, 6.0, 6.5]), 12, g, np.array((0.2, 0.25, 0)), m, 7, r,
                    wave=1.0, clump=0.62, stiff=0.18, flow=(0, 0.45, -0.60), fly=0.03, uneven=0.15),
            CR.grow("patx_beard", P, N, ar * SH.beard_mask(P) + 1e-12, int(9000 * dens), 200, lambda q: 2.4 + 0 * q[:, 0], 8, g, np.array((0, 0, 0)), m, 8, r, wave=0.8, clump=0.55, fly=0.08)]


# ---------------------------------------------------------------- Patroclus on the sand

def sit(ch, last, down=(30, 74), low=0.060):
    """He goes down from standing (so that the tunic comes down with him) and stays: knees up, his left hand on the sand
    behind him, his right forearm over the knee. low: how high his hip joints are then. Only to be seen from behind and
    his left (--look yard): at the front and the right side the skirt has ridden up and doesn't cover him."""
    import hand, shots
    rig, bones = ch["rig"], ch["rig"].pose.bones
    rig.rotation_euler = (0, 0, math.radians(90))
    for pb in bones:
        pb.rotation_mode = "QUATERNION"
    bpy.context.view_layer.update()
    for pb in bones:
        pb.keyframe_insert("rotation_quaternion", frame=1)
    bones["pelvis"].keyframe_insert("location", frame=1)
    fingers = [pb for pb in bones if any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb"))]
    hips, joint = shots.wpos(ch, "pelvis").copy(), shots.wpos(ch, "L_thigh").copy()
    drop = joint.z - low
    foot = {"L": Vector((0.40, 0.135, 0.082)), "R": Vector((0.52, -0.150, 0.082))}
    lie = lambda a, b, e: a + (b - a) * e

    def leg(s, sx):
        """(as CR.leg, but the knee goes up and a little out, however he sits)"""
        thigh, shin = bones[f"{s}_thigh"].bone.length, bones[f"{s}_shin"].bone.length
        A, H = shots.to_arm(ch, foot[s]), bones[f"{s}_thigh"].head.copy()
        d = A - H
        far, dn = min(d.length, (thigh + shin) * 0.9995), d.normalized()
        knee = Vector((sx * 0.16, -0.35, 1.0))
        knee = (knee - dn * knee.dot(dn)).normalized()
        c = (thigh ** 2 + far ** 2 - shin ** 2) / (2 * thigh * far)
        K = H + dn * thigh * c + knee * thigh * math.sqrt(max(1 - c * c, 0))
        for b, v in (("thigh", K - H), ("shin", H + dn * far - K)):
            pb = bones[f"{s}_{b}"]
            r = pb.bone.tail_local - pb.bone.head_local
            CR.turned(pb, r.rotation_difference(v).to_matrix())
        out = Matrix.Rotation(sx * 0.22, 3, "Z")
        CR.turned(bones[f"{s}_foot"], out)
        CR.turned(bones[f"{s}_toes"], out)

    for f in range(B.SETTLE, last + 1):
        e = float(sstep(*down, f))
        for pb in bones:
            pb.scale = (1, 1, 1)
            if pb.name != "pelvis":
                pb.location = (0, 0, 0)
        T = lambda yaw, bow: Matrix.Rotation(math.radians(yaw * e), 3, "Z") @ Matrix.Rotation(math.radians(bow * e + 14 * math.sin(math.pi * e)), 3, "X")
        breath = 0.7 * math.sin(f * 0.083)
        CR.turned(bones["pelvis"], T(0, -24), shots.to_arm(ch, Vector((lie(foot["L"].x - 0.02, 0.0, e), 0.0, hips.z - 0.03 - (drop - 0.03) * e))))
        CR.turned(bones["spine"], T(1, -8))
        CR.turned(bones["chest"], T(-3, 12 + breath))
        CR.turned(bones["neck"], T(-6, 16))
        CR.turned(bones["head"], T(-9, 6 + breath))
        for s, sx in (("L", 1), ("R", -1)):
            leg(s, sx)
        hang = lambda s, k: shots.wpos(ch, f"{s}_upperarm") + Vector((0.03, 0.08 * k, -0.53))
        knee = shots.wpos(ch, "R_shin")
        shots.reach(ch, "R", lie(hang("R", -1), knee + Vector((0.13, 0.03, 0.045)), e), pole_world=(-0.3, -0.8, -0.6), hand_dir=lie(Vector((0.16, 0.05, -1)), Vector((0.75, 0.10, -0.65)), e))
        shots.reach(ch, "L", lie(hang("L", 1), Vector((-0.20, 0.33, 0.060)), e), pole_world=(-1, 0.45, 0.1), hand_dir=lie(Vector((0.16, -0.05, -1)), Vector((-0.55, 0.62, -0.20)), e))
        for pb in bones:
            if pb not in fingers:
                pb.keyframe_insert("rotation_quaternion", frame=f)
        bones["pelvis"].keyframe_insert("location", frame=f)
    hand.pose_hand(ch, "R", 0.28, fingers=(0.20, 0.27, 0.33, 0.38))
    hand.pose_hand(ch, "L", 0.06)
    for pb in fingers:
        pb.keyframe_insert("rotation_quaternion", frame=B.SETTLE)
    return [(1.0, 0.0, 0.0, 0.0, 0.0)]


def spread(X, seg, rows, tied, floor=0.004):
    """The seated skirt, let down: what the simulation has hanging under the ground is laid out on it, away from him, in folds;
    and between belt and ground it falls outward, not like the side of a barrel. X: the tunic's points; tied: the belt's row."""
    G = X.reshape(seg, rows, 3).astype(float).copy()
    mid = G[:, tied, :2].mean(0)
    z = G[:, :, 2]
    under = (z < floor) & (np.arange(rows)[None] > tied + 2)
    has = under.any(1)
    first = np.where(has, under.argmax(1), rows - 1)
    ring = lambda v, k: np.stack([np.roll(v, i, 0) for i in range(-k, k + 1)]).mean(0)
    w = ring(has.astype(float), 5) * has
    ph = np.arange(seg) / seg * 2 * math.pi
    lens = np.linalg.norm(np.diff(G, axis=1), axis=2)
    at = G[np.arange(seg), first, :2]
    d = ring(at - mid, 4)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
    for i in np.nonzero(has)[0]:
        j0 = first[i]
        u = np.clip((np.arange(tied, j0 + 1) - tied) / max(j0 - tied, 1), 0, 1)
        G[i, tied:j0 + 1, :2] += d[i] * (0.055 * w[i] * u ** 1.7 * (1 + 0.45 * math.sin(9 * ph[i] + 1)))[:, None]
        base = G[i, j0, :2].copy()
        s = np.concatenate([[0], np.cumsum(lens[i, j0:])])
        a = 0.55 * math.sin(6 * ph[i] + 0.8) * np.clip(s / 0.2, 0, 1)
        out = np.stack([d[i, 0] * np.cos(a) - d[i, 1] * np.sin(a), d[i, 0] * np.sin(a) + d[i, 1] * np.cos(a)], 1)
        G[i, j0:, :2] = base + out * (s * (0.36 + 0.09 * math.sin(5 * ph[i]) + 0.05 * math.sin(13 * ph[i] + 1)) * w[i])[:, None]
        rise = 0.5 + 0.5 * np.sin(23 * ph[i] + 2.5 * math.sin(4 * ph[i]) + 9 * s)
        G[i, j0:, 2] = floor + 0.026 * rise * np.exp(-s / 0.22) + 0.012 * (0.5 + 0.5 * np.sin(38 * s + 5 * ph[i] + 2 * math.sin(11 * ph[i]))) * np.clip(s / 0.04, 0, 1)
    return G.reshape(-1, 3).astype(np.float32)


def hold(ch, last, wrist=(0.425, 0.215, 1.07)):
    """Standing, his left hand round the upper arm of someone a step before him, his head turned down to her. (After
    briseis.walk has keyed him standing.) wrist: ahead, to his left, up."""
    import hand, shots
    sc, bones = bpy.context.scene, ch["rig"].pose.bones
    arm = [bones[f"L_{b}"] for b in ("clav", "upperarm", "forearm", "hand")]
    for f in [1, B.SETTLE] + list(range(B.STEP0, last + 1)):
        if f == 1:
            continue
        sc.frame_set(f)
        bpy.context.view_layer.update()
        T = lambda yaw, bow: Matrix.Rotation(math.radians(yaw), 3, "Z") @ Matrix.Rotation(math.radians(bow), 3, "X")
        CR.turned(bones["neck"], T(3, 15))
        CR.turned(bones["head"], T(6, 25))
        shots.reach(ch, "L", Vector(wrist), pole_world=(-0.5, 0.45, -1), hand_dir=(1, -0.16, -0.05))
        for pb in arm + [bones["neck"], bones["head"]]:
            pb.keyframe_insert("rotation_quaternion", frame=f)
    hand.pose_hand(ch, "L", 0.52, thumb=0.45)
    for pb in bones:
        if pb.name.startswith("L_") and any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb")):
            pb.keyframe_insert("rotation_quaternion", frame=B.SETTLE)


def lead(ch, last, her, how):
    """Walking a step behind her with his left hand round her upper arm, until he lets go: the fingers open, and the arm sinks.
    her: her baked file (it says where that arm is); how: briseis.led's. (After briseis.walk has keyed him.)"""
    import briseis_cut as cut
    import hand, shots
    d = dict(np.load(her))
    sc, bones, size = bpy.context.scene, ch["rig"].pose.bones, WHO["patr"]["size"]
    fingers = [pb for pb in bones if pb.name.startswith("L_") and any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb"))]
    arm = [bones[f"L_{b}"] for b in ("clav", "upperarm", "forearm", "hand")] + [bones["neck"], bones["head"]] + fingers
    T = lambda yaw, bow: Matrix.Rotation(math.radians(yaw), 3, "Z") @ Matrix.Rotation(math.radians(bow), 3, "X")
    points, palm = Vector((1, -0.16, -0.05)).normalized(), bones["L_hand"].length
    for f in range(B.STEP0, last + 1):
        sc.frame_set(f)
        bpy.context.view_layer.update()
        t = cut.time(f + cut.PORCH0)
        opened, off = cut.ease(cut.LETGO - 0.10, cut.LETGO + 0.22, t), cut.ease(cut.LETGO + 0.05, cut.LETGO + 1.25, t)
        i = int(np.clip(f - d["frames"][0], 0, len(d["frames"]) - 1))
        a = Vector(((d["arm"][i] - d["hip"][i] * (1, 0, 0)) * B.SIZE).tolist())      # her arm, from the line she walks on
        hips = how["clk"](f) * CR.STRIDE / B.CYCLE
        wrist = Vector((hips, 0, 0)) + (a + Vector((cut.BEHIND, 0, 0)) + Vector((-0.065, 0.035, 0.030))) / size - points * palm
        wrist += Vector((-0.05, 0.07, 0.0)) * opened                 # (first away from her, then down)
        rest = shots.wpos(ch, "L_hand")                              # where that wrist hangs in his walk
        look = 1 - 0.35 * off
        CR.turned(bones["neck"], T(3, 15 * look))
        CR.turned(bones["head"], T(6, 25 * look))
        to = points.lerp(Vector((0.18, -0.05, -1)), off).normalized()
        shots.reach(ch, "L", wrist.lerp(rest, off), pole_world=(-0.5 - 0.5 * off, 0.45, -1 + off), hand_dir=to)
        hand.pose_hand(ch, "L", 0.52 - 0.40 * opened + 0.12 * off, thumb=0.45 - 0.30 * opened)
        for pb in arm:
            pb.keyframe_insert("rotation_quaternion", frame=f)


# ---------------------------------------------------------------- what they carry and wear

def rod(name, color):
    """A herald's staff: a peeled stick as tall as his shoulder, thicker at the head, worn dark where the hand goes."""
    import hut
    h, rng = hut.Heap(), np.random.default_rng(len(name) + len(color))
    hut.tube(h, (0, 0, 0), (0, 0, 1.55), 0.0125, 0.0150, rng, around=12, step=0.03, rough=0.006, bend=0.006)
    V, F = hut.lathe([(0.0145, 1.53), (0.020, 1.545), (0.027, 1.57), (0.029, 1.595), (0.022, 1.62), (0.0, 1.63)], 16)
    h.add(V, F, np.tile((0, 0, 0.5, 0), (len(V), 1)))
    c = tuple(float(v) for v in S.srgb(color))
    return h.mesh(name, hut.wood(name, tuple(v * 1.6 for v in c), tuple(v * 0.7 for v in c), 0.15))


def on_top(T, O, quads, gap=0.012):
    """Lay the mantle's thrown-back end (points T) on the mantle (points O): they were simulated without knowing of each
    other, and it had sunk in, with only its tip coming out of his back."""
    from mathutils.bvhtree import BVHTree
    tree, out = BVHTree.FromPolygons(O.tolist(), quads), T.copy()
    for i, p in enumerate(T):
        near = O[np.abs(O[:, 2] - p[2]) < 0.03]
        if len(near) < 20:
            continue
        c = np.array([*((near.max(0) + near.min(0)) / 2)[:2], p[2]])
        d = p - c
        r = float(np.linalg.norm(d))
        if r < 1e-4:
            continue
        hit, _, _, far = tree.ray_cast((c + d / r * 0.6).tolist(), (-d / r).tolist(), 0.6)      # (from outside: its outermost fold)
        if hit is not None and r < 0.6 - far + gap:
            out[i] = c + d / r * (0.6 - far + gap)
    return out


def build(who, act, first, last, draft):
    T0, W = time.time(), WHO[who]
    say = lambda s: print(f"{s} {time.time() - T0:.1f} s", flush=True)
    herald, P_ = who != "patr", who + "_"
    S.AT[P_] = (-0.015, 1.585, 1.0)
    if herald:
        S.become(P_, lids=(0.72, 0.55), lips=0.7, iris=("#1c0f08", "#4b3320", "#3a2616", "#1a0e07"))
        belly = W["girth"]
        S.body = lambda Q, arms=True: smin(CR.body(Q, arms) - 0.35 * belly * sstep(-24, -40, Q[:, 2]) * (np.abs(Q[:, 0]) < 16), ellipsoid(Q, (0, 0.4, -56.0), (11.0 + belly, 8.0 + 2 * belly, 13.0)), 3.0) \
            if belly else CR.body(Q, arms)
    else:
        S.become(P_, lids=(0.62, 0.42), lips=0.9)
        (S.EX, S.EY, S.EZ), S.ER, S.EW, S.LID, S.lids = S.SOCKET["hecx_"], 1.6, 1.52, 0.19, S.real_lids
        CR.SHO, CR.ELB, CR.WRI, CR.HIP, CR.KNEE = P_SHO, P_ELB, P_WRI, P_HIP, P_KNEE
        S.head, S.body, S.paint, CR.paint = SH.head, strong, SH.paint, SH.paint
        D.BROW.update(color=("#1a100b", "#38241a"))
    CR.P_, B.P_ = P_, P_
    CR.STRIDE, B.CYCLE = W["stride"], 31.0 if not herald else 34.0
    B.AHEAD, B.APART = CR.AHEAD * CR.STRIDE / 0.87, 0.062 if not herald else 0.066
    sc = lib.reset()
    sc.render.fps = 24
    ch = CR.make_rig()
    rig = ch["rig"]
    o, _ = CR.sculpt_skin(0.8 if draft else 0.5)
    eyes = S.eyes()
    D.brows_lashes(o, dict(S.NEUTRAL))
    CR.skin(o, rig, ["pelvis", "spine", "chest"] + CR.ARMS + CR.LEGS)
    sculpt_hand.replace(rig, CR.OLD, P_, "man")
    CR.join_wrists(o, rig)
    CR.collider(rig)
    say("SCULPT")
    tips = {} if herald else None
    import briseis_cut as plan
    going, how, level = act in ("walk", "come", "led"), {}, None
    if act == "come":                                                # a herald's first steps, over the sill (briseis_cut.come)
        t0, p, q, speed = plan._COME[who]
        B.set_pace(speed, W["size"], 34.0)
        B.STEP0 = plan.FIRST
        assert plan.GATE[0][0] == plan.GATE[1][0]                    # (the sill lies straight across)
        ground, level = B.footing(p, q, W["size"], 0.0)
        how = dict(rest=True, sill=(p[0] - plan.GATE[0][0]) / (p[0] - q[0]) * math.dist(p, q) / W["size"], ground=ground)
    elif act == "led":
        how, level = B.led(W["size"], False, 37.0)                          # (longer legs than hers: slower steps)
    steps = sit(ch, last) if act == "sit" else B.walk(ch, last, bow=W["walkbow" if going else "bow"], sway=0.8, turnout=0.16, stand=not going, staff=tips, swing_=0.12, **how)
    if act == "hold":
        hold(ch, last)
    elif act == "led":
        lead(ch, last, os.path.join(ROOT, "renders", "cache", "briseis_porch.npz"), how)
    say("WALK")
    seg, rows = (110, 60) if draft else (160, 76)
    if herald:
        lin = CR.chiton(rig, last, seg, rows, 5, -143.0 if act == "stand" else -138.0)
        clothes = [lin, CR.himation(rig, last, seg, rows - 20, 5), CR.tail(rig, last, 30, 50, 5)]
    else:
        B.BELT = -55.0
        hem = -110.0 if act == "sit" else -104.0                     # (seated, the skirt goes down into the sand: a floor would push it up off his legs)
        clothes = [B.gown("tunic", rig, last, seg, rows, [(24.6, 12.6, -25), (24.8, 13.4, -35), (19.0, 13.6, -45), (14.2, 10.6, B.BELT), (17.8, 13.6, -64), (20.5, 16.0, -78), (23.5, 19.0, -108)],
                          hem, 0.55, 3, 0.34, 8 if act == "sit" else 5, 1.5, hole=0.88, hips=0.10 if act == "sit" else 0.3)]
        zs = np.concatenate([np.full(14, -25.0), np.linspace(-25.0, hem, rows - 13)[1:]])
        tied = int(np.argmin(np.abs(zs - B.BELT)))
    # the wind comes off the sea: on the right hand of those who walk away, on the left of those who stand and face the hut
    wd = bpy.data.objects.new("wind", None)
    sc.collection.objects.link(wd)
    bpy.context.view_layer.objects.active = wd
    with bpy.context.temp_override(active_object=wd, object=wd):
        bpy.ops.object.forcefield_toggle()
    wd.field.type, wd.field.noise, wd.field.flow = "WIND", 1.2, 0.6
    CR.WIND = Vector((0.45, -1.0, 0.04)).normalized() if act not in ("walk", "led") else B.WIND
    wd.rotation_euler = CR.WIND.to_track_quat("Z", "Y").to_euler()
    for f in range(1, last + 1, 4):
        wd.field.strength = 2300.0 * CR.gust(f / 24 + W["seed"])
        wd.field.keyframe_insert("strength", frame=f)
    rest = S.from_world(np.array([v.co for v in o.data.vertices]))
    upper = np.nonzero((rest[:, 2] > -48) & (rest[:, 2] < -11))[0]
    new = np.full(len(rest), -1)
    new[upper] = np.arange(len(upper))
    bodyq = [q for q in (tuple(int(new[v]) for v in p.vertices) for p in o.data.polygons) if min(q) >= 0]
    of = lambda b: rig.matrix_world @ rig.pose.bones[b].matrix @ rig.data.bones[b].matrix_local.inverted()
    names = [P_ + n for n in (("chiton", "himation", "tail", "roll") if herald else ("tunic", "belt"))]
    kept = {k: [] for k in ["head", "chest", "hip"] + (["staff"] if herald else []) + names}
    quads = [tuple(p.vertices) for p in clothes[1].data.polygons] if herald else None
    for f in range(1, last + 1):
        sc.frame_set(f)
        if f < first:
            continue
        dg = bpy.context.evaluated_depsgraph_get()
        X = [CR.coords(c, dg) for c in clothes]
        if herald:
            X[0] = CR.off_skin(CR.tuck(X[0], X[1], quads, rows - 20), CR.coords(o, dg)[upper], bodyq, rows)
            X[2] = on_top(X[2], X[1], quads)
            R_, along = CR.roll(X[1], seg, rows - 20)
            X.append(R_.reshape(-1, 3))
            kept["staff"].append(np.array(CR.staff_at(rig, tips[f]), np.float32))
        else:
            if act == "sit":
                X[0] = spread(X[0], seg, rows, tied)
            cord, along = CR.roll(X[0].reshape(seg, rows, 3)[:, tied - 1:tied + 1], seg, 2)
            mid = cord.mean(1, keepdims=True)
            out = (mid - mid.mean(0)) * (1, 1, 0)
            R_ = mid + (cord - mid) * 0.80 + out / np.linalg.norm(out, axis=2, keepdims=True) * 0.006
            X.append(R_.reshape(-1, 3))
        for k, v in [("head", of("head")), ("chest", of("chest")), ("hip", rig.matrix_world @ rig.pose.bones["pelvis"].head)] + list(zip(names, X)):
            kept[k].append(np.array(v, np.float32))
    say("CLOTH")
    data = {k: np.stack(v) for k, v in kept.items()}
    data["frames"], data["steps"], data["size"] = np.arange(first, last + 1), np.array(steps, float), np.array(W["size"])
    if level is not None:
        data["level"] = np.array(level)
    keep = []
    band = CR.roll_mesh(R_, along)
    band.name = names[-1]
    if herald:
        mant = CR.wool(P_ + "mantle", *W["mantle"], edge=[(94.0, 97.5, W["edge"])], through=0.06)
        flax = CR.wool(P_ + "linen", *W["linen"], weave=16.0, pleat=1.3, through=0.2)
        mats, thick = [flax, mant, mant, mant], [0.0012, 0.0028, 0.0028]
    else:
        wool = CR.wool(P_ + "wool", *W["wool"], edge=[(78.0, 81.0, W["edge"])], weave=9.0, pleat=1.6, through=0.10)
        mats, thick = [wool, CR.wool(P_ + "leather", "#2f2018", "#1c130e", weave=3.0, through=0.0)], [0.0026]
    for c, n in zip(clothes, names):
        c.name = "sim_" + n
        me = bpy.data.meshes.new_from_object(c.evaluated_get(dg), depsgraph=dg)
        q = bpy.data.objects.new(n, me)
        sc.collection.objects.link(q)
        keep.append(q)
    for q, m, th in zip(keep + [band], mats, thick + [0]):
        q.data.materials.clear()
        q.data.materials.append(m)
        q.data.polygons.foreach_set("use_smooth", np.ones(len(q.data.polygons), bool))
        if th:
            so = q.modifiers.new("solidify", "SOLIDIFY")
            so.thickness, so.offset = th, 0.0
        ss = q.modifiers.new("ss", "SUBSURF")
        ss.levels = ss.render_levels = 1
        q["follows"] = "baked"
    keep.append(band)
    hairs = CR.groom(o, rig, 0.35 if draft else 0.6, 0.6) if herald else cropped(o, 0.4 if draft else 1.0)
    if herald:                                                       # their own colours
        for q in hairs:
            root, tip = W["beard" if ("beard" in q.name or "stache" in q.name) else "hair"]
            q.data.materials.clear()
            q.data.materials.append(D.hair_material(P_ + q.name[5:], root, tip, 0.5, 0.2))
    say("HAIR")
    for c in hairs + [bpy.data.objects[P_ + "brows"], bpy.data.objects[P_ + "lashes"]] + eyes:
        c.name = P_ + c.name[5:]
        c["follows"] = "head"
        c.visible_shadow = not any(k in c.name for k in ("brow", "lash", "eye"))
        keep.append(c)
    hands = "LR"
    if herald:
        hands = "R"                                                  # his left hand never leaves the mantle
        CR.cut_away(o, lambda q: (q[:, 0] > 18.4) & (q[:, 2] < -54) & (q[:, 2] > -84))
        st = rod(P_ + "staff", W["wood"])
        st["follows"] = "staff"
        keep.append(st)
    for s in hands:
        q = bpy.data.objects[f"{CR.OLD}{s}_hand"]
        q.name = f"{P_}{s}_hand"
        keep.append(q)
    rig.name = P_ + "rig"
    keep += [o, rig]
    for x in list(bpy.data.objects):
        if x not in keep:
            bpy.data.objects.remove(x)
    for c in keep:
        c["base"] = [v for row in c.matrix_world for v in row]
    say("DONE")
    return keep, data


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    who_, act_ = opt("--who", "hera"), opt("--act", "stand")
    a, b = (int(v) for v in opt("--frames", "84:84").split(":"))
    if "--stride" in argv:                                           # two steps, in metres of his own size (0.94, 0.99...): his pace is stride * size * 24 / 34 a second
        WHO[who_]["stride"] = float(opt("--stride", ""))
    path = opt("--save", os.path.join(ROOT, "renders", "cache", f"{who_}_{act_}.blend"))
    kept_, data_ = build(who_, act_, a, b, "--draft" in argv)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.savez(path[:-6] + ".npz", **data_)
    bpy.data.libraries.write(path, set(kept_), fake_user=True)
    want = [v for v in opt("--look", "").split(",") if v]
    if want:
        J = {"front": (1, 0.25, 0.06), "back": (-1, 0.12, 0.10), "side": (0, -1, 0.06), "yard": (-0.73, 0.68, 0.12)}      # yard: as the first camera of scene 9 sees him sit
        B.tests(B.Woman(path, kept_), [(f"{who_}_{act_}_{v}", b, J[v], *((3.4, 0.45, 65) if act_ == "sit" else (4.8, 0.88, 65))) for v in want], opt("--looks", os.path.join(ROOT, "renders", "iliad", "men")))
        print("LOOKED", flush=True)
