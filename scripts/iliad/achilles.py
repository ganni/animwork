"""Achilles sitting on the sand, realistic: for Episode 1, scenes 9 and 10, and wherever else he is seen from behind.

He is sculpted already seated, not bent into it: knees up, forearms on them, head a little down. So the skin is whole at
the hips, the knees and the wrists. A big young man of 1.86 m, fair hair to the shoulder blades, no beard, bare arms, an
undyed linen tunic; the red cloak of his figure on the vase has come off his shoulders and lies round him on the sand.

    blender -b --factory-startup -P scripts/iliad/achilles.py -- [--parts skin,tunic,cloak,hair [--reuse]] [--draft] [--arms knees] [--look back,right,left,front,hand]
saves renders/cache/achilles.blend (objects achx_*; he faces -Y, sits on z = 0 with his hips over the origin, metres) and,
with --look, renders tests of him into renders/iliad/achilles/. His arms are held out free there: achilles_move.py lays them
on his knees, and moves them. With --arms knees they are sculpted on the knees, for good (achilles_sit.blend, the first still).

Centimetres here, x to his left, y backward, z up, the ground at 0. The tools are the farewell film's (scripts/cast) and
Chryses' (chryses_real.py); nothing in those files is changed.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "cast")]
import chryses_real as CR                   # (first: it and Hector set the kit up for themselves; below it is set up for him)
import sculpt as S
import sculpt_hector as SH
import sculpt_dress as D
import sculpt_hand
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

P_ = "achx_"
S.AT[P_] = (0.0, 0.0, 1.0)                  # the figure's own frame: no head-centred origin
S.become(P_, lids=(0.8, 0.6), lips=0.95)
CR.P_ = P_
V3 = lambda *a: np.array(a, np.float32)

# ---------------------------------------------------------------- where his joints are

HIP, KNEE, ANK = V3(10.0, 0.0, 10.5), V3(20.0, -33.5, 39.0), V3(14.5, -61.5, 8.0)
SHO, NECK = V3(21.6, 0.5, 55.0), V3(0, 1.0, 59.0)
# each arm in the left arm's terms (the right is mirrored): elbow, wrist, where the fingers point, where the back of the hand looks
KNEES = {"L": dict(elb=V3(25.5, -26.0, 46.0), wri=V3(12.5, -48.5, 46.5), to=(-0.30, -0.62, -0.72), back=(0.15, -0.70, 0.55), curl=(26, 34, 22), fan=(0, 4, 9, 15)),
         "R": dict(elb=V3(25.0, -27.5, 47.0), wri=V3(16.0, -51.8, 47.0), to=(-0.12, -0.56, -0.82), back=(0.10, -0.80, 0.50), curl=(17, 27, 17), fan=(0, 5, 8, 13))}
# held out clear of everything, thumbs up, half way between all he does with them: the one that can move (achilles_move.py)
FREE = {s: dict(elb=V3(31.5, -25.4, 50.8), wri=V3(31.5, -50.6, 56.5), to=(0.0, -0.975, 0.22), back=(1.0, 0.0, 0.15), curl=(13, 18, 11), fan=(0, 2, 4, 7)) for s in "LR"}
ARMS = KNEES if ("--arms", "knees") in zip(sys.argv, sys.argv[1:]) else FREE
HAND = 21.6                                 # the hand's unit in cm: knuckles at 0.45 of it, the longest finger 0.4
BOW, YAW = math.radians(23), math.radians(-13)      # his head: down, and turned to his right


def turn(a, k):
    """Rotation by a about axis k (0 x, 2 z)."""
    c, s = math.cos(a), math.sin(a)
    return np.array(((1, 0, 0), (0, c, -s), (0, s, c)) if k == 0 else ((c, -s, 0), (s, c, 0), (0, 0, 1)), np.float32)


RH = turn(YAW, 2) @ turn(BOW, 0)            # the head's frame (origin between the eyes) in the figure's
HEAD = NECK - turn(BOW, 0) @ V3(0, 3.0, -16.6)


def in_head(P):
    return (P - HEAD) @ RH


# ---------------------------------------------------------------- the sculpt

def head(Q):
    """A young man's: Hector's skull with the lines gone, a longer jaw line, no beard. Q in the head's frame."""
    Q = Q.copy()
    Q[:, 0] = np.abs(Q[:, 0])
    E = dict(S.NEUTRAL)
    d = ellipsoid(Q, (0, 0.9, 3.2), (7.2, 9.1, 8.0))
    d = smin(d, ellipsoid(Q, (0, -2.0, -2.4), (5.9, 6.2, 8.0)), 2.2)
    d = smin(d, chain(Q, [(5.8, 1.2, -2.5), (5.1, 0.2, -6.9), (2.7, -5.0, -9.7), (0, -6.9, -10.3)], [1.1, 1.25, 1.15, 1.25]), 1.9)
    d = smin(d, ellipsoid(Q, (4.2, -4.7, -2.1), (2.0, 2.3, 1.4), 0.5), 1.8)
    d = smin(d, ellipsoid(Q, (2.8, -5.2, -5.0), (2.1, 2.0, 2.7)), 1.8)
    d = smin(d, ellipsoid(Q, (0, -6.9, -6.5), (2.6, 2.1, 2.6)), 1.4)
    d = smin(d, chain(Q, [(0.5, -7.75, 1.8), (2.6, -7.55, 2.35), (5.0, -5.4, 1.8)], [0.75, 0.8, 0.7]), 1.5)
    d = cut(d, ellipsoid(Q, (3.3, -9.1, 0.25), (2.4, 1.65, 1.5)), 1.2)
    d = smin(d, chain(Q, [(0, -7.0, 0.8), (0, -7.6, -1.6), (0, -8.3, -3.5)], [1.0, 1.1, 1.15], 0.3), 0.9)
    d = smin(d, chain(Q, [(0, -7.9, 1.9), (0, -8.95, -1.2), (0, -9.9, -3.6)], [0.7, 0.62, 0.62], 0.3), 0.9)
    d = smin(d, ellipsoid(Q, (0.9, -8.95, -4.15), (0.5, 1.1, 0.5), 0.25), 1.1)
    u, l = S.lips(Q, E)
    d = smin(smin(d, u, 0.3), l, 0.32)
    d = cut(d, chain(Q, S.lip_curves(E)[2], [0.05] * 9), 0.14)
    d = S.lids(d, Q, E)
    ear = ellipsoid(Q, (7.2, 1.2, -1.2), (0.6, 1.8, 3.0), -0.35)
    ear = cut(ear, ellipsoid(Q, (7.85, 0.9, -0.8), (0.55, 1.1, 1.9), -0.35), 0.3)
    return smin(d, ear, 0.35)


