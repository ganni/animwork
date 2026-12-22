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

S.become("astx_", lids=(1.02, 0.74), lips=0.72, iris=("#2a1a10", "#6b4a2c", "#54371f", "#23150c"))
D.BROW.update(color=("#7a5230", "#a87a4c"), z=(2.35, 2.85, 2.9, 2.2), count=170, wide=0.8, radius=0.00006)
D.LASH = 0.75
D.SK, D.SR = np.array((0, 1.2, 3.5)), np.array((7.7, 9.0, 8.0))

SHO, ELB, WRI = (11.0, 1.5, -22.8), (14.0, 0.3, -37.1), (15.2, 0.0, -46.4)
HIP, KNE, ANK = (6.0, 1.5, -50.1), (7.25, -0.4, -64.9), (7.25, 2.1, -76.9)


def head(Q, E):
    d = ellipsoid(Q, (0, 1.2, 3.5), (7.7, 9.0, 8.0))
    d = smin(d, ellipsoid(Q, (0, -2.4, 4.6), (5.4, 5.6, 4.8)), 2.5)                  # the high round forehead
    d = smin(d, ellipsoid(Q, (0, -1.6, -1.8), (6.3, 6.4, 5.8)), 2.4)
    d = smin(d, ellipsoid(Q, (3.7, -4.5, -3.7), (2.9, 2.9, 2.8)), 2.2)               # full cheeks
    d = smin(d, ellipsoid(Q, (0, -4.0, -6.9), (4.6, 3.6, 2.9)), 2.2)
    d = smin(d, ball(Q, (0, -7.0, -8.75), 1.25), 1.5)                                # a small round chin
    d = smin(d, ellipsoid(Q, (0, -2.6, -9.0), (4.0, 3.6, 1.6)), 1.6)                 # and the soft one under it
    d = smin(d, ellipsoid(Q, (0, -6.95, -6.2), (2.7, 2.2, 2.4)), 1.5)
    d = cut(d, ellipsoid(Q, (3.3, -9.2, 0.2), (2.4, 1.6, 1.7)), 1.4)
    # nose: hardly any bridge, a small upturned button
    d = smin(d, chain(Q, [(0, -7.0, 0.8), (0, -7.7, -1.6), (0, -8.75, -3.5)], [0.6, 0.5, 0.5], 0.3), 1.1)
    d = smin(d, ball(Q, (0, -9.0, -3.55), 0.66), 0.5)
    d = smin(d, ellipsoid(Q, (0.72, -8.35, -3.9), (0.42, 0.8, 0.4), 0.25), 0.9)
    d = cut(d, ellipsoid(Q, (0.4, -8.75, -4.32), (0.18, 0.3, 0.16), 0.3), 0.14)
    d = cut(d, chain(Q, [(0, -8.9, -5.0), (0, -9.3, -6.05)], [0.1, 0.2]), 0.45)
    u, l = S.lips(Q, E)
    d = smin(d, u, 0.35)
    d = smin(d, l, 0.4)
    _, _, seam = S.lip_curves(E)
    o = E["part"]
    d = cut(d, chain(Q, seam, np.interp(np.linspace(0, 1, 9), [0, 0.3, 0.6, 1],
                                        [0.02, 0.05, 0.07 + 0.3 * o, 0.08 + 0.5 * o])), 0.14)
    if o > 0.05:
        d = cut(d, ellipsoid(Q, (0, -8.3, -7.1 - 0.5 * o), (1.1, 1.2, 0.05 + 0.6 * o)), 0.14)
    d = S.lids(d, Q, E)
    ear = ellipsoid(Q, (7.3, 1.2, -1.4), (0.6, 1.6, 2.4), -0.45)
    ear = cut(ear, ellipsoid(Q, (7.95, 0.9, -1.1), (0.5, 0.95, 1.5), -0.45), 0.3)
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
    col = np.tile(S.srgb("#e3b08e"), (len(P), 1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    mix("#d9705c", 0.6 * g((4.6, -6.2, -3.6), (2.4, 3, 2.0)))
    mix("#d67a64", 0.5 * g((0, -9.2, -3.7), (1.2, 1.2, 0.9)))
    mix("#d8806a", 0.35 * g((0, -7.8, -8.4), (1.5, 1.6, 0.9)))
    mix("#d3705c", 0.55 * g((7.6, 1.2, -1.4), (0.9, 2.0, 2.6)))
    mix("#c98070", 0.35 * g((S.EX, -7.6, 1.0), (2.0, 1.6, 0.8)))
    for c, r in ((KNE, 4.0), ((14.0, 3.0, -37.0), 3.0), ((7.4, -4.0, -79.5), 4.0), (WRI, 2.6)):
        mix("#d98a70", 0.4 * g((c[0] * BK, c[1] * BK, c[2] * BK + BZ), (r, r, r)))
    u, l = S.lips(Q.astype(np.float32), E)
    lm = sstep(0.16, 0.02, np.minimum(u, l)) * (Q[:, 1] < -7.4) * sstep(2.15, 1.7, Q[:, 0])
    mix("#c8665c", 0.7 * lm)
    sd = chain(Q.astype(np.float32), S.lip_curves(E)[2], [0.1] * 9)
    mix("#3a1210", 0.8 * sstep(0.17, 0.02, sd) * (Q[:, 1] < -7.0) * sstep(2.2, 1.6, Q[:, 0]))
    r = np.sqrt(((Q - np.array((S.EX, S.EY, S.EZ))) ** 2).sum(1))
    up, lo = S.lid_lines(Q[:, 0] - S.EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.1) ** 2) * (r < S.ER + S.LID + 0.12) \
        * (np.abs(Q[:, 0] - S.EX) < 1.75) * (Q[:, 1] < S.EY - 0.3)
    mix("#c4685a", 0.5 * rim)
    col = col * np.array((0.86, 0.80, 0.77))
    ear = np.clip(1.6 * g((7.6, 1.2, -1.4), (1.2, 2.2, 3.0)), 0, 1)
    mix("#7d5535", 0.55 * sstep(-0.3, 1.6, S.hairline(P)) * (P[:, 2] > -8) * (1 - ear))      # the scalp shows through
    return np.concatenate([col, np.maximum(lm * 0.3, rim * 0.8)[:, None]], 1)


S.paint = paint


def curls(seed=8):
    """Fine loose ringlets, lying every way from the crown."""
    rng = np.random.default_rng(seed)
    K, locks, count = 13, 330, 13000
    n = rng.normal(size=(60000, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    z = D.SK[2] + n[:, 2] * D.SR[2]
    n = n[z > S.HAIR_Z(np.arctan2(np.abs(n[:, 0]), -n[:, 1])) + 0.5 * rng.random(len(n))]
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
    ph, turn, amp = 2 * math.pi * rng.random(locks), rng.choice((-1, 1), locks), 0.4 + 0.35 * rng.random(locks)
    L = (2.6 + 1.6 * rng.random(locks))[own] * (0.75 + 0.45 * rng.random(count))
    fly = (rng.random(count) < 0.1) * rng.random(count) * 0.9
    P = np.zeros((count, K, 3))
    for j, v in enumerate(np.linspace(0, 1, K)):
        ang = ph[own] + turn[own] * 2 * math.pi * 1.5 * v
        a = amp[own] * sstep(0.05, 0.5, v)
        q = (c0[own] + t[own] * (L * v)[:, None] + (r0 - c0[own]) * (1 - 0.7 * v) - D.SK) / D.SR
        q /= np.linalg.norm(q, axis=1)[:, None]
        nn = q / D.SR
        nn /= np.linalg.norm(nn, axis=1)[:, None]
        h = 0.02 + 0.45 * sstep(0, 0.4, v) + fly * v
        P[:, j] = D.SK + q * D.SR + nn * (h + 0.6 * a * (1 + np.sin(ang)))[:, None] + s[own] * (a * np.cos(ang))[:, None]
    ear = (np.abs(P[..., 0]) > 6.6) & (np.abs(P[..., 1] - 1.2) < 2.2) & (P[..., 2] < 1.0)
    m = D.hair_material("astx_hair", "#5a351a", "#b98048", 0.42, 0.3)
    return D.curves("astx_hair", P[ear.mean(1) < 0.25], 0.00012, m, taper=0.3)


def build(parts=("skin", "hair"), draft=False):
    skin = S.bust(h=0.36 if draft else 0.2, lo=(-20, -13, -69), hi=(20, 14, 14), keys=not draft)
    S.eyes()
    if "hair" in parts:
        curls()
        D.brows_lashes(skin, S.NEUTRAL)
        if not draft:
            D.ride(skin, list(bpy.data.objects))
    return skin
