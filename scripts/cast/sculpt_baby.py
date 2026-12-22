"""Astyanax, about a year old, sculpted whole with the kit in sculpt.py: head, body, arms and legs as one skin, soft
fine curls. Centimetres from the point between his eyes, S.AT["astx_"] times that in the film. The joints match the
old ast_rig, so its animation, hands and tunic still fit; his head is a baby's now, a quarter of his height (the old
one was as big as his father's).
"""
import bpy, math
import numpy as np
import sculpt as S
import sculpt_dress as D
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

# A real one-year-old's proportions: the eyes nearly a grown man's in the iris but in a small opening, close together
# and shallow; hardly a bridge to the nose; and everything below it short, the mouth where an adult's upper lip begins.
S.become("astx_", lids=(0.84, 0.54), lips=0.7, iris=("#1d110a", "#54381f", "#402817", "#1a0f09"))
(S.EX, S.EY, S.EZ), S.ER, S.EW, S.LID = S.SOCKET["astx_"], 1.52, 1.42, 0.17
S.MOUTH = (-9.0, -2.2)
D.BROW.update(color=("#5a3c24", "#8a6340"), z=(1.75, 1.98, 2.02, 1.6), count=10, wide=0.8, radius=0.00005)
D.LASH = 0.42
SKULL = np.array((0, 1.2, 3.5)), np.array((7.5, 9.0, 8.0))
D.SK, D.SR = SKULL

SHO, ELB, WRI = (11.0, 1.5, -22.8), (14.0, 0.3, -37.1), (15.2, 0.0, -46.4)
HIP, KNE, ANK = (6.0, 1.5, -50.1), (7.25, -0.4, -64.9), (7.25, 2.1, -76.9)


def lip_curves(E):
    s, o = E["smile"], E["part"]
    cx, cz = 1.9 + 0.7 * s, -4.74 + (0.85 if s > 0 else 0.5) * s
    cy = -7.42 + (0.4 * s if s > 0 else 0.12 * s)
    p = max(s, 0.0)                                 # smiling, the lips flatten against the gums
    upper = curve([(cx, cy, cz), (1.0 + 0.25 * p, -8.1, -4.8 + 0.12 * s), (0.36, -8.5 + 0.12 * p, -4.56),
                   (0, -8.54 + 0.12 * p, -4.7)], 9)
    lower = curve([(cx, cy, cz - 0.03), (1.0, -7.92, -5.3 - 0.7 * o + 0.08 * s), (0.42, -8.2, -5.52 - o),
                   (0, -8.24, -5.55 - o)], 9)
    seam = curve([(cx + 0.05, cy - 0.1, cz), (1.0, -8.36, -5.05 - 0.35 * o + 0.1 * s), (0.36, -8.8, -5.03 - 0.5 * o),
                  (0, -8.86, -5.12 - 0.5 * o)], 9)
    return upper, lower, seam


def lids(d, Q, E):
    """Soft lids with hardly a crease, a little skin over the inner corner, and a puffy roll under the eye."""
    e = np.array((S.EX, S.EY, S.EZ), np.float32)
    r = np.sqrt(((Q - e) ** 2).sum(1))
    d = smin(d, r - (S.ER + S.LID), 0.5)
    uu = Q[:, 0] - S.EX
    d = smin(d, ellipsoid(Q, (S.EX - S.EW - 0.05, S.EY - 1.22, -0.08), (0.4, 0.42, 0.34)), 0.4)
    up0 = S.lid_lines(uu, dict(E, up=0.5 + 0.5 * E["up"], close=0.62 * E.get("close", 0.0)))[0] + 0.3
    fold = np.sqrt((np.clip(np.abs(uu - 0.08) - 1.05, 0, None)) ** 2 + (Q[:, 2] - up0) ** 2)
    d = d + 0.06 * np.exp(-(fold / 0.11) ** 2) * sstep(S.EY, S.EY - 0.5, Q[:, 1])
    lo0 = S.lid_lines(uu, E)[1]
    d = d - 0.07 * np.exp(-((Q[:, 2] - lo0 + 0.3) / 0.24) ** 2) * np.exp(-(uu / 1.0) ** 2) * (Q[:, 1] < S.EY)
    up, lo = S.lid_lines(uu, E)
    o = np.maximum(Q[:, 2] - up, lo - Q[:, 2]) * 0.8
    o = np.maximum(o, Q[:, 1] - (S.EY - 0.2))
    o = np.maximum(o, (np.abs(uu) - S.EW + 0.1) * 0.7)
    return cut(d, o, 0.08)