def trunk(Q):
    """Hips to neck; Q with x made positive."""
    d = ellipsoid(Q, (0, 2.0, 14.0), (15.2, 11.2, 12.0))
    d = smin(d, ellipsoid(Q, (8.0, 4.0, 9.0), (8.6, 10.6, 9.4)), 3.0)                 # he sits on these
    d = smin(d, ellipsoid(Q, (0, 2.4, 28.0), (15.0, 10.0, 12.5)), 5.0)
    d = smin(d, ellipsoid(Q, (0, 0.8, 43.0), (18.0, 12.2, 16.5)), 5.0)
    d = smin(d, cone(Q, (0, 1.2, 53.0), (17.0, 0.8, 54.0), 8.2, 6.6), 4.0)            # across the shoulders
    d = smin(d, cone(Q, (2.0, 3.0, 63.0), (18.0, 1.6, 58.0), 3.6, 3.2), 4.5)          # trapezius
    d = smin(d, ellipsoid(Q, (9.5, 9.0, 47.0), (6.4, 3.4, 8.6), 0.35), 2.6)           # shoulder blades, drawn apart by the arms
    d = smin(d, cone(Q, (15.4, 3.4, 45.0), (10.0, 4.6, 25.0), 4.6, 3.6), 5.0)          # the broad back muscle
    d = smin(d, cone(Q, (3.4, 9.4, 18.0), (3.4, 10.0, 40.0), 2.2, 2.2), 2.0)          # and the two along the spine
    d = cut(d, chain(Q, curve([(0, 14.4, 14), (0, 12.9, 26), (0, 13.6, 40), (0, 11.6, 53)], 9), [0.7] * 9), 2.4)
    d = smin(d, ball(Q, (0, 5.6, 59.6), 1.3), 1.6)                                    # the last bone of the neck
    d = smin(d, ellipsoid(Q, (8.0, -8.0, 47.0), (8.6, 3.6, 6.4)), 3.0)                # chest
    d = smin(d, chain(Q, curve([(1.8, -5.6, 56.0), (7.0, -5.8, 56.6), (13.0, -3.6, 57.4), (18.0, -0.6, 58.6)], 9), [0.75] * 9), 1.4)
    return d


def nape(P):
    """The neck, from between his shoulders to under his skull, which is turned."""
    top = HEAD + RH @ V3(0, 2.2, -3.0)
    d = cone(P, tuple(NECK + V3(0, 0.6, -2.0)), tuple(top), 7.4, 6.5)
    for s in (-1, 1):
        behind, at = HEAD + RH @ V3(5.4 * s, 2.4, -4.0), NECK + V3(1.6 * s, -6.6, -4.0)
        d = smin(d, cone(P, tuple(behind), tuple(at), 1.0, 0.8), 1.5)                 # the long muscle from behind the ear
        up, low = HEAD + RH @ V3(2.0 * s, 6.6, -3.0), NECK + V3(3.0 * s, 3.4, 1.0)
        d = smin(d, cone(P, tuple(up), tuple(low), 1.5, 2.6), 2.0)                    # and the two cords of the nape
    return d


def leg(Q):
    d = chain(Q, [HIP, (HIP + KNEE) / 2 + V3(0.6, 1.0, 1.0), KNEE], [9.6, 8.2, 5.8], 2.0)
    d = smin(d, ellipsoid(Q, tuple(KNEE + V3(-0.2, -3.0, 1.6)), (3.4, 3.2, 3.6)), 2.4)
    m = lambda t, o: KNEE + (ANK - KNEE) * t + V3(*o)
    d = smin(d, chain(Q, [m(0, (0, 0, -1)), m(0.25, (0.2, 2.6, -1.6)), m(0.5, (0.2, 2.0, -1.0)), m(0.78, (0, 0.6, 0)), ANK], [5.2, 5.6, 5.0, 3.5, 3.0], 1.5), 2.0)
    d = smin(d, chain(Q, [m(0.06, (-0.4, -4.0, 0.6)), m(0.8, (-0.6, -2.2, -0.4))], [1.6, 1.1]), 1.4)       # the shin bone
    d = smin(d, chain(Q, [m(0.62, (0, 3.4, -2.0)), m(0.86, (0, 3.2, -1.8)), tuple(ANK + V3(0, 4.8, -4.6))], [1.8, 1.7, 2.2]), 2.2)
    F = np.stack([Q[:, 0] - ANK[0], Q[:, 1] - ANK[1], Q[:, 2]], 1) + np.array(((CR.ANK[0], CR.ANK[1], CR.GROUND),), np.float32)
    k = 1.06                                                                         # the priest's bare foot, a size larger
    c = np.array((CR.ANK[0], CR.ANK[1], CR.GROUND), np.float32)
    return smin(d, CR.foot(((F - c) / k + c).astype(np.float32)) * k, 1.8)


