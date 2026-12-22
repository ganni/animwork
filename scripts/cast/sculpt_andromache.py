"""Andromache's second face, on the kit in sculpt.py: a woman's real proportions in place of a doll's. Her eyes are the
size of real eyes, the nose has wings and a base, the mouth is wider and flatter, the hairline lower, and her hair
falls in waves from the parting over the temples and the tops of the ears.

Importing this sets the kit up for her, as sculpt_hector.py and sculpt_baby.py do for theirs. Same units: centimetres
from the point between her eyes. The neck and body are the kit's own, so the rig, veil and dress still fit.
"""
import bpy, math
import numpy as np
import sculpt as S
import sculpt_dress as D
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

S.become("andx_", lids=(0.72, 0.46), lips=0.94, iris=("#2a150a", "#6b4020", "#50301a", "#1f0f08"))
(S.EX, S.EY, S.EZ), S.ER, S.EW, S.LID = S.SOCKET["andx_"], 1.6, 1.56, 0.17
D.BROW.update(color=("#1c110b", "#3a2417"), z=(1.5, 1.98, 2.16, 1.52), count=900, wide=1.25, radius=0.00005)
D.LASH = 0.62
SKULL = np.array((0, 0.9, 3.0)), np.array((6.95, 8.9, 8.1))
D.SK, D.SR = SKULL


def lip_curves(E):
    s, o = E["smile"], E["part"]
    cx, cz = 2.3 + 0.25 * s, -6.98 + 0.32 * s
    cy = -7.86 + (0.45 * s if s > 0 else 0.15 * s)
    upper = curve([(cx, cy, cz), (1.35, -8.46, -6.78 + 0.08 * s), (0.42, -8.93, -6.56), (0, -8.95, -6.68)], 9)
    lower = curve([(cx, cy, cz - 0.03), (1.4, -8.3, -7.28 - 0.7 * o + 0.08 * s), (0.6, -8.62, -7.5 - o),
                   (0, -8.68, -7.54 - o)], 9)
    seam = curve([(cx + 0.06, cy - 0.12, cz), (1.35, -8.78, -7.03 - 0.35 * o + 0.1 * s), (0.45, -9.26, -7.0 - 0.5 * o),
                  (0, -9.3, -7.08 - 0.5 * o)], 9)
    return upper, lower, seam