def head(Q, E):
    d = ellipsoid(Q, *(tuple(v) for v in SKULL))
    d = smin(d, ellipsoid(Q, (0, -2.5, 4.4), (5.3, 5.5, 4.6)), 2.6)                  # the high round forehead
    d = smin(d, ellipsoid(Q, (0, -1.5, -1.3), (6.1, 6.3, 5.4)), 2.4)
    d = smin(d, ellipsoid(Q, (3.55, -4.45, -3.3), (2.75, 2.75, 2.45)), 2.0)          # full cheeks, level with the mouth
    d = smin(d, ellipsoid(Q, (3.1, -3.6, -5.0), (2.3, 2.6, 1.9)), 2.0)
    d = smin(d, ellipsoid(Q, (0, -3.9, -5.6), (4.3, 3.4, 2.6)), 2.0)
    d = smin(d, ball(Q, (0, -6.55, -6.95), 1.05), 1.3)                               # a small chin, set back
    d = smin(d, ellipsoid(Q, (0, -2.6, -7.6), (4.0, 3.6, 1.7)), 1.6)                 # and the soft one under it
    d = smin(d, ellipsoid(Q, (0, -6.5, -4.6), (2.3, 1.95, 1.9)), 1.4)
    d = cut(d, ellipsoid(Q, (2.8, -9.1, 0.15), (2.1, 1.45, 1.35)), 1.3)
    # nose: a low wide saddle, a small round tip turned up, soft wings
    d = smin(d, chain(Q, [(0, -6.95, 0.7), (0, -7.35, -0.9), (0, -8.2, -2.15)], [0.7, 0.62, 0.6], 0.3), 1.2)
    d = smin(d, ball(Q, (0, -8.62, -2.3), 0.6), 0.6)
    d = smin(d, ellipsoid(Q, (0.72, -7.95, -2.6), (0.4, 0.62, 0.38), 0.3), 0.55)
    d = smin(d, chain(Q, [(0, -8.6, -2.75), (0, -7.95, -3.15)], [0.22, 0.3]), 0.4)
    d = cut(d, ellipsoid(Q, (0.4, -8.28, -3.05), (0.2, 0.3, 0.2), 0.3), 0.14)
    d = cut(d, chain(Q, [(0, -8.2, -3.6), (0, -8.72, -4.35)], [0.08, 0.16]), 0.4)
    u, l = S.lips(Q, E)
    d = smin(d, u, 0.32)
    d = smin(d, l, 0.36)
    d = cut(d, ellipsoid(Q, (0, -8.65, -6.35), (1.2, 0.7, 0.36)), 0.7)               # under the lip
    _, _, seam = lip_curves(E)
    o = E["part"]
    d = cut(d, chain(Q, seam, np.interp(np.linspace(0, 1, 9), [0, 0.3, 0.6, 1],
                                        [-0.07, -0.01, 0.02 + 0.3 * o, 0.03 + 0.5 * o])), 0.09)
    if o > 0.05:
        d = cut(d, ellipsoid(Q, (0, -7.8, -5.08 - 0.5 * o), (0.95, 1.1, 0.05 + 0.6 * o)), 0.14)
    sm = max(E["smile"], 0.0)
    if sm > 0:          # the cheeks rise and round out, and fold a little beside the mouth
        def g(c, r):
            return np.exp(-(((Q - np.array(c, np.float32)) / np.array(r, np.float32)) ** 2).sum(1))
        d = d - 0.42 * sm * g((3.5, -6.6, -2.9), (1.5, 2.2, 1.25)) + 0.16 * sm * g((2.65, -7.3, -4.5), (0.35, 1.5, 0.8))
    d = lids(d, Q, E)
    ear = ellipsoid(Q, (7.1, 1.2, -1.2), (0.6, 1.5, 2.2), -0.45)
    ear = cut(ear, ellipsoid(Q, (7.72, 0.9, -0.95), (0.5, 0.95, 1.45), -0.45), 0.3)
    ear = cut(ear, ball(Q, (7.45, 0.45, -1.4), 0.45), 0.3)
    return smin(d, ear, 0.4)