def along(a, b, up):
    """A frame on a limb from a to b: along it, square to it toward `up`, and sideways."""
    z = (b - a) / np.linalg.norm(b - a)
    y = np.asarray(up, np.float32) - z * float(np.dot(up, z))
    y = y / np.linalg.norm(y)
    return z, y, np.cross(z, y)


def muscle(Q, a, b, up, t, off, r):
    """An ellipsoid lying along the bone a-b: t of the way down, off = (toward up, sideways), r = (across, across, along)."""
    z, y, x = along(a, b, up)
    c = a + (b - a) * t + y * off[0] + x * off[1]
    q = (Q - c.astype(np.float32)) @ np.stack([x, y, z], 1).astype(np.float32)
    return ellipsoid(q, (0, 0, 0), r)


def arm(Q, A):
    a, e, w = SHO, A["elb"], A["wri"]
    up = V3(0.25, 0.1, 1.0)                                                          # the top and outer side, as he holds it
    z, y, x = along(a, e, up)
    d = chain(Q, [a, a + (e - a) * 0.45, e], [4.6, 4.3, 3.7], 1.2)
    d = smin(d, ellipsoid(Q, tuple(a + V3(1.4, -0.6, 0.2)), (5.7, 6.6, 6.2)), 2.4)   # the cap of the shoulder
    d = smin(d, muscle(Q, a, e, up, 0.30, (1.6, 0.6), (3.6, 3.0, 8.0)), 2.0)         # which runs down to a point on the outside
    d = smin(d, muscle(Q, a, e, up, 0.55, (0.7, -2.0), (2.9, 3.0, 8.4)), 1.5)        # biceps, on the inner side
    d = smin(d, muscle(Q, a, e, up, 0.46, (-1.8, 1.0), (3.4, 2.9, 9.0)), 1.6)        # triceps, below
    d = smin(d, ball(Q, tuple(e + (e - w) / np.linalg.norm(e - w) * 2.4 + V3(0.2, 0.4, -0.8)), 1.7), 1.4)       # point of the elbow
    T = np.linspace(0, 1, 24)                                                       # (tapering all the way: with few points it had rings)
    d = smin(d, chain(Q, [e + (w - e) * t for t in T], [CR.curve_at([(0, 3.6), (0.2, 3.75), (0.45, 3.25), (0.72, 2.6), (0.9, 2.42), (1, 2.45)], t) + 0.12 for t in T]), 1.6)      # (hard joints: soft ones swell, and showed as stripes)
    d = smin(d, muscle(Q, e, w, up, 0.24, (1.2, 1.6), (2.4, 2.3, 8.6)), 1.6)         # the forearm's two bellies
    d = smin(d, muscle(Q, e, w, up, 0.27, (-0.9, -1.6), (2.6, 2.5, 8.8)), 1.6)
    d = smin(d, muscle(Q, e, w, up, 0.13, (2.0, 0.9), (1.7, 1.6, 6.4)), 1.8)         # the muscle that starts above the elbow, on the thumb's side
    d = smin(d, chain(Q, [e + (w - e) * t + V3(0, 0, -1.7) for t in (0.05, 0.4)] + [w + V3(0, 0, -1.3)], [1.2, 0.95, 0.8]), 1.3)        # the bone along the underside
    return smin(d, muscle(Q, e, w, up, 0.94, (0.6, 1.9), (0.85, 0.85, 1.6)), 0.9)    # and its end, the knob at the wrist


def joints(A):
    """The finger joints in the hand's own frame: relaxed, each finger a little more bent than the one before it."""
    import hand
    st, J = hand.STYLES["adult"], {}
    for i, n in enumerate(hand.FINGERS):
        p = np.array((0.012, st["knuck_y"][i], st["knuck_z"][i]))
        d0 = np.array((0, st["knuck_y"][i] * 0.36, -1.0))
        d0, pts, a = d0 / np.linalg.norm(d0), [p], 0.0
        for k in range(3):
            a += math.radians(A["curl"][k] + A["fan"][i] * (0.6, 1.0, 0.6)[k])
            p = p + (d0 * math.cos(a) + np.array((-1.0, 0, 0)) * math.sin(a)) * st["flen"][i] * 0.98 * hand.SEG[k]
            pts.append(p)
        J[n] = pts
    J["thumb"] = [np.array(p) for p in ((-0.030, -0.095, -0.06), (-0.085, -0.170, -0.20), (-0.125, -0.190, -0.31), (-0.150, -0.180, -0.395))]
    return J


STYLE = dict(sculpt_hand.STYLES["man"])
for A in (*KNEES.values(), *FREE.values()):
    z = -np.array(A["to"]) / np.linalg.norm(A["to"])
    x = np.array(A["back"]) - z * np.dot(A["back"], z)
    x = x / np.linalg.norm(x)
    A["M"] = np.stack([x, np.cross(z, x), z], 1).astype(np.float32)                  # columns: back of the hand, away from the thumb, up the arm
    A["J"] = joints(A)
    arm_ = (A["elb"] - A["wri"]) @ A["M"] / HAND
    A["wrist"] = ((np.zeros(3), 2.45 / HAND), (arm_ * 0.34, 1.2 / HAND))             # it thins out inside the arm: its end was a ring in the skin
    A["mid"] = A["wri"] - A["M"][:, 2] * 7.0