def head(Q, E):
    d = ellipsoid(Q, *(tuple(v) for v in SKULL))
    d = smin(d, ellipsoid(Q, (0, -2.1, -2.2), (5.5, 6.1, 7.5)), 2.2)
    # jaw: narrow, from below the ear to a small firm chin
    d = smin(d, chain(Q, curve([(4.8, 1.2, -2.2), (4.05, 0.0, -6.2), (2.0, -4.9, -9.0), (0, -6.5, -9.6)], 9),
                      [1.05] * 9), 2.6)
    d = smin(d, ellipsoid(Q, (0, -7.1, -9.35), (1.5, 1.2, 1.2)), 1.7)
    # cheekbone, the arch that runs from it back to the ear, and the soft cheek that hides most of both
    d = smin(d, ellipsoid(Q, (3.75, -4.75, -2.2), (2.0, 2.1, 1.6), 0.5), 2.2)
    d = smin(d, chain(Q, [(4.6, -4.0, -2.0), (5.9, -1.4, -1.4)], [0.9, 0.7]), 2.2)
    d = smin(d, ellipsoid(Q, (2.7, -5.2, -4.5), (2.3, 2.15, 2.6)), 2.0)
    d = smin(d, ellipsoid(Q, (3.75, -2.4, -4.8), (1.5, 3.0, 3.0)), 2.4)
    d = smin(d, ellipsoid(Q, (0, -6.65, -6.5), (2.7, 2.05, 2.7)), 1.5)               # the teeth under the lips
    # brow, and the socket under it
    d = smin(d, chain(Q, [(0.5, -7.3, 1.75), (2.6, -7.1, 2.15), (4.9, -5.2, 1.75)], [0.72, 0.74, 0.68]), 1.6)
    d = cut(d, ellipsoid(Q, (3.2, -8.75, 0.3), (2.15, 1.45, 1.3)), 1.1)
    d = cut(d, ball(Q, (1.5, -8.7, 0.35), 0.62), 0.8)
    d = cut(d, ellipsoid(Q, (6.7, -3.4, 3.2), (0.7, 2.4, 2.4)), 1.6)                 # temple
    # nose: broad root, straight bridge, a tip with its own planes, wings with a groove behind them
    d = smin(d, chain(Q, [(0.1, -6.9, 0.6), (0.35, -7.35, -1.8), (0.6, -7.75, -3.5)], [0.95, 1.05, 1.0], 0.3), 0.9)
    d = smin(d, chain(Q, [(0, -7.55, 1.6), (0, -8.42, -0.9), (0, -9.42, -3.25)], [0.58, 0.5, 0.52], 0.3), 0.8)
    d = smin(d, ellipsoid(Q, (0.12, -9.7, -3.7), (0.62, 0.62, 0.55)), 0.5)
    d = smin(d, ellipsoid(Q, (0.92, -8.62, -3.92), (0.36, 0.8, 0.42), 0.4), 0.5)
    d = smin(d, chain(Q, [(0, -9.62, -4.12), (0, -8.72, -4.66)], [0.25, 0.34]), 0.4)
    d = cut(d, ellipsoid(Q, (0.48, -8.98, -4.56), (0.22, 0.46, 0.24), 0.35), 0.16)
    d = cut(d, chain(Q, [(0, -8.98, -5.25), (0, -9.2, -6.15)], [0.1, 0.17]), 0.42)   # philtrum
    d = cut(d, chain(Q, [(2.0, -7.7, -5.0), (2.75, -7.0, -6.4)], [0.02, 0.02]), 0.6)        # nose to mouth, faint
    # lips
    u, l = S.lips(Q, E)
    d = smin(d, u, 0.26)
    d = smin(d, l, 0.3)
    d = cut(d, ellipsoid(Q, (0, -9.15, -8.45), (1.5, 0.75, 0.42)), 0.8)
    _, _, seam = lip_curves(E)
    o = E["part"]
    d = cut(d, chain(Q, seam, np.interp(np.linspace(0, 1, 9), [0, 0.3, 0.6, 1],
                                        [0.005, 0.02, 0.03 + 0.3 * o, 0.04 + 0.5 * o])), 0.09)
    if o > 0.05:
        d = cut(d, ellipsoid(Q, (0, -8.2, -7.04 - 0.5 * o), (1.2, 1.2, 0.05 + 0.6 * o)), 0.14)
    sm = max(E["smile"], 0.0)
    d = cut(d, ball(Q, (2.6 + 0.3 * sm, -8.15, -7.0 + 0.36 * sm), 0.02 + 0.12 * sm), 0.7)
    d = S.real_lids(d, Q, E)
    ear = ellipsoid(Q, (6.85, 1.1, -1.0), (0.55, 1.6, 2.75), -0.35)
    ear = cut(ear, ellipsoid(Q, (7.45, 0.8, -0.6), (0.5, 1.0, 1.75), -0.35), 0.3)
    ear = cut(ear, ball(Q, (7.15, 0.4, -1.1), 0.55), 0.3)
    return smin(d, ear, 0.35)


_hz = np.convolve(np.pad(np.interp(np.linspace(0, math.pi, 80), [0, 0.35, 0.7, 0.95, 1.15, 1.4, 1.7, 2.3, 3.15],
                                   [6.75, 6.7, 5.7, 4.1, 2.3, 0.4, -1.5, -6, -7.5]), 6, mode="edge"),
                  np.hanning(15)[1:-1] / np.hanning(15).sum(), "valid")
S.HAIR_Z = lambda a: np.interp(a, np.linspace(0, math.pi, 80), _hz)