BK, BZ = 0.909, 7.05            # the body below is written smaller and lower than the head's units: x, y and z times BK, then up BZ


def body(Q, arms=True):
    return BK * body_(np.stack([Q[:, 0] / BK, Q[:, 1] / BK, (Q[:, 2] - BZ) / BK], 1).astype(np.float32))


def body_(Q):
    d = cone(Q, (0, 1.6, -5.0), (0, 1.8, -20.0), 4.3, 4.8)
    d = smin(d, cone(Q, (0, 1.6, -21.5), (9.0, 1.5, -22.6), 4.6, 3.6), 2.5)
    d = smin(d, ellipsoid(Q, (0, 1.4, -30.0), (8.2, 6.8, 9.0)), 2.5)                 # (clear of the arms: they must not fuse)
    d = smin(d, ellipsoid(Q, (0, 0.3, -40.0), (9.7, 7.9, 8.6)), 2.5)                 # belly
    d = smin(d, ellipsoid(Q, (0, 1.8, -48.5), (9.6, 7.8, 6.2)), 2.5)
    d = smin(d, ellipsoid(Q, (4.6, 5.2, -50.0), (4.6, 4.4, 4.8)), 1.4)               # bottom
    d = cut(d, ellipsoid(Q, (0, -8.0, -42.5), (0.5, 1.0, 0.35)), 0.6)
    # arms and legs: soft tubes with a crease at each joint
    arm = smin(chain(Q, [SHO, (12.8, 1.0, -30.0), (13.8, 0.4, -35.6)], [3.6, 3.35, 2.9], 1.0),
               chain(Q, [(14.0, 0.2, -38.0), (14.6, 0.1, -41.5), WRI], [3.1, 3.2, 2.2], 1.0), 0.8)
    d = smin(d, arm, 0.4 + 0.9 * sstep(-27.0, -22.0, Q[:, 2]))
    leg = smin(chain(Q, [HIP, (6.7, 0.4, -56.5), (7.2, -0.1, -62.0)], [5.4, 5.6, 4.4], 1.2),
               chain(Q, [(7.2, -0.2, -65.6), (7.3, 1.2, -70.5), (7.25, 2.0, -75.0)], [4.0, 4.1, 3.1], 1.2), 0.8)
    d = smin(d, leg, 1.6)
    foot = smin(ellipsoid(Q, (7.3, 2.6, -78.2), (2.6, 3.0, 2.5)), ellipsoid(Q, (7.5, -2.6, -79.0), (2.9, 4.4, 1.7)), 1.6)
    toes = np.min([ball(Q, (5.5 + 1.15 * i, -6.7 + 0.32 * i, -79.0), 0.98 - 0.11 * i) for i in range(5)], 0)
    foot = smin(foot, toes, 0.35)
    return smin(d, foot, 1.0)


S.head, S.body = head, body
_hz = np.convolve(np.pad(np.interp(np.linspace(0, math.pi, 80), [0, 0.5, 0.9, 1.2, 1.5, 1.9, 2.5, 3.15],
                                   [7.9, 7.4, 5.8, 3.2, 1.2, -1.5, -5.0, -6.5]), 6, mode="edge"),
                  np.hanning(15)[1:-1] / np.hanning(15).sum(), "valid")
S.HAIR_Z = lambda a: np.interp(a, np.linspace(0, math.pi, 80), _hz)