def hand_at(Q, A, nails=False):
    """The hand where the arm ends. Far from it only how far: that is all the mesher asks for there."""
    d = np.sqrt(((Q - A["mid"]) ** 2).sum(1)) - 15.0
    near = d < 3.0
    nl = np.zeros(len(Q), np.float32)
    if near.any():
        f, n, _ = sculpt_hand.field(((Q[near] - A["wri"]) @ A["M"] / HAND).astype(np.float32), A["J"], STYLE, A["wrist"])
        d[near], nl[near] = f * HAND, n
    return (d, nl) if nails else d


def body(P, arms=True):
    """Everything but the head."""
    Q = P.astype(np.float32).copy()
    Q[:, 0] = np.abs(Q[:, 0])
    d = smin(trunk(Q), nape(P), 3.0)
    d = smin(d, leg(Q), 3.0)
    if arms:
        for s, sx in (("L", 1), ("R", -1)):
            M = P * V3(sx, 1, 1)
            b = arm(M, ARMS[s])
            on = np.sqrt(((M - ARMS[s]["wri"]) ** 2).sum(1)) < 34
            if on.any():
                b[on] = smin(b[on], hand_at(M[on], ARMS[s]), 1.5)
            d = smin(d, b, np.where((P[:, 2] > 47) & (P[:, 1] > -16), 2.2, 0.35))     # the forearm lies on the knee, not in it
    return -smin(-d, P[:, 2] + 0.2, 0.8)                                             # flat where he sits


def field(P, E=None, arms=True):
    P = P.astype(np.float32)
    d = body(P, arms)
    q = in_head(P)
    near = (q[:, 2] > -17) & (np.abs(q[:, 0]) < 14) & (np.abs(q[:, 1]) < 18)
    if near.any():
        d[near] = smin(head(q[near]), d[near], 1.4)
    return d


S.field = field

# ---------------------------------------------------------------- his skin