def paint(P, E):
    """Skin with blood under it. Real faces are redder in the middle (nose, cheeks, lips, lids) and yellower on the
    forehead; the change from one to the other is most of what makes skin look alive."""
    Q = P.copy()
    Q[:, 0] = np.abs(Q[:, 0])

    def g(c, r):
        return np.exp(-(((Q - np.array(c)) / np.array(r)) ** 2).sum(1))
    col = np.tile(S.srgb("#cf9a78"), (len(P), 1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    mix("#d9ac86", 0.55 * g((0, -8, 4.6), (4.6, 4, 2.4)))
    mix("#bd6a55", 0.42 * g((3.9, -6.0, -3.0), (2.3, 3, 1.9)))
    mix("#b9644f", 0.45 * g((0.3, -9.8, -4.0), (1.5, 1.4, 0.95)))
    mix("#b4604c", 0.35 * g((1.4, -8.4, -4.3), (0.6, 0.9, 0.6)))
    mix("#bf7358", 0.3 * g((0, -8.3, -9.9), (1.5, 2, 0.9)))
    mix("#b85a48", 0.6 * g((7.2, 1.1, -1.1), (0.9, 2.2, 3)))
    mix("#985447", 0.5 * g((S.EX, -7.2, 0.75), (1.7, 1.5, 0.6)))
    mix("#935349", 0.5 * g((S.EX - 0.5, -7.2, -0.95), (1.4, 1.5, 0.5)))
    # shade under the brow hairs, so they grow out of something
    x = Q[:, 0]
    bz = np.interp(x, [1.2, 2.7, 4.1, 5.4], D.BROW["z"])
    mix("#6a4030", 0.42 * np.exp(-((Q[:, 2] - bz) / 0.26) ** 2) * sstep(1.0, 1.7, x) * sstep(5.5, 4.2, x) * (Q[:, 1] < -3))
    r = np.sqrt(((Q - np.array((S.EX, S.EY, S.EZ))) ** 2).sum(1))
    up, lo = S.lid_lines(Q[:, 0] - S.EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.08) ** 2) * (r < S.ER + S.LID + 0.1) \
        * (np.abs(Q[:, 0] - S.EX) < S.EW) * (Q[:, 1] < S.EY - 0.3)
    mix("#a04c42", 0.6 * rim)
    line = np.exp(-(np.abs(Q[:, 2] - up - 0.05) / 0.06) ** 2) * (r < S.ER + S.LID + 0.1) * (np.abs(Q[:, 0] - S.EX) < S.EW) \
        * (Q[:, 1] < S.EY - 0.3)
    mix("#2a1510", 0.6 * line)                                                        # the dark roots of the lashes
    u, l = S.lips(Q.astype(np.float32), E)
    lm = sstep(0.17, 0.0, np.minimum(u, l)) * (Q[:, 1] < -7.1) * sstep(2.55, 1.95, Q[:, 0])
    mix("#a5564d", 0.66 * lm)
    sd = chain(Q.astype(np.float32), lip_curves(E)[2], [0.1] * 9)
    mix("#6a2a28", 0.7 * lm * np.exp(-np.maximum(sd, 0) / 0.11))
    mix("#3a1512", 0.75 * sstep(0.08, 0.0, sd) * (Q[:, 1] < -7.0) * sstep(2.4, 1.6, Q[:, 0]))
    inside = sstep(-8.4, -8.1, Q[:, 1]) * (np.abs(Q[:, 2] + 7.08 + 0.5 * E["part"]) < 0.5) \
        * (Q[:, 0] < 1.35) * (Q[:, 1] < -6) * (E["part"] > 0.05)
    mix("#2a0c0c", inside)
    wet = np.maximum(lm * 0.3, rim * 0.8)
    if E.get("tear", 1):
        tz = P[:, 2]
        tx = np.interp(-tz, [0.6, 1.9, 2.9, 4.2], [3.5, 3.75, 3.75, 3.6])
        wet = np.maximum(wet, np.exp(-((P[:, 0] - tx) / 0.09) ** 2) * (tz < -0.5) * (tz > -4.2) * (P[:, 1] < -4))
    rng = np.random.default_rng(2)                                                     # a few freckles over the nose
    for fx, fz in np.stack([rng.normal(0, 2.7, 60), rng.normal(-2.0, 0.95, 60)], 1):
        k = np.exp(-(((P[:, 0] - fx) ** 2 + (P[:, 2] - fz) ** 2) / rng.uniform(0.035, 0.06) ** 2)) * (P[:, 1] < -5)
        mix("#8d5639", 0.3 * k)
    col = col * np.array((0.86, 0.86, 0.86))
    rag = 0.25 * np.sin(P[:, 0] * 5.1) * np.sin(P[:, 0] * 2.3 + P[:, 1] * 3.7)
    mix("#2a1913", sstep(-0.1, 1.5, S.hairline(P) + rag) * (P[:, 2] > -9) * 0.95)
    return np.concatenate([col, wet[:, None]], 1)


_skin = S.skin_material


def skin_material():
    m = S.fine_skin(_skin())
    for n in m.node_tree.nodes:                          # paler mottling: the kit's went blotchy on her
        if n.type == "MIX" and n.blend_type == "MULTIPLY":
            n.inputs[7].default_value = (0.96, 0.89, 0.86, 1)
    return m


# ---------------------------------------------------------------- hair

def over(a, w):
    """The direction on the skull at azimuth a from the front, w cm above the hairline."""
    zs = np.clip((S.HAIR_Z(np.abs(a)) + w - SKULL[0][2]) / SKULL[1][2], -0.985, 0.985)
    hz = np.sqrt(1 - zs ** 2)
    return np.stack([hz * np.sin(a), -hz * np.cos(a), zs], -1)


def hair(E, seed=3):
    """Parted in the middle. Under it a smooth layer combed back; over it, deep waves that fall from the parting along
    the hairline, over the temples and the tops of the ears, to the knot under the veil. The strands run along the edge
    of the forehead instead of ending there, so there is no row of roots to see."""
    rng = np.random.default_rng(seed)
    K = 34
    t = np.linspace(0, 1, K)[None]
    m = D.hair_material("andx_hair", "#140b07", "#54301a", 0.5, 0.1)
    total = []
    for sx in (1, -1):
        for fam, count, locks in (("under", 5500, 40), ("wave", 12500, 15)):
            lk = rng.integers(0, locks, count)
            dv = rng.random(count) - 0.5
            tight = 1.15 - 0.5 * sstep(0.05, 0.5, t) * (fam == "wave")
            v = np.clip((lk[:, None] + 0.5 + dv[:, None] * tight) / locks, 0, 1)
            a = 0.012 + 2.35 * t ** 1.12 * (0.93 + 0.14 * rng.random((count, 1)))
            # v: 0 along the forehead, 1 far back on the crown; the fan of the parting narrows toward the ear
            back = np.interp(v, [0, 1], [0.12, 4.5]) if fam == "wave" else np.interp(v, [0, 1], [0.5, 4.7])
            low = np.interp(v, [0, 1], [-1.15, 3.3]) if fam == "wave" else np.interp(v, [0, 1], [0.1, 4.6])
            k = sstep(0.0, 0.62, t)
            w = back * (1 - k) + low * k
            w = w + 1.8 * sstep(0.62, 1.0, t) * (1 - v)                                # gathered up to the knot
            ph = 0.55 * v + rng.normal(0, 0.035, locks)[lk][:, None]
            env = sstep(0.05, 0.22, t) * (1 - 0.6 * sstep(0.75, 1, t)) * (fam == "wave")
            swing = 2 * math.pi * (3.3 * t ** 0.92 + ph)
            w = w + 0.46 * env * np.sin(swing) * (0.5 + 0.5 * sstep(0.0, 0.25, v))
            layer = rng.random((count, 1)) ** 0.7
            round_ = 1 - (2 * dv[:, None]) ** 2
            rise = sstep(0.0, 0.16, t)
            if fam == "wave":
                full = 0.3 + 0.85 * sstep(0.0, 0.3, v)                                 # thin at the very edge
                lift = 0.03 + rise * full * (0.45 + 0.5 * layer + 0.6 * round_ * sstep(0.1, 0.4, t))
                lift = lift + 0.33 * env * np.cos(swing) * rise * (0.5 + 0.5 * sstep(0.0, 0.2, v))
                lift = lift + 0.75 * np.exp(-((a - 1.58) / 0.42) ** 2) * (1 - 0.5 * v)  # out over the ear
            else:
                lift = 0.02 + rise * (0.12 + 0.3 * layer)
            stray = (rng.random((count, 1)) < 0.05) * rng.random((count, 1)) * rise
            w = w + stray * 0.5 * np.sin(5 * t + 6 * rng.random((count, 1)))
            P, nrm = D.scalp(over(a, w), lift + 0.28 * stray)
            # under the veil the hair is pressed to the volume the veil was draped over
            vc, vr = np.array((0, 1.6, 3.7)), np.array((7.65, 8.8, 8.55))
            q = np.linalg.norm((P - vc) / vr, axis=-1)
            s = 1 + (1 / np.maximum(q, 1.0) - 1) * sstep(-3.4, -0.9, P[..., 1])
            P = vc + (P - vc) * s[..., None]
            P[..., 0] = np.maximum(P[..., 0], 0.012) * sx
            total.append(P)
    out = [D.curves("andx_hair", np.concatenate(total), 0.00017, m, taper=0.25)]
    # a few loose strands in front of each ear, each going its own way
    W, u = [], np.linspace(0, 1, K)
    for sx in (1, -1):
        for j, (pts, n) in enumerate((([(7.2, -1.2, 3.4), (7.35, -2.2, 0.8), (6.9, -3.0, -2.4), (6.6, -3.1, -5.2), (6.5, -2.7, -7.4)], 26),
                                      ([(7.3, 0.2, 1.4), (7.5, -0.6, -1.6), (7.1, -1.0, -4.4), (6.9, -1.0, -6.6)], 14))):
            g = S.curve(pts, K)
            for i in range(n):
                f = rng.uniform(0.45, 1.0)
                q = np.stack([np.interp(u * f, u, g[:, c]) for c in range(3)], 1)
                ang = 2 * math.pi * (1.55 * u * f) + j * 2 + sx + rng.normal(0, 0.35)
                amp = (0.34 + 0.12 * rng.random()) * sstep(0.08, 0.5, u)
                q = q + np.stack([0.5 * amp * np.cos(ang), amp * np.sin(ang), 0 * u], 1)
                q = q + rng.normal(0, 0.13, 3)[None] * (0.4 + 0.9 * u[:, None])
                q[:, 0] *= sx
                W.append(q)
    out.append(D.curves("andx_wisps", np.array(W), 0.000045, D.hair_material("andx_wisp", "#24150c", "#5e3a22", 0.5, 0.2), taper=0.1))
    # down along the hairline
    n = 900
    a0 = rng.uniform(-1.35, 1.35, n)
    f = np.linspace(0, 1, 7)[None] * rng.uniform(0.5, 1.2, (n, 1))
    sg = np.sign(a0)[:, None]
    P, _ = D.scalp(over(a0[:, None] + sg * 0.11 * f, 0.15 - 0.3 * rng.random((n, 1)) ** 2 + 0.25 * f), 0.01 + 0.09 * f)
    out.append(D.curves("andx_babyhair", P, 0.000045, m, taper=0.1))
    out.append(D.diadem())
    return out


def dress_face(skin, E):
    """Hair, brows, lashes and tears, all but the hair pinned to the skin."""
    hair(E)
    D.brows_lashes(skin, E)
    D.soft_brows(skin, E, 300, ("#2f1e14", "#644630"))


S.head, S.lip_curves, S.paint, S.skin_material = head, lip_curves, paint, skin_material