def paint(P, E):
    Q = P.copy()
    Q[:, 0] = np.abs(Q[:, 0])

    def g(c, r):
        return np.exp(-(((Q - np.array(c)) / np.array(r)) ** 2).sum(1))
    col = np.tile(S.srgb("#dca27c"), (len(P), 1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    mix("#e2b48c", 0.5 * g((0, -8, 4.6), (4.6, 4, 2.4)))
    mix("#d8755f", 0.55 * g((4.1, -6.0, -3.2), (2.0, 3, 1.7)))
    mix("#d67a64", 0.4 * g((0, -8.9, -2.5), (1.1, 1.2, 0.8)))
    mix("#d8806a", 0.3 * g((0, -7.4, -6.9), (1.3, 1.6, 0.8)))
    mix("#d3705c", 0.5 * g((7.4, 1.2, -1.2), (0.9, 2.0, 2.4)))
    mix("#c47a6a", 0.4 * g((S.EX, -7.4, 0.8), (1.6, 1.5, 0.55)))
    mix("#bd7467", 0.35 * g((S.EX - 0.3, -7.4, -0.85), (1.3, 1.5, 0.45)))
    for c, r in ((KNE, 4.0), ((14.0, 3.0, -37.0), 3.0), ((7.4, -4.0, -79.5), 4.0), (WRI, 2.6)):
        mix("#d98a70", 0.4 * g((c[0] * BK, c[1] * BK, c[2] * BK + BZ), (r, r, r)))
    u, l = S.lips(Q.astype(np.float32), E)
    lm = sstep(0.17, 0.0, np.minimum(u, l)) * (Q[:, 1] < -6.8) * sstep(1.95, 1.4, Q[:, 0])
    mix("#c4675d", 0.62 * lm)
    sd = chain(Q.astype(np.float32), lip_curves(E)[2], [0.1] * 9)
    mix("#8a3a34", 0.6 * lm * np.exp(-np.maximum(sd, 0) / 0.11))
    mix("#3a1512", 0.7 * sstep(0.08, 0.0, sd) * (Q[:, 1] < -6.6) * sstep(1.8, 1.2, Q[:, 0]))
    r = np.sqrt(((Q - np.array((S.EX, S.EY, S.EZ))) ** 2).sum(1))
    up, lo = S.lid_lines(Q[:, 0] - S.EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.08) ** 2) * (r < S.ER + S.LID + 0.1) \
        * (np.abs(Q[:, 0] - S.EX) < S.EW) * (Q[:, 1] < S.EY - 0.3)
    mix("#b5604f", 0.5 * rim)
    line = np.exp(-(np.abs(Q[:, 2] - up - 0.05) / 0.06) ** 2) * (r < S.ER + S.LID + 0.1) * (np.abs(Q[:, 0] - S.EX) < S.EW) \
        * (Q[:, 1] < S.EY - 0.3)
    mix("#4a2a1c", 0.5 * line)                                                        # the roots of the lashes
    col = col * np.array((0.9, 0.86, 0.8))
    ear = np.clip(1.6 * g((7.4, 1.2, -1.2), (1.2, 2.2, 3.0)), 0, 1)
    mix("#5f4029", 0.6 * sstep(-0.6, 2.2, S.hairline(P)) * (P[:, 2] > -8) * (1 - ear))       # the scalp shows through
    return np.concatenate([col, np.maximum(lm * 0.3, rim * 0.8)[:, None]], 1)


_skin = S.skin_material


def skin_material():
    m = S.fine_skin(_skin(), pores=0.05, rough=0.5, spec=0.3)        # a baby's skin has no pores to see
    for n in m.node_tree.nodes:
        if n.type == "MIX" and n.blend_type == "MULTIPLY":
            n.inputs[7].default_value = (0.97, 0.89, 0.86, 1)
    return m


S.paint, S.lip_curves, S.skin_material = paint, lip_curves, skin_material


def brows(skin, E):
    D.soft_brows(skin, E, 110, ("#a47a56", "#c39a72"), wide=1.1, radius=0.00003, long=0.55, xs=(1.25, 2.25, 3.3, 4.2))


def curls(seed=8):
    """Fine loose ringlets, lying every way from the crown, over a bed of down; thin and short toward the edge, where a
    baby's hair has no line to it at all."""
    rng = np.random.default_rng(seed)
    K, locks, count = 15, 620, 21000
    n = rng.normal(size=(120000, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    above = D.SK[2] + n[:, 2] * D.SR[2] - S.HAIR_Z(np.arctan2(np.abs(n[:, 0]), -n[:, 1]))
    n = n[sstep(-0.9, 1.7, above) > rng.random(len(n))]
    m = D.hair_material("astx_hair", "#3f2d20", "#87684a", 0.65, 0.05)
    down(n[locks + count:locks + count + 9000], rng, m)
    C, R0 = n[:locks], n[locks:locks + count]
    count = len(R0)
    own = np.concatenate([(R0[i:i + 2000] @ C.T).argmax(1) for i in range(0, count, 2000)])
    crown = np.array((0.15, 0.45, 0.9))
    t = C - crown + rng.normal(0, 0.35, (locks, 3))
    c0, n0 = D.scalp(C, np.zeros(locks))
    r0, _ = D.scalp(R0, np.full(count, 0.02))
    t -= n0 * (t * n0).sum(1)[:, None]
    t /= np.linalg.norm(t, axis=1)[:, None]
    s = np.cross(n0, t)
    ph, turn, amp = 2 * math.pi * rng.random(locks), rng.choice((-1, 1), locks), 0.24 + 0.3 * rng.random(locks)
    edge = sstep(-0.5, 3.0, D.SK[2] + R0[:, 2] * D.SR[2] - S.HAIR_Z(np.arctan2(np.abs(R0[:, 0]), -R0[:, 1])))
    L = (2.3 + 1.6 * rng.random(locks))[own] * (0.7 + 0.5 * rng.random(count)) * (0.5 + 0.5 * edge)
    fly = (rng.random(count) < 0.1) * rng.random(count) * 0.9
    P = np.zeros((count, K, 3))
    for j, v in enumerate(np.linspace(0, 1, K)):
        ang = ph[own] + turn[own] * 2 * math.pi * 1.5 * v
        a = amp[own] * sstep(0.05, 0.5, v)
        q = (c0[own] + t[own] * (L * v)[:, None] + (r0 - c0[own]) * (1 - (0.15 + 0.5 * edge) * v)[:, None] - D.SK) / D.SR
        q /= np.linalg.norm(q, axis=1)[:, None]
        nn = q / D.SR
        nn /= np.linalg.norm(nn, axis=1)[:, None]
        h = 0.02 + 0.3 * sstep(0, 0.4, v) * (0.3 + 0.7 * edge) + fly * v
        P[:, j] = D.SK + q * D.SR + nn * (h + 0.6 * a * (1 + np.sin(ang)))[:, None] + s[own] * (a * np.cos(ang))[:, None]
    ear = (np.abs(P[..., 0]) > 6.6) & (np.abs(P[..., 1] - 1.2) < 2.2) & (P[..., 2] < 1.0)
    return D.curves("astx_hair", P[ear.mean(1) < 0.25], 0.00006, m, taper=0.2)


def down(n, rng, m):
    """Short soft hair lying close to the head, all of it turning out from the crown."""
    K, u = 7, np.linspace(0, 1, 7)
    c0, n0 = D.scalp(n, np.zeros(len(n)))
    t = n - np.array((0.15, 0.45, 0.9))
    t = t + 0.6 * np.cross(n0, t) + rng.normal(0, 0.16, t.shape)
    t -= n0 * (t * n0).sum(1)[:, None]
    t /= np.linalg.norm(t, axis=1)[:, None]
    L = 1.0 + 1.0 * rng.random(len(n))
    P = np.zeros((len(n), K, 3))
    for j, v in enumerate(u):
        q = (c0 + t * (L * v)[:, None] - D.SK) / D.SR
        P[:, j], _ = D.scalp(q, 0.01 + (0.05 + 0.16 * rng.random(1)) * v + 0 * L)
    ear = (np.abs(P[..., 0]) > 6.4) & (np.abs(P[..., 1] - 1.2) < 2.0) & (P[..., 2] < 0.6)
    return D.curves("astx_babyhair", P[ear.mean(1) < 0.2], 0.00006, m, taper=0.15)


def build(parts=("skin", "hair"), draft=False):
    skin = S.bust(h=0.36 if draft else 0.2, lo=(-20, -13, -69), hi=(20, 14, 14), keys=not draft)
    S.eyes()
    if "hair" in parts:
        curls()
        D.brows_lashes(skin, S.NEUTRAL)
        brows(skin, S.NEUTRAL)
        if not draft:
            D.ride(skin, list(bpy.data.objects))
    return skin