def paint(P):
    """Fair, and nine summers on a beach: browner on the arms, the nape and the shins, red at joints."""
    col = np.tile(S.srgb("#c08a66"), (len(P), 1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    g = lambda c, r: np.exp(-(((P - np.asarray(c)) / r) ** 2).sum(1))
    q = in_head(P)
    # (the sun reaches where the tunic does not)
    bare = np.maximum(sstep(17, 22, np.abs(P[:, 0])) * sstep(38, 44, P[:, 2]), sstep(57, 61, P[:, 2]))
    mix("#a96f4b", 0.65 * bare)
    mix("#a96f4b", 0.6 * sstep(-30, -42, P[:, 1]))
    for s, sx in (("L", 1), ("R", -1)):
        A, M = ARMS[s], P * V3(sx, 1, 1)
        for c, r, k in ((A["elb"], 4.5, 0.45), (KNEE + V3(0, -4, 3), 5.0, 0.4), (SHO + V3(2, 0, 5), 7.0, 0.25)):
            mix("#a85a43", k * np.exp(-(((M - c) / r) ** 2).sum(1)))
        near = np.sqrt(((M - A["mid"]) ** 2).sum(1)) < 16
        if near.any():
            f, nl = hand_at(M[near], A, True)
            k = np.zeros(len(P))
            for n in sculpt_hand.NAMES:
                for i, w in ((0, 0.4), (1, 0.45), (2, 0.35), (3, 0.5)):
                    c = A["wri"] + A["M"] @ (A["J"][n][i] * HAND)
                    k = np.maximum(k, w * np.exp(-((M - c) ** 2).sum(1) / 1.0))
            mix("#a2553f", k)
            k = np.zeros(len(P))
            k[near] = nl
            mix("#cf9a86", 0.7 * k)
    for sx in (-1, 1):
        mix("#b0604a", 0.6 * np.exp(-(((q - np.array((sx * 7.6, 1.2, -1.2))) / np.array((1.0, 2.2, 3.4))) ** 2).sum(1)))
    n = np.sin(P[:, 0] * 1.9 + 1.3 * np.sin(P[:, 2] * 1.3)) * np.sin(P[:, 2] * 1.7 + 1.7 * np.sin(P[:, 1] * 1.5))
    mix("#96603f", 0.16 * sstep(0.55, 0.95, n) * bare)                               # freckles, on what the sun has seen
    mix("#6f4a34", 0.45 * sstep(5, 0, P[:, 2]) * sstep(-45, -55, P[:, 1]))           # sand on his feet
    mix("#8f7447", 0.7 * scalp(q))
    return np.concatenate([col, np.zeros((len(P), 1))], 1)


def scalp(q):
    """Where his hair grows (points in the head's frame): 0 to 1."""
    a = np.arctan2(np.abs(q[:, 0]), -(q[:, 1] - 0.9))
    line = np.interp(a, [0, 0.45, 0.8, 1.05, 1.25, 1.5, 1.8, 2.4, 3.15], [7.2, 7.4, 6.2, 4.0, 1.6, -0.6, -2.6, -7.0, -8.6])
    ear = np.exp(-(((np.abs(q[:, 0]) - 7.4) / 1.3) ** 2 + ((q[:, 1] - 1.2) / 1.9) ** 2 + ((q[:, 2] + 1.2) / 2.9) ** 2))
    return sstep(line - 0.3, line + 0.8, q[:, 2]) * (1 - np.clip(1.6 * ear, 0, 1)) * ((q ** 2).sum(1) < 15.0 ** 2)      # (and not on his hands)


def near_hand(c):
    k = np.zeros(len(c), bool)
    for s, sx in (("L", 1), ("R", -1)):
        k |= np.sqrt(((c * V3(sx, 1, 1) - ARMS[s]["mid"]) ** 2).sum(1)) < 12.5
    return k


def skin(h):
    P, F = S.nets(field, (-42, -92, -2), (42, 22, 92), h)
    P = S.relax(field, P, F, h)
    ng = []
    head_ = lambda c: (in_head(c)[:, 2] > -11) & (c[:, 2] > 60)
    toes = lambda c: (c[:, 2] < 11) & (c[:, 1] < -50)
    for k, w in enumerate((lambda c: near_hand(c) | head_(c) | toes(c), near_hand)):
        P, F, g = S.refine(field, P, F, w, h / 2 ** k)
        ng += g
    m = S.fine_skin(S.skin_material())
    return S.mesh(P_ + "body", P, F, m, {"skin": paint(P)}, ng)


# ---------------------------------------------------------------- what he wears

def solid(h=2.4):
    """What the cloth falls on: him, a little thicker, and the sand."""
    P, F = S.nets(lambda p: field(p) - 0.3, (-46, -92, -2), (46, 26, 92), h, polish=2)
    o = S.mesh(P_ + "solid", P, F)
    x, y = np.meshgrid(np.linspace(-130, 130, 40), np.linspace(-130, 130, 40), indexing="ij")
    i, j = np.meshgrid(np.arange(39), np.arange(39), indexing="ij")
    i, j = i.ravel(), j.ravel()
    g = S.mesh(P_ + "ground", np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), np.stack([i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + j + 1, i * 40 + j + 1], 1))
    for q in (o, g):
        q.modifiers.new("collision", "COLLISION")
        q.collision.thickness_outer, q.collision.cloth_friction = 0.004, 12.0
        q.hide_render = True
    return [o, g]


def settle(o, pin, frames, mass, bend, quality=6, tension=14.0, itself=0.004):
    """Let it fall and come to rest; pin: 0 to 1 for each point."""
    vg = o.vertex_groups.new(name="pin")
    vals = np.round(pin * 20).astype(int)
    for q in np.unique(vals):
        if q:
            vg.add(np.nonzero(vals == q)[0].tolist(), q / 20, "REPLACE")
    cl = o.modifiers.new("cloth", "CLOTH")
    s, c = cl.settings, cl.collision_settings
    s.quality, s.mass, s.air_damping = quality, mass, 2.5
    s.tension_stiffness = s.compression_stiffness = tension
    s.shear_stiffness, s.bending_stiffness = tension * 0.3, bend
    s.vertex_group_mass, s.pin_stiffness = "pin", 2.0
    c.distance_min, c.collision_quality = 0.005, 2
    c.use_self_collision, c.self_distance_min = bool(itself), itself or 0.004
    cl.point_cache.frame_start, cl.point_cache.frame_end = 1, frames
    sc = bpy.context.scene
    T = time.time()
    for f in range(1, frames + 1):
        sc.frame_set(f)
        if f in (2, 10, frames):
            print(f"  {o.name} {f}/{frames} {time.time() - T:.1f} s", flush=True)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.clear()
    o.vertex_groups.clear()
    o.data = me
    sc.frame_set(1)
    return o


def cloth(o, mat, thick):
    o.data.materials.clear()
    o.data.materials.append(mat)
    o.data.polygons.foreach_set("use_smooth", np.ones(len(o.data.polygons), bool))
    so = o.modifiers.new("solidify", "SOLIDIFY")
    so.thickness, so.offset = thick, 0.0
    ss = o.modifiers.new("ss", "SUBSURF")
    ss.levels = ss.render_levels = 2
    return o


def tunic(seg=190, rows=80, frames=36):
    """Linen, two widths sewn at the sides and pinned on the shoulders, tied at the waist with a cord, short in the skirt."""
    ph = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    c, s = np.cos(ph), np.sin(ph)
    yoke, belt = 14, 48
    # from the edge of the shoulders to the belt: height, half width, front, back
    R = np.array([(59.0, 18.5, -8.0, 9.5), (54.0, 20.0, -13.0, 14.5), (46.0, 20.5, -15.6, 16.2), (38.0, 19.6, -15.0, 15.8), (30.0, 19.4, -14.6, 16.8), (26.5, 18.0, -12.6, 15.2), (25.0, 16.2, -10.4, 13.3)])      # (full above the cord, where it is pulled up through it)
    z = np.linspace(59.0, 25.0, belt - yoke)
    q = [np.interp(-z, -R[:, 0], R[:, i]) for i in (1, 2, 3)]
    p_ = ph[:, None] + 0.10 * np.sin(3 * ph + 2)[:, None] * np.linspace(0, 1, belt - yoke)[None]
    deep = (0.050 + 0.025 * np.sin(5 * ph + 1.3) + 0.015 * np.sin(11 * ph + 0.4))[:, None]
    fold = 0.72 * np.sin(23 * p_ + 1.7 * np.sin(3 * p_ + 0.7)) + 0.42 * np.sin(37 * p_ + 2.1 * np.sin(4 * p_))
    pl = 1 + deep * fold * np.interp(z, [25, 28, 50, 59], [0.45, 1, 1, 0.3])[None]
    B = np.stack([c[:, None] * q[0] * pl, np.where(s > 0, s, 0)[:, None] * q[2] * pl - np.where(s < 0, -s, 0)[:, None] * -q[1] * pl, np.broadcast_to(z, (seg, len(z)))], -1)
    # the neckline, lying on him, and out over the shoulders
    neck = np.stack([10.6 * c, 1.6 + np.where(s > 0, 7.6, 9.0) * s, 60.8 - 7.0 * np.clip(-s, 0, 1) ** 1.6 - 2.6 * np.clip(s, 0, 1) ** 2 + 1.6 * c ** 2], 1)
    k = (np.arange(yoke) / yoke)[None, :, None]
    Y = neck[:, None] * (1 - k) + B[:, :1] * k
    Y[..., 2] += 3.4 * np.sin(math.pi * k[..., 0]) * np.abs(c)[:, None]
    Y = Y.reshape(-1, 3).astype(np.float32)
    f = lambda p: field(p, None, False)
    off = np.broadcast_to(0.8 + (0.1 + 0.35 * k) * (1 + np.sin(43 * ph + 1.1 * np.sin(5 * ph)))[:, None, None], (seg, yoke, 1)).reshape(-1)
    for _ in range(10):
        d = f(Y) - off
        g = S.grad(f, Y)
        Y = Y - g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-5) * np.where(d < 0, d, d * 0.5)[:, None]
        Y = Y.astype(np.float32)
    # the skirt: down his back to the sand and out over his thighs
    t = np.linspace(0, 1, rows - belt + 1)[1:]
    pw = lambda v, e: np.sign(v) * np.abs(v) ** e
    hx, hy = 30.5 * pw(c, 0.75), np.where(s > 0, 20.0 * pw(s, 0.8), 27.0 * pw(s, 0.8))
    front = sstep(4.0, -26.0, hy)
    hz = 2.5 + 42.0 * front - 13.0 * front * sstep(23, 31, np.abs(hx)) + 0.8 * np.sin(9 * ph + 2)
    a, b = B[:, -1], np.stack([hx, hy, hz], 1)
    lift = 5.0 * np.sin(math.pi * t)[None] * (0.4 + 0.6 * sstep(0.3, -0.2, s))[:, None]        # clear of his hips and thighs to begin with
    K = a[:, None] * (1 - t[None, :, None]) + b[:, None] * t[None, :, None]
    out = np.stack([c, s, 0 * c + 0.7], 1)
    K = K + out[:, None] * lift[..., None] * 1.3
    p2 = ph[:, None] + 0.14 * np.sin(3 * ph + 2)[:, None]
    wav = (np.sin(23 * p2 + 1.7 * np.sin(3 * p2 + 0.7)) + 0.5 * np.sin(37 * p2 + 2.1 * np.sin(4 * p2))) * (0.5 + 1.3 * t[None])
    K = K + out[:, None] * wav[..., None]
    K[..., 2] = np.maximum(K[..., 2], 0.8)
    G = np.concatenate([Y.reshape(seg, yoke, 3), B, K], 1)
    Zr = np.concatenate([np.full(yoke, 61.0), z, np.zeros(len(t))])
    gone = lambda i, j: (np.abs(c[i]) > np.where(s[i] < 0, 0.72, 0.84)) & (Zr[j] < 58.9) & (Zr[j] > 39.0)
    o = CR.sheet(P_ + "tunic", G, True, dead=gone)
    row, W = np.tile(np.arange(G.shape[1]), seg), G.reshape(-1, 3)
    pin = np.where(row < 2, 1.0, 0.0)
    pin = np.maximum(pin, np.where((row < yoke) & (np.abs(W[:, 0]) > 11.0) & (np.abs(W[:, 1]) < 7), 0.9, 0))        # the shoulder seams
    pin = np.maximum(pin, 0.85 * np.exp(-((row - (belt - 1)) / 1.2) ** 2))                                          # the cord
    settle(o, pin, frames, 0.24, 0.05, itself=0)
    X = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", X)
    X = X.reshape(seg, -1, 3) * 100
    lin = CR.wool(P_ + "linen", "#cfc4ae", "#9d9078", weave=16.0, pleat=1.5, through=0.22, wet=0.07)
    cord = girdle(X[:, belt - 1])
    return [cloth(o, lin, 0.0012), cord]


def girdle(L, r=0.55, n=10):
    """A cord of twisted leather where the linen is tied."""
    ker = np.hanning(15) / np.hanning(15).sum()
    L = np.stack([np.convolve(np.r_[L[-7:, i], L[:, i], L[:7, i]], ker, "valid") for i in range(3)], 1)
    d = np.roll(L, -1, 0) - np.roll(L, 1, 0)
    d = d / np.linalg.norm(d, axis=1, keepdims=True)
    u = np.cross(d, V3(0, 0, 1))
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    v = np.cross(d, u)
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    m = len(L)
    tw = 38 * 2 * math.pi * np.arange(m) / m
    rr = r * (1 + 0.16 * np.cos(2 * (a[None] + tw[:, None])))
    P = L[:, None] - u[:, None] * 0.35 * -1 + (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * v[:, None]) * rr[..., None]
    i, j = (q.ravel() for q in np.meshgrid(np.arange(m), np.arange(n), indexing="ij"))
    i1, j1 = (i + 1) % m, (j + 1) % n
    mt = D.mat(P_ + "leather", "#4a2c1a", 0.55)[0]
    return S.mesh(P_ + "cord", P.reshape(-1, 3), np.stack([i * n + j, i * n + j1, i1 * n + j1, i1 * n + j], 1), mt)


def cloak(seg=150, rows=52, frames=20):
    """The red one, slipped from his shoulders: it lies in a heap round the back of him, half on his hips, half on the sand."""
    th = np.linspace(-math.radians(62), math.radians(124), seg)                       # from straight behind him, a little to his right, far round to his left
    v = np.linspace(0, 1, rows)
    r0 = 16.5 + 9.0 * np.abs(np.sin(th)) ** 1.5
    r1 = 36.0 + 30.0 * np.exp(-((th - 0.75) / 0.75) ** 2) + 4.0 * np.sin(4.1 * th + 2.0)
    R_ = r0[:, None] + (r1 - r0)[:, None] * v[None]
    H = 15.0 + 5.0 * np.sin(1.7 * th + 0.5)
    T_, W_ = th[:, None], v[None]
    z = H[:, None] * np.clip(1 - W_ / 0.75, 0, 1) ** 1.5 + 1.6
    # far more cloth than there is room for, so it lies in folds, round on top and pinched between: big ones that run
    # outward from where it hangs on his hips, smaller ones over them, and some where it slid down and piled up
    lap = lambda q: np.sqrt(np.sin(q) ** 2 + 0.012)
    a1 = 5.2 * T_ + 1.5 * np.sin(1.6 * T_ + 2.4 * W_) + 1.1 * np.sin(4.0 * W_ + 1.0)
    a2 = 10.5 * T_ + 1.8 * np.sin(2.7 * T_ - 3.0 * W_ + 1.0)
    a3 = 7.0 * W_ + 1.6 * np.sin(2.2 * T_ + 0.6) + 0.8 * np.sin(5.3 * T_)
    rim = sstep(1.0, 0.86, W_)
    z = z + 9.0 * lap(a1) * (0.12 + 0.88 * sstep(0.0, 0.5, W_)) * (0.5 + 0.5 * rim) + 5.0 * lap(a2) * sstep(0.0, 0.35, W_) * (0.4 + 0.6 * rim) + 9.0 * lap(a3) * sstep(0.15, 0.5, W_) * rim
    tw = T_ + 0.12 * np.sin(4 * W_ + 3 * T_) * W_
    R_ = R_ + 2.0 * np.sin(a1 * 1.3 + 1) * W_
    G = np.stack([np.sin(tw) * R_, 1.5 + np.cos(tw) * R_, z], -1)
    o = CR.sheet(P_ + "cloak", G, False)
    # (held off itself by more than its threads are apart it drew together into a knot; not at all, it sank flat)
    settle(o, np.broadcast_to(0.6 * sstep(0.06, 0.0, W_), G.shape[:2]).reshape(-1), frames, 0.40, 1.2, tension=20.0, itself=0.004)
    red = CR.wool(P_ + "red", "#86291f", "#541710", through=0.04, wet=0.04)
    next(n for n in red.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Sheen Weight"].default_value = 0.06       # (more drew pale seams along the folds)
    return [cloth(o, red, 0.004)]


# ---------------------------------------------------------------- his hair

def under_hair(p):
    """What his hair lies on: the tunic, and the hair beneath, which spans the hollow behind his bent neck. (Without that
    it went down into the hollow and up over his shoulders, and looked like two pieces: a wig and a cape.)"""
    q = np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], 1)
    return smin(trunk(q) - 2.0, chain(q, [(3.0, -5.0, 76.0), (4.5, 0.9, 63.5), (6.5, 6.6, 48.0)], [6.0, 6.6, 6.6], 2.0), 3.0)


def hair(o, dens=1.0):
    """Fair, to the shoulder blades, uncombed: it falls with his bent head, and the wind off the sea moves it a little."""
    P = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", P)
    N = np.empty(len(P), np.float32)
    o.data.vertices.foreach_get("normal", N)
    P, N = P.reshape(-1, 3) * 100, N.reshape(-1, 3)
    q = in_head(P)
    at = np.nonzero((q[:, 2] > -10) & (P[:, 2] > 60))[0]
    ar = np.zeros(len(P))
    for p in o.data.polygons:
        if p.center.z > 0.6:
            for v in p.vertices:
                ar[v] += p.area / len(p.vertices)
    P, N, q, ar = P[at], N[at], q[at], ar[at]
    keep = S.field
    S.field = lambda p, E=None, arms=True: np.minimum(field(p, None, False), under_hair(p.astype(np.float32)))        # it lies on the tunic, not in it
    m = D.hair_material(P_ + "hair", "#94724b", "#f4e2be", 0.44, 0.28)
    nt = m.node_tree
    # (lock by lock lighter and darker: dyed all alike it was a wig)
    lk, mr = nt.nodes.new("ShaderNodeAttribute"), nt.nodes.new("ShaderNodeMix")
    lk.attribute_name = "lock"
    mr.data_type, mr.blend_type = "RGBA", "MULTIPLY"
    mr.inputs[7].default_value = (0.62, 0.53, 0.44, 1)
    p = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    was = p.inputs["Base Color"].links[0].from_socket
    for a_, b_ in ((lk.outputs["Fac"], mr.inputs[0]), (was, mr.inputs[6]), (mr.outputs[2], p.inputs["Base Color"])):
        nt.links.new(a_, b_)
    b, out = (next(n for n in nt.nodes if n.type == t) for t in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"))
    tr, mx = nt.nodes.new("ShaderNodeBsdfTranslucent"), nt.nodes.new("ShaderNodeMixShader")
    tr.inputs[0].default_value, mx.inputs[0].default_value = (0.84, 0.72, 0.54, 1), 0.28
    nt.links.new(b.outputs[0], mx.inputs[1])
    nt.links.new(tr.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    g, w = np.array((0, 0, -1.0)), np.array((0.08, 0.13, 0.0))
    back = RH @ V3(0, 1.0, 0.1)
    # the higher it starts, the longer: so it all ends about his shoulder blades, and thins out there (the hair of the crown
    # used to stop at his shoulders, in a step above the hair of the nape, and that made a wig of it)
    # (in Cycles a strand is as thin as it really is: many ends all along the back were a veil he could be seen through;
    # so it is longer, a little thicker, and draws together into fewer locks, which end in points)
    ln = lambda p: 1.16 * (14.0 + 1.22 * (in_head(p)[:, 2] + 8.6)) * np.interp(in_head(p)[:, 1], [-7, -3, 2], [0.72, 0.88, 1.0])
    r = 0.00011 if dens >= 1 else 0.00026
    h = CR.grow(P_ + "hair", P, N, scalp(q) * ar + 1e-12, int(125000 * dens), 620, ln, 24, g, w, m, 7, r, stiff=0.40, wave=0.60, clump=0.66,
                flow=0.95 * back + 0.60 * g, fly=0.012, uneven=0.20)
    S.field = keep
    X = np.empty(len(h.data.points) * 3, np.float32)
    h.data.position_data.foreach_get("vector", X)
    R = X.reshape(len(h.data.curves), -1, 3)[:, 0] * 100
    rng = np.random.default_rng(12)
    C, shade = R[rng.choice(len(R), 260, replace=False)], rng.random(260) ** 1.6
    own = np.concatenate([((R[i:i + 4000, None] - C[None]) ** 2).sum(-1).argmin(1) for i in range(0, len(R), 4000)])
    h.data.attributes.new("lock", "FLOAT", "CURVE").data.foreach_set("value", (0.8 * shade[own] + 0.2 * rng.random(len(R))).astype(np.float32))
    return [h]


# ---------------------------------------------------------------- looking at him

VIEWS = {"back": ((0.0, 1, 0.12), 3.4, (0, -0.12, 0.44), 60), "right": ((-0.75, 0.75, 0.16), 3.4, (0, -0.2, 0.42), 60),
         "left": ((0.9, 0.35, 0.16), 3.4, (0, -0.2, 0.42), 60), "front": ((-0.35, -1, 0.15), 3.4, (0, -0.2, 0.42), 60),
         "hand": ((-0.9, -0.1, 0.25), 1.5, (-0.17, -0.52, 0.44), 85), "head": ((-0.75, 0.75, 0.1), 1.7, (0, -0.05, 0.68), 85)}


def look(views, res=(640, 560), samples=16):
    """Plain grey daylight, for judging shape."""
    import shore
    sc = bpy.context.scene
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.42, 0.46, 0.52, 1), 0.7
    sc.world = w
    for name, d, e in (("key", (-0.7, -0.5, 0.9), 2.6), ("rim", (0.8, -0.9, 0.5), 1.6)):
        ld = bpy.data.lights.new(name, "SUN")
        ld.energy, ld.angle = e, 0.25
        x = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(x)
        x.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    shore.setup(sc, res, samples)
    sc.view_settings.exposure = 0
    cd = bpy.data.cameras.new("c")
    cam = bpy.data.objects.new("c", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    out = os.path.join(ROOT, "renders", "iliad", "achilles")
    os.makedirs(out, exist_ok=True)
    for v in views:
        d, dist, at, lens = VIEWS[v]
        d = Vector(d).normalized()
        cam.location, cd.lens = Vector(at) + d * dist, lens
        cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"look_{v}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    T = time.time()
    say = lambda s: print(f"{s} {time.time() - T:.1f} s", flush=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    draft = "--draft" in argv
    parts, path = opt("--parts", "skin,tunic,cloak,hair").split(","), opt("--save", os.path.join(ROOT, "renders", "cache", "achilles.blend" if ARMS is FREE else "achilles_sit.blend"))
    kept = []
    if "--reuse" in argv:                   # what is not in --parts comes from the last time it was made
        made = dict(body="skin", tunic="tunic", cord="tunic", cloak="cloak", hair="hair")
        with bpy.data.libraries.load(path) as (src, dst):
            dst.objects = [n for n in src.objects if made[n.replace(P_, "")] not in parts]
        kept = [o for o in dst.objects]
        for o in kept:
            bpy.context.scene.collection.objects.link(o)
    body_ = bpy.data.objects.get(P_ + "body")
    if not body_:
        body_ = skin(0.8 if draft else 0.42)
        kept.append(body_)
    say(f"SKIN {len(body_.data.vertices)}")
    if "tunic" in parts or "cloak" in parts:
        under = solid()
        for name, make in (("tunic", tunic), ("cloak", cloak)):
            if name in parts:
                kept += make()
                say(name.upper())
        for o in under:
            bpy.data.objects.remove(o)
    if "hair" in parts:
        kept += hair(body_, 0.3 if draft else 1.0)
        say("HAIR")
    if not draft:
        bpy.data.libraries.write(path, set(kept), fake_user=True)
        say("SAVED")
    if "--look" in argv:
        look(opt("--look", "back").split(","))
        say("LOOKED")
