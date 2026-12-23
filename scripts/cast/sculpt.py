"""The sculpting kit, and Andromache's sculpt. sculpt_hector.py and sculpt_baby.py reuse the kit: they set the
placement and the few shape settings below to their own (one character is built per Blender run).

The film's heads are a deformed ball with a nose, lids and a mouth stuck on. This one is a single continuous
surface sculpted as a signed distance field: skull, cheekbones, jaw, nose, lips, eyelids, neck, collarbones and
arms are smooth unions and cuts of simple volumes, meshed once and projected back onto the exact field.

Units here are centimetres, origin between the eyes: x toward her left, y backward (the face looks along -y),
z up. to_world() puts her in the film's rest space (metres, standing at the origin), matching the old rig.
"""
import bpy, math
import numpy as np

EYE_Z, EYE_Y = 1.545, -0.018            # where the origin sits in the old rig's rest space, metres
SCALE = 1.0                             # size of the whole sculpt
PRE = "andx_"                           # prefix of everything made for the character
AT = {"andx_": (-0.018, 1.545, 1.0), "hecx_": (-0.018, 1.757, 1.06), "astx_": (-0.012, 0.583, 0.88)}   # y, z, size
SOCKET = {"andx_": (3.14, -5.66, 0.0), "hecx_": (3.2, -5.72, 0.0), "astx_": (2.75, -5.95, 0.0)}   # the centre of the left eyeball, for those who differ from EX, EY, EZ
LIDS = (0.98, 0.68)                     # how far the upper and lower lids open
LIPS = 1.0                              # fullness of the lips
IRIS = ("#3a1d0c", "#8a5424", "#6a3a18", "#2c160b")      # from the pupil outward


def become(pre, lids=None, lips=None, iris=None):
    """Set the kit up for another character."""
    global PRE, EYE_Y, EYE_Z, SCALE, LIDS, LIPS, IRIS
    PRE = pre
    EYE_Y, EYE_Z, SCALE = AT[pre]
    LIDS, LIPS, IRIS = lids or LIDS, lips or LIPS, iris or IRIS

# the eyes
EX, EY, EZ, ER = 3.3, -5.6, 0.0, 1.95   # centre and radius of her left eyeball
LID = 0.21                              # lid thickness
EW = 1.75                               # half the width of the eye opening
MOUTH = (-10.5, -4.6)                   # the heights between which skin moves with the lips (a baby's sit higher)
MOUTH_FINE = (2.7, -8.4)                # half the width of the finely meshed mouth, and its lower end
CALM = None                             # for a face sculpted in another expression (sculpt_laugh.py): points to where they sit on the calm one
CLEAR = None                            # and which points are in front of its open mouth, where no hair may hang

NEUTRAL = dict(up=1.0, lo=1.0, droop=0.0, part=0.0, smile=0.0, brow_in=0.0, brow_up=0.0)
TENDER = dict(up=0.8, lo=0.8, droop=0.12, part=0.11, smile=0.3, brow_in=0.7, brow_up=0.1)


def to_world(P, at=None):
    """at: (y, z, size) of another character than the one the kit is set up for."""
    y, z, s = at or (EYE_Y, EYE_Z, SCALE)
    return np.stack([P[:, 0] * s / 100, P[:, 1] * s / 100 + y, P[:, 2] * s / 100 + z], 1)


def from_world(W, at=None):
    y, z, s = at or (EYE_Y, EYE_Z, SCALE)
    W = np.asarray(W, float)
    return np.stack([W[:, 0], W[:, 1] - y, W[:, 2] - z], 1) * 100 / s


# ---------------------------------------------------------------- field primitives (P is (n, 3), float32)

def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def cut(a, b, k):
    """a with b smoothly removed."""
    return -smin(-a, b, k)


def ball(P, c, r):
    return np.sqrt(((P - np.array(c, np.float32)) ** 2).sum(1)) - r


def ellipsoid(P, c, r, rz=0.0):
    q = P - np.array(c, np.float32)
    if rz:
        cs, sn = math.cos(rz), math.sin(rz)
        q = np.stack([q[:, 0] * cs + q[:, 1] * sn, -q[:, 0] * sn + q[:, 1] * cs, q[:, 2]], 1)
    r = np.array(r, np.float32)
    k0 = np.sqrt(((q / r) ** 2).sum(1))
    k1 = np.sqrt(((q / (r * r)) ** 2).sum(1))
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)


def cone(P, a, b, ra, rb):
    a, b = np.array(a, np.float32), np.array(b, np.float32)
    ab = b - a
    t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1)
    d = P - a - t[:, None] * ab
    return np.sqrt((d ** 2).sum(1)) - (ra + (rb - ra) * t)


def chain(P, pts, radii, k=0.0):
    d = None
    for a, b, ra, rb in zip(pts, pts[1:], radii, radii[1:]):
        e = cone(P, a, b, ra, rb)
        d = e if d is None else (smin(d, e, k) if k else np.minimum(d, e))
    return d


def curve(pts, n):
    """Catmull-Rom through pts, n samples."""
    p = np.array(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for u in np.linspace(0, len(pts) - 1 - 1e-6, n):
        i = int(u)
        t = u - i
        a, b, c, d = p[i:i + 4]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- features

def lid_lines(u, E):
    """Height of the upper and lower lid margins at u (cm outward from the eye's centre), for one eye."""
    t = np.clip(u / EW, -1, 1)
    tilt = (0.12 - E["droop"]) * t
    k = np.clip(1 - t * t, 0, 1)
    up = tilt + (LIDS[0] * E["up"]) * k ** 0.66 * (1 - 0.1 * t)
    lo = tilt - (LIDS[1] * E["lo"]) * k ** 0.8 * (1 + 0.18 * t)
    c = E.get("close", 0.0)
    if c:                       # a blink: both margins meet a little below the middle, the upper lid doing most
        m = lo + (up - lo) * 0.28
        up, lo = up + (m - up) * c, lo + (m - lo) * c
    return up, lo


def lip_curves(E):
    s, o = E["smile"], E["part"]
    cx, cz = 1.95 + 0.25 * s, -6.95 + 0.32 * s
    cy = -8.0 + (0.45 * s if s > 0 else 0.15 * s)       # smiling, the corners sink into the cheeks as they widen
    upper = curve([(cx, cy, cz), (1.2, -8.66, -6.82 + 0.08 * s), (0.45, -8.98, -6.6), (0, -8.98, -6.7)], 9)
    lower = curve([(cx, cy, cz - 0.03), (1.2, -8.5, -7.36 - 0.7 * o + 0.08 * s), (0.5, -8.72, -7.6 - o),
                   (0, -8.75, -7.63 - o)], 9)
    seam = curve([(cx + 0.06, cy - 0.12, cz), (1.2, -8.99, -7.08 - 0.35 * o + 0.1 * s), (0.45, -9.34, -7.06 - 0.5 * o),
                  (0, -9.38, -7.14 - 0.5 * o)], 9)
    return upper, lower, seam


def lips(P, E):
    up, lo, _ = lip_curves(E)
    w = np.linspace(0, 1, 9)
    u = chain(P, up, LIPS * np.interp(w, [0, 0.35, 0.72, 1], [0.1, 0.29, 0.37, 0.31]), 0.08)
    l = chain(P, lo, LIPS * np.interp(w, [0, 0.35, 0.72, 1], [0.1, 0.35, 0.46, 0.45]), 0.08)
    return u, l


def head(Q, E):
    """The head and the top of the neck. Q has x >= 0 (the face is symmetrical)."""
    # skull and face
    d = ellipsoid(Q, (0, 0.8, 3.3), (7.1, 8.9, 8.0))
    d = smin(d, ellipsoid(Q, (0, -2.3, -2.0), (5.7, 6.1, 7.4)), 2.2)
    # jaw: from below the ear to a small chin
    d = smin(d, chain(Q, [(5.0, 1.0, -2.0), (4.2, 0.0, -5.8), (2.2, -5.0, -8.6), (0, -6.8, -9.2)],
                      [1.1, 1.1, 1.1, 1.2]), 2.2)
    d = smin(d, ball(Q, (0, -7.35, -9.05), 1.3), 1.3)                                # chin
    d = smin(d, ellipsoid(Q, (3.9, -4.5, -2.3), (2.0, 2.4, 1.7), 0.5), 2.2)          # cheekbone
    d = smin(d, ellipsoid(Q, (2.7, -5.4, -4.7), (2.3, 2.2, 2.7)), 1.8)               # the full cheek below it
    d = smin(d, ellipsoid(Q, (0, -6.9, -6.3), (2.5, 2.1, 2.5)), 1.4)                 # the muzzle under the lips
    # brow: a soft ridge that runs out to the temple
    d = smin(d, chain(Q, [(0.5, -7.35, 2.2), (2.6, -7.05, 2.8), (4.9, -5.1, 2.2)], [0.7, 0.75, 0.7]), 1.8)
    # eye sockets, deepest at the inner corner
    d = cut(d, ellipsoid(Q, (3.3, -9.0, 0.35), (2.4, 1.65, 1.6)), 1.3)
    d = cut(d, ball(Q, (1.5, -8.8, 0.5), 0.65), 0.9)
    # nose: the straight Greek bridge from the brow, a small rounded tip
    d = smin(d, chain(Q, [(0, -7.5, 2.0), (0, -8.45, -1.2), (0, -9.45, -3.6)], [0.62, 0.5, 0.52], 0.3), 0.9)
    d = smin(d, ball(Q, (0, -9.8, -3.85), 0.6), 0.5)
    d = smin(d, ellipsoid(Q, (0.74, -8.75, -4.05), (0.42, 1.0, 0.42), 0.25), 1.15)   # wings
    d = smin(d, chain(Q, [(0, -9.6, -4.25), (0, -8.7, -4.7)], [0.26, 0.34]), 0.45)   # columella
    d = cut(d, ellipsoid(Q, (0.44, -8.85, -4.74), (0.21, 0.42, 0.26), 0.3), 0.2)     # nostrils
    d = cut(d, chain(Q, [(0, -9.1, -5.2), (0, -9.35, -6.1)], [0.12, 0.2]), 0.45)     # philtrum
    # lips, and the line where they meet
    u, l = lips(Q, E)
    d = smin(d, u, 0.3)
    d = smin(d, l, 0.32)
    d = cut(d, ellipsoid(Q, (0, -9.35, -8.5), (1.3, 0.75, 0.4)), 0.7)                # above the chin
    _, _, seam = lip_curves(E)
    o = E["part"]
    d = cut(d, chain(Q, seam, np.interp(np.linspace(0, 1, 9), [0, 0.3, 0.6, 1], [0.02, 0.05, 0.07 + 0.3 * o, 0.08 + 0.5 * o])), 0.14)
    if o > 0.05:
        d = cut(d, ellipsoid(Q, (0, -8.3, -7.1 - 0.5 * o), (1.1, 1.2, 0.05 + 0.6 * o)), 0.14)
    sm = max(E["smile"], 0.0)
    d = cut(d, ball(Q, (2.3 + 0.3 * sm, -8.2, -6.9 + 0.36 * sm), 0.12 + 0.1 * sm), 0.6)       # corner dimple
    d = lids(d, Q, E)
    # ear
    ear = ellipsoid(Q, (7.05, 1.0, -1.1), (0.55, 1.65, 2.8), -0.35)
    ear = cut(ear, ellipsoid(Q, (7.65, 0.7, -0.7), (0.5, 1.0, 1.75), -0.35), 0.3)
    ear = cut(ear, ball(Q, (7.35, 0.3, -1.2), 0.55), 0.3)
    d = smin(d, ear, 0.35)
    return d


def lids(d, Q, E):
    """Lids on the face d: a thin shell over the eyeball, cut open between the two margins."""
    e = np.array((EX, EY, EZ), np.float32)
    r = np.sqrt(((Q - e) ** 2).sum(1))
    d = smin(d, r - (ER + LID), 0.5)
    uu = Q[:, 0] - EX
    # the crease above the upper lid, following its margin
    up0 = lid_lines(uu, dict(E, up=0.5 + 0.5 * E["up"]))[0] + 0.4
    fold = np.sqrt((np.clip(np.abs(uu - 0.1) - 1.45, 0, None)) ** 2 + (Q[:, 2] - up0) ** 2)
    d = d + 0.08 * np.exp(-(fold / 0.15) ** 2) * sstep(EY, EY - 0.6, Q[:, 1])
    # and a faint fold under the lower one
    lo0 = lid_lines(uu, E)[1] - 0.55
    d = d + 0.05 * np.exp(-((Q[:, 2] - lo0) / 0.16) ** 2) * np.exp(-((uu + 0.4) / 1.2) ** 2) * (Q[:, 1] < EY)
    up, lo = lid_lines(uu, E)
    open_ = np.maximum(Q[:, 2] - up, lo - Q[:, 2]) * 0.8
    open_ = np.maximum(open_, Q[:, 1] - (EY - 0.2))
    open_ = np.maximum(open_, (np.abs(uu) - EW + 0.12) * 0.7)      # nothing is cut past the corners
    return cut(d, open_, 0.1)       # (the lids stay solid behind: a hollow shell is too thin for the mesh)


def real_lids(d, Q, E):
    """lids() at the scale of a real eye (set EX to LID to match), with a fuller fold of skin over the upper lid."""
    e = np.array((EX, EY, EZ), np.float32)
    r = np.sqrt(((Q - e) ** 2).sum(1))
    d = smin(d, r - (ER + LID), 0.42)
    uu = Q[:, 0] - EX
    d = smin(d, ellipsoid(Q, (EX - 1.62, -7.0, -0.12), (0.42, 0.42, 0.3)), 0.35)     # the inner corner
    up0 = lid_lines(uu, dict(E, up=0.5 + 0.5 * E["up"], close=0.62 * E.get("close", 0.0)))[0] + 0.33
    fold = np.sqrt((np.clip(np.abs(uu - 0.08) - 1.25, 0, None)) ** 2 + (Q[:, 2] - up0) ** 2)
    d = d + 0.085 * np.exp(-(fold / 0.11) ** 2) * sstep(EY, EY - 0.5, Q[:, 1])
    lo0 = lid_lines(uu, E)[1] - 0.42
    d = d + 0.035 * np.exp(-((Q[:, 2] - lo0) / 0.13) ** 2) * np.exp(-((uu + 0.35) / 1.0) ** 2) * (Q[:, 1] < EY)
    up, lo = lid_lines(uu, E)
    o = np.maximum(Q[:, 2] - up, lo - Q[:, 2]) * 0.8
    o = np.maximum(o, Q[:, 1] - (EY - 0.2))
    o = np.maximum(o, (np.abs(uu) - EW + 0.1) * 0.7)
    return cut(d, o, 0.08)


def body(Q, arms=True):
    d = cone(Q, (0, 2.2, -4.0), (0, 3.4, -19.0), 3.8, 4.1)                           # neck
    d = smin(d, cone(Q, (4.2, 2.4, -4.5), (1.2, -0.7, -20.4), 0.75, 0.55), 1.5)      # the long neck muscle
    d = smin(d, cone(Q, (1.5, 5.0, -14.0), (12.5, 4.4, -24.4), 1.5, 2.4), 3.0)       # trapezius
    d = smin(d, cone(Q, (0, 3.6, -26.0), (12.5, 3.2, -25.5), 5.2, 3.9), 2.5)         # shoulder girdle
    d = smin(d, ellipsoid(Q, (0, 3.6, -36.0), (12.4, 7.6, 15.5)), 3.2)               # ribcage
    d = smin(d, chain(Q, curve([(1.6, -1.3, -21.6), (6.0, -1.5, -21.6), (10.5, -0.1, -21.3), (14.5, 2.0, -21.8)], 9),
                      [0.6, 0.5] + [0.42] * 5 + [0.5, 0.5]), 1.5)                    # collarbone
    d = cut(d, ball(Q, (0, -2.6, -20.8), 0.8), 1.4)                                  # the hollow between them
    d = smin(d, ball(Q, (15.6, 2.9, -25.2), 4.1), 2.6)                               # shoulder
    if arms:
        d = smin(d, chain(Q, [(16.2, 3.0, -27.0), (18.7, 3.3, -38.3), (21.2, 3.8, -50.7), (22.6, 2.8, -60.7),
                              (24.3, 1.8, -72.3)], [3.8, 3.65, 2.9, 3.05, 2.15], 1.5), 1.6)
    d = smin(d, ellipsoid(Q, (6.0, -2.6, -38.5), (5.0, 4.6, 5.2)), 2.5)              # breast
    d = smin(d, ellipsoid(Q, (0, 3.0, -55.0), (9.8, 7.0, 13.0)), 3.5)                # waist
    return d


def field(P, E, arms=True):
    Q = P.astype(np.float32).copy()
    Q[:, 0] = np.abs(Q[:, 0])
    b = body(Q, arms)
    near = Q[:, 2] > -17.0
    if near.any():
        b[near] = smin(head(Q[near], E), b[near], 1.1)
    return b


# ---------------------------------------------------------------- meshing

def blocks(f, lo, hi, h, B=8):
    """Sample f on a grid of spacing h, evaluating only blocks the surface can pass through."""
    n = [int(math.ceil((b - a) / h / B)) for a, b in zip(lo, hi)]
    g = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing="ij"), -1).reshape(-1, 3)
    cen = (np.array(lo) + (g + 0.5) * B * h).astype(np.float32)
    dc = f(cen)
    V = np.repeat(np.repeat(np.repeat(np.where(dc < 0, -1, 1).astype(np.float32).reshape(n), B, 0), B, 1), B, 2)
    act = g[np.abs(dc) < B * h * 1.6]
    o = np.stack(np.meshgrid(*[np.arange(B)] * 3, indexing="ij"), -1).reshape(-1, 3)
    for i in range(0, len(act), 1200):
        a = act[i:i + 1200]
        idx = (a[:, None, :] * B + o[None]).reshape(-1, 3)
        V[idx[:, 0], idx[:, 1], idx[:, 2]] = f((np.array(lo) + idx * h).astype(np.float32))
    return V


def grad(f, P, e=0.02):
    K = np.array([(1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1)], np.float32)
    return sum(k * f(P + k * e)[:, None] for k in K) / (4 * e)


def nets(f, lo, hi, h, polish=4):
    """Surface nets: one vertex per cell the surface crosses, quads round every crossed edge, then every vertex
    walked onto the exact surface."""
    V = blocks(f, lo, hi, h)
    S = V < 0
    c = [S[i:S.shape[0] - 1 + i, j:S.shape[1] - 1 + j, k:S.shape[2] - 1 + k] for i in (0, 1) for j in (0, 1)
         for k in (0, 1)]
    anyc, allc = np.logical_or.reduce(c), np.logical_and.reduce(c)
    cells = np.argwhere(anyc & ~allc)
    ids = np.full(anyc.shape, -1, np.int32)
    ids[tuple(cells.T)] = np.arange(len(cells))
    # start at the mean of the edge crossings
    acc, cnt = np.zeros((len(cells), 3)), np.zeros(len(cells))
    for ax in range(3):
        oth = [a for a in range(3) if a != ax]
        for i in (0, 1):
            for j in (0, 1):
                a = cells.copy()
                a[:, oth[0]] += i
                a[:, oth[1]] += j
                b = a.copy()
                b[:, ax] += 1
                va, vb = V[tuple(a.T)], V[tuple(b.T)]
                m = (va < 0) != (vb < 0)
                t = np.where(m, va / np.where(m, va - vb, 1), 0)
                p = a.astype(float)
                p[:, ax] += t
                acc[m] += p[m]
                cnt[m] += 1
    P = (np.array(lo) + acc / cnt[:, None] * h).astype(np.float32)
    faces = []
    for ax in range(3):
        o1, o2 = (ax + 1) % 3, (ax + 2) % 3
        sl = [slice(1, -1)] * 3
        a, b = list(sl), list(sl)
        a[ax], b[ax] = slice(0, -1), slice(1, None)
        A, B = S[tuple(a)], S[tuple(b)]
        for flip, m in ((False, A & ~B), (True, ~A & B)):
            e = np.argwhere(m)
            off = np.ones(3, int)
            off[ax] = 0
            e = e + off
            q = []
            for d1, d2 in ((0, 0), (-1, 0), (-1, -1), (0, -1)):
                k = e.copy()
                k[:, o1] += d1
                k[:, o2] += d2
                q.append(ids[tuple(k.T)])
            q = np.stack(q, 1)
            faces.append(q[:, ::-1] if flip else q)
    F = np.concatenate(faces)
    F = F[(F >= 0).all(1)]
    return walk(f, P, h, polish), F


def walk(f, P, h, steps):
    """Move points onto the surface of f, at most half a cell per step."""
    for _ in range(steps):
        g = grad(f, P, min(0.02, h * 0.3))
        step = f(P)[:, None] * g / np.maximum((g ** 2).sum(1), 0.2)[:, None]
        ln = np.linalg.norm(step, axis=1)[:, None]
        P = P - step * np.minimum(1, 0.5 * h / np.maximum(ln, 1e-9))
    return P.astype(np.float32)


def relax(f, P, F, h, rounds=3):
    """Even out the spacing: move each vertex toward its neighbours' mean, then back onto the surface."""
    for _ in range(rounds):
        acc, cnt = np.zeros_like(P), np.zeros(len(P), np.float32)
        for i in range(4):
            a, b = F[:, i], F[:, (i + 1) % 4]
            for k in range(3):
                acc[:, k] += np.bincount(a, P[b, k], len(P)) + np.bincount(b, P[a, k], len(P))
            cnt += np.bincount(a, minlength=len(P)) + np.bincount(b, minlength=len(P))
        P = walk(f, P + 0.5 * (acc / np.maximum(cnt, 1)[:, None] - P), h, 2)
    return P


def refine(f, P, F, where, h):
    """Split the quads whose centre passes where() into four and put the new vertices on the surface. Quads next
    to the split area take the extra midpoints as corners, so nothing cracks. Returns P, F, ngons."""
    m = where(P[F].mean(1))
    S, K = F[m], F[~m]
    e = np.sort(np.stack([S, np.roll(S, -1, 1)], -1).reshape(-1, 2), 1).astype(np.int64)
    key = e[:, 0] * len(P) + e[:, 1]
    uq, first, inv = np.unique(key, return_index=True, return_inverse=True)
    mid = len(P) + inv.reshape(-1, 4)
    cen = len(P) + len(uq) + np.arange(len(S))
    new = np.concatenate([(P[e[first, 0]] + P[e[first, 1]]) / 2, P[S].mean(1)])
    Q = np.concatenate([np.stack([S[:, i], mid[:, i], cen, mid[:, i - 1]], 1) for i in range(4)])
    e2 = np.sort(np.stack([K, np.roll(K, -1, 1)], -1), 2).astype(np.int64)
    k2 = e2[..., 0] * len(P) + e2[..., 1]
    pos = np.clip(np.searchsorted(uq, k2), 0, len(uq) - 1)
    hit = uq[pos] == k2
    edge = hit.any(1)
    ngons = []
    for q, hh, pp in zip(K[edge], hit[edge], pos[edge]):
        g = []
        for i in range(4):
            g.append(int(q[i]))
            if hh[i]:
                g.append(len(P) + int(pp[i]))
        ngons.append(g)
    P = np.concatenate([P, walk(f, new, h / 2, 3)])
    return P, np.concatenate([K[~edge], Q]), ngons


def mesh(name, P, F, mat=None, attrs=None, ngons=()):
    """A smooth mesh in the film's rest space from points in centimetres. attrs: {name: (n, 4) colours}."""
    me = bpy.data.meshes.new(name)
    W = to_world(P)
    me.vertices.add(len(W))
    me.vertices.foreach_set("co", W.reshape(-1).astype(np.float32))
    k = F.shape[1]
    tail = [v for g in ngons for v in g]
    starts = len(F) * k + np.cumsum([0] + [len(g) for g in ngons])[:len(ngons)]
    me.loops.add(len(F) * k + len(tail))
    me.loops.foreach_set("vertex_index", np.concatenate([F.reshape(-1), np.array(tail, int)]).astype(np.int32))
    me.polygons.add(len(F) + len(ngons))
    me.polygons.foreach_set("loop_start", np.concatenate([np.arange(0, len(F) * k, k), starts]).astype(np.int32))
    me.update(calc_edges=True)
    me.validate()
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    for key, v in (attrs or {}).items():
        a = me.color_attributes.new(key, "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", v.reshape(-1).astype(np.float32))
    r = me.attributes.new("rest", "FLOAT_VECTOR", "POINT")
    r.data.foreach_set("vector", P.reshape(-1).astype(np.float32))
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if mat:
        me.materials.append(mat)
    return ob


# ---------------------------------------------------------------- skin

def srgb(h):
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def hairline(P):
    """Signed height above the hairline, cm (positive: scalp)."""
    a = np.arctan2(np.abs(P[:, 0]), -(P[:, 1] - 0.8))
    return P[:, 2] - HAIR_Z(a)


def HAIR_Z(a):
    """Height of the hairline at azimuth a from the front, smooth all the way round."""
    k = np.linspace(0, math.pi, 80)
    z = np.interp(k, [0, 0.35, 0.75, 1.0, 1.2, 1.45, 1.75, 2.3, 3.15], [7.3, 7.2, 6.1, 4.4, 2.2, 0.2, -1.6, -6, -7.5])
    z = np.convolve(np.pad(z, 6, mode="edge"), np.hanning(15)[1:-1] / np.hanning(15).sum(), "valid")
    return np.interp(a, k, z)


def paint(P, E):
    """Skin colour at every vertex: flush where blood is near the surface, lips, lid rims, scalp under the hair.
    The fourth channel is wetness (lips, the rims of the lids)."""
    Q = P.copy()
    Q[:, 0] = np.abs(Q[:, 0])

    def g(c, r):
        return np.exp(-(((Q - np.array(c)) / np.array(r)) ** 2).sum(1))[:, None]
    col = np.tile(srgb("#d79f7c"), (len(P), 1))
    wet = np.zeros(len(P))

    def mix(c, k):
        nonlocal col
        k = np.clip(k if np.ndim(k) == 2 else np.asarray(k)[:, None], 0, 1)
        col = col * (1 - k) + srgb(c) * k
    mix("#e6b792", 0.5 * g((0, -8, 5), (4.5, 4, 2.5)))                       # forehead catches more light
    mix("#c86a58", 0.5 * g((4.0, -6.2, -3.0), (2.1, 3, 1.7)))                # cheeks
    mix("#c8705c", 0.5 * g((0, -10, -4.1), (1.2, 1.2, 0.9)))                 # nose tip
    mix("#cc7a62", 0.3 * g((0, -8.5, -9.7), (1.4, 2, 0.9)))                  # chin
    mix("#c4604e", 0.6 * g((7.4, 1, -1.2), (0.9, 2.2, 3)))                   # ears
    mix("#a8604f", 0.45 * g((EX, -7.6, 0.9), (2.0, 1.6, 0.8)))               # upper lids
    mix("#a9685f", 0.35 * g((EX - 0.2, -7.6, -1.0), (1.6, 1.6, 0.55)))       # tired shade below the eyes
    r = np.sqrt(((Q - np.array((EX, EY, EZ))) ** 2).sum(1))
    up, lo = lid_lines(Q[:, 0] - EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.1) ** 2) * (r < ER + LID + 0.12) \
        * (np.abs(Q[:, 0] - EX) < 1.75) * (Q[:, 1] < EY - 0.3)
    mix("#b4554a", 0.6 * rim)
    u, l = lips(Q.astype(np.float32), E)
    _, _, seam = lip_curves(E)
    lm = sstep(0.16, 0.02, np.minimum(u, l)) * (Q[:, 1] < -7.4) * sstep(2.15, 1.7, Q[:, 0])
    mix("#b4615a", 0.72 * lm)
    sd = chain(Q.astype(np.float32), seam, [0.1] * 9)
    mix("#6a2a28", 0.75 * lm * np.exp(-np.maximum(sd, 0) / 0.12))
    mix("#250b0b", 0.85 * sstep(0.17, 0.02, sd) * (Q[:, 1] < -7.0) * sstep(2.2, 1.6, Q[:, 0]))   # inside, when they part
    inside = sstep(-8.5, -8.2, Q[:, 1]) * (np.abs(Q[:, 2] + 7.15 + 0.5 * E["part"]) < 0.5) \
        * (Q[:, 0] < 1.25) * (Q[:, 1] < -6) * (E["part"] > 0.05)
    mix("#2a0c0c", inside)
    wet = np.maximum(lm * 0.15, rim * 0.8)
    if E.get("tear", 1):            # the wet track a tear has left down her left cheek (the camera's side in shot 10)
        tz = P[:, 2]
        tx = np.interp(-tz, [0.7, 1.9, 2.9, 4.2], [3.75, 3.95, 3.85, 3.6])
        wet = np.maximum(wet, np.exp(-((P[:, 0] - tx) / 0.1) ** 2) * (tz < -0.7) * (tz > -4.2) * (P[:, 1] < -4))
    rag = 0.25 * np.sin(P[:, 0] * 5.1) * np.sin(P[:, 0] * 2.3 + P[:, 1] * 3.7)
    col = col * np.array((0.74, 0.69, 0.66))            # an olive skin that holds its colour under the film's strong key
    mix("#2a1913", sstep(-0.3, 1.1, hairline(P) + rag) * (P[:, 2] > -9) * 0.97)
    return np.concatenate([col, wet[:, None]], 1)


def skin_material():
    m = bpy.data.materials.new(PRE + "skin")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    at = N.new("ShaderNodeVertexColor")
    at.layer_name = "skin"
    rest = N.new("ShaderNodeAttribute")
    rest.attribute_name = "rest"

    def noise(scale, detail):
        n = N.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, detail
        L.new(rest.outputs["Vector"], n.inputs["Vector"])
        return n.outputs[0]
    # mottling: blood and pigment are never even
    mx = N.new("ShaderNodeMix")
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    rg = N.new("ShaderNodeMapRange")
    rg.inputs["From Min"].default_value, rg.inputs["From Max"].default_value = 0.35, 0.7
    L.new(noise(0.9, 4), rg.inputs["Value"])
    L.new(rg.outputs[0], mx.inputs[0])
    mx.inputs[7].default_value = (0.93, 0.8, 0.76, 1)
    L.new(at.outputs["Color"], mx.inputs[6])
    L.new(mx.outputs[2], b.inputs["Base Color"])
    # roughness: skin 0.45, wet places 0.2
    rr = N.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = 0.47, 0.22
    L.new(at.outputs["Alpha"], rr.inputs["Value"])
    L.new(rr.outputs[0], b.inputs["Roughness"])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.12, 0.0006
    L.new(noise(14, 3), bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Subsurface Weight"].default_value = 0.3      # (0.5 went waxy pink under the film's key light)
    b.inputs["Subsurface Radius"].default_value = (1.0, 0.32, 0.18)
    b.inputs["Subsurface Scale"].default_value = 0.006
    b.inputs["Specular IOR Level"].default_value = 0.42
    return m


def fine_skin(m, pores=0.22, rough=0.52, spec=0.36):
    """A skin_material() with pores that show, uneven oil, and the fine down that catches a low sun at the edge."""
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    rest = next(n for n in N if n.type == "ATTRIBUTE")
    bp = next(n for n in N if n.type == "BUMP")
    vo = N.new("ShaderNodeTexVoronoi")
    vo.feature, vo.inputs["Scale"].default_value = "SMOOTH_F1", 9.0
    L.new(rest.outputs["Vector"], vo.inputs["Vector"])
    bp2 = N.new("ShaderNodeBump")
    bp2.inputs["Strength"].default_value, bp2.inputs["Distance"].default_value = pores, 0.0007
    L.new(vo.outputs["Distance"], bp2.inputs["Height"])
    L.new(bp.outputs[0], bp2.inputs["Normal"])
    L.new(bp2.outputs[0], b.inputs["Normal"])
    rr = b.inputs["Roughness"].links[0].from_node
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = rough, 0.36     # (wetter, the lid rims drew white lines)
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Sheen Weight"].default_value, b.inputs["Sheen Roughness"].default_value = 0.14, 0.35
    b.inputs["Sheen Tint"].default_value = (1.0, 0.8, 0.66, 1)
    b.inputs["Subsurface Weight"].default_value = 0.35
    b.inputs["Subsurface Radius"].default_value = (1.0, 0.3, 0.16)
    return m


# ---------------------------------------------------------------- eyes

def eye_material():
    """Painted on the eyeball by angle from the gaze: a shaded white, a dark limbal ring, a streaked iris that is
    lighter at the bottom (light crossing the cornea), the pupil."""
    m = bpy.data.materials.new(PRE + "eye")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    nrm = N.new("ShaderNodeVectorMath")
    nrm.operation = "NORMALIZE"
    L.new(tc.outputs["Object"], nrm.inputs[0])
    L.new(nrm.outputs[0], sep.inputs[0])

    def math_(op, a, v=None):
        n = N.new("ShaderNodeMath")
        n.operation = op
        for i, s in enumerate((a, v)):
            if s is None:
                continue
            if isinstance(s, (int, float)):
                n.inputs[i].default_value = s
            else:
                L.new(s, n.inputs[i])
        return n.outputs[0]
    rad = math_("SQRT", math_("ADD", math_("MULTIPLY", sep.outputs[0], sep.outputs[0]),
                              math_("MULTIPLY", sep.outputs[2], sep.outputs[2])))
    front = math_("LESS_THAN", sep.outputs[1], 0.0)
    ang = math_("ARCTAN2", sep.outputs[0], sep.outputs[2])
    cmb = N.new("ShaderNodeCombineXYZ")
    L.new(math_("MULTIPLY", ang, 6.0), cmb.inputs[0])
    L.new(math_("MULTIPLY", rad, 3.0), cmb.inputs[1])
    ns = N.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 3.0, 4.0
    L.new(cmb.outputs[0], ns.inputs["Vector"])
    wob = math_("ADD", rad, math_("MULTIPLY", math_("SUBTRACT", ns.outputs[0], 0.5), 0.05))
    rp = N.new("ShaderNodeValToRGB")
    stops = [(0.0, "#030202"), (0.185, "#040302"), (0.21, IRIS[0]), (0.27, IRIS[1]), (0.36, IRIS[2]),
             (0.425, IRIS[3]), (0.455, "#1c100a"), (0.49, "#b9a596"), (0.56, "#d9cdc0"), (1.0, "#c9a595")]
    cr = rp.color_ramp
    for i, (p, c) in enumerate(stops):
        e = cr.elements[0] if i == 0 else cr.elements[1] if i == len(stops) - 1 else None
        if e is None:
            continue
        e.position, e.color = p, (*srgb(c), 1)
    for p, c in stops[1:-1]:
        cr.elements.new(p).color = (*srgb(c), 1)
    L.new(wob, rp.inputs[0])
    # streaks, then the light pooling low in the iris and the lid's shade across the top
    sk = N.new("ShaderNodeMix")
    sk.data_type, sk.blend_type = "RGBA", "OVERLAY"
    sk.inputs[0].default_value = 0.5
    L.new(rp.outputs[0], sk.inputs[6])
    L.new(ns.outputs[0], sk.inputs[7])
    gr = N.new("ShaderNodeMapRange")
    gr.inputs["From Min"].default_value, gr.inputs["From Max"].default_value = 0.42, -0.35
    gr.inputs["To Min"].default_value, gr.inputs["To Max"].default_value = 0.35, 1.45
    L.new(sep.outputs[2], gr.inputs["Value"])
    ml = N.new("ShaderNodeMix")
    ml.data_type, ml.blend_type = "RGBA", "MULTIPLY"
    ml.inputs[0].default_value = 1.0
    L.new(sk.outputs[2], ml.inputs[6])
    L.new(gr.outputs[0], ml.inputs[7])
    L.new(ml.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.28
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Subsurface Weight"].default_value = 0.0
    return m


def eyes(gaze=None):
    """Two eyeballs with a slight corneal bulge. gaze: a point in cm they look at."""
    from mathutils import Vector
    mat, out = eye_material(), []
    for s, sx in (("L", 1), ("R", -1)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=ER * SCALE / 100,
                                             rotation=(0, 0, 0))
        ob = bpy.context.object
        ob.name = PRE + "eye" + s
        me = ob.data
        co = np.zeros(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)
        co = np.stack([co[:, 0], -co[:, 2], co[:, 1]], 1)            # pole forward, so the iris is evenly meshed
        rad = np.hypot(co[:, 0], co[:, 2]) / (ER * SCALE / 100)
        co[:, 1] -= np.where(co[:, 1] < 0, 0.0012 * np.clip(1 - (rad / 0.5) ** 2, 0, 1), 0)
        me.vertices.foreach_set("co", co.reshape(-1))
        me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
        me.update()
        me.materials.append(mat)
        c = (sx * EX, EY, EZ)
        ob.location = to_world(np.array([c]))[0]
        if gaze is not None:
            d = Vector(gaze) - Vector(c)
            ob.rotation_euler = Vector((0, -1, 0)).rotation_difference(d).to_euler()
        out.append(ob)
    return out


# ---------------------------------------------------------------- expressions as shape keys
# Each key is the same sculpt with one setting changed. The mesh is built once, from the neutral face; for a key,
# every vertex of the face is first carried to roughly where it belongs (lid skin slides over the eye, lips follow
# their curves, the brow rides up the forehead) and then walked onto the exact surface of the changed sculpt.

KEYS = {"close": dict(close=1.0), "lower": dict(up=0.55), "squint": dict(lo=0.55), "wide": dict(up=1.22),
        "droop": dict(droop=0.3), "smile": dict(smile=1.0), "frown": dict(smile=-0.8), "part": dict(part=0.5),
        "brow_in": dict(brow_in=1.0), "brow_up": dict(brow_up=1.0)}


def key_values(E):
    """Shape key values that give expression E on the neutral mesh."""
    return {"close": E.get("close", 0.0), "lower": max(0.0, (1 - E["up"]) / 0.45), "wide": max(0.0, (E["up"] - 1) / 0.22),
            "squint": max(0.0, (1 - E["lo"]) / 0.45), "droop": E["droop"] / 0.3, "smile": max(E["smile"], 0.0),
            "frown": max(-E["smile"], 0.0) / 0.8, "part": E["part"] / 0.5, "brow_in": E["brow_in"],
            "brow_up": E["brow_up"]}


def brow_lift(x, E):
    """How far the skin of the brow rises at |x| for the brow settings of E, cm."""
    bi, bu = E["brow_in"], E["brow_up"]
    return np.interp(np.abs(x), [0.6, 1.25, 2.7, 4.1, 5.5, 6.5],
                     [0.45 * bi + 0.4 * bu, 0.6 * bi + 0.5 * bu, 0.28 * bi + 0.6 * bu, 0.5 * bu - 0.1 * bi,
                      0.3 * bu - 0.15 * bi, 0.1 * bu])


def warp(P, E0, E1):
    """Carry neutral-face points P (cm) to about where they sit in expression E1."""
    Q = P.copy()
    x, ax = P[:, 0], np.abs(P[:, 0])
    # lids: skin above the upper margin and below the lower slides with it, fading out over 1.3 and 0.9 cm
    uu = ax - EX
    up0, lo0 = lid_lines(uu, E0)
    up1, lo1 = lid_lines(uu, E1)
    r = np.sqrt((ax - EX) ** 2 + (P[:, 1] - EY) ** 2 + (P[:, 2] - EZ) ** 2)
    near = sstep(EW + 0.6, EW - 0.15, np.abs(uu)) * sstep(ER + LID + 1.2, ER + LID + 0.5, r) * (P[:, 1] < EY + 0.4)
    z = P[:, 2]
    top, bot = up0 + 1.3, lo0 - 0.9
    zu = np.where(z >= up0, up1 + (z - up0) * (top - up1) / (top - up0), z)
    zu = np.where(z > top, z, zu)
    zl = np.where(z <= lo0, lo1 - (lo0 - z) * (lo1 - bot) / (lo0 - bot), z)
    zl = np.where(z < bot, z, zl)
    Q[:, 2] += ((np.where(z >= up0, zu, zl)) - z) * near
    # brows: the forehead skin rides up, most at the brow line, less above; the lids stay with their margins
    db = brow_lift(x, E1) - brow_lift(x, E0)
    wb = np.where(z < 2.4, np.exp(-((z - 2.4) / 1.1) ** 2), np.exp(-((z - 2.4) / 3.0) ** 2))
    wb *= sstep(up0 + 0.25, up0 + 1.1, z) * sstep(6.8, 5.6, ax) * (P[:, 1] < -3.0)
    Q[:, 2] += db * wb
    Q[:, 0] -= np.sign(x) * 0.18 * (E1["brow_in"] - E0["brow_in"]) * wb * sstep(3.2, 1.2, ax) * sstep(0.1, 0.9, ax)
    # mouth: every point near the lips follows the nearest parts of their curves
    C0, C1 = (np.concatenate(lip_curves(e)) for e in (E0, E1))
    m = (P[:, 1] < -5.5) & (ax < 4.2) & (z > MOUTH[0]) & (z < MOUTH[1])
    if m.any() and np.abs(C1 - C0).max() > 1e-6:
        p = P[m].copy()
        sgn = np.sign(p[:, 0])
        p[:, 0] = np.abs(p[:, 0])
        d2 = ((p[:, None, :] - C0[None]) ** 2).sum(-1)
        w = np.exp(-d2 / 0.45 ** 2)
        dmin = np.sqrt(d2.min(1))
        disp = (w[..., None] * (C1 - C0)[None]).sum(1) / (w.sum(1)[:, None] + 1e-9)
        disp *= np.exp(-(np.maximum(dmin - 0.3, 0) / 1.1) ** 2)[:, None]
        disp[:, 0] *= sgn
        Q[m] += disp
    return Q


def add_keys(ob, P, E0=None):
    """Shape keys (KEYS) on the bust, made from its rest points P (cm)."""
    E0 = dict(NEUTRAL, **(E0 or {}))
    face = (P[:, 1] < -1.0) & (P[:, 2] > -12.5) & (P[:, 2] < 8.0) & (np.abs(P[:, 0]) < 7.6)
    Pf = P[face]
    ob.shape_key_add(name="Basis", from_mix=False)
    W0 = to_world(P)
    ed = np.empty(len(ob.data.edges) * 2, np.int32)
    ob.data.edges.foreach_get("vertices", ed)
    ed = ed.reshape(-1, 2)
    at = np.full(len(P), -1)
    at[face] = np.arange(len(Pf))
    ed = at[ed[(at[ed] >= 0).all(1)]]
    cnt = np.maximum(np.bincount(ed.reshape(-1), minlength=len(Pf)), 1)[:, None]
    for name, over in KEYS.items():
        E1 = dict(E0, **over)
        Q = walk(lambda p: field(p, E1), warp(Pf, E0, E1), 0.4, 5)
        # a few points inside the lids find the wrong side of a closed eye and stand out of the skin as flakes:
        # whatever moves quite differently from its neighbours goes with them instead
        M = Q - Pf
        for _ in range(30):
            mean = np.stack([np.bincount(ed[:, 0], M[ed[:, 1], k], len(Pf)) + np.bincount(ed[:, 1], M[ed[:, 0], k], len(Pf))
                             for k in range(3)], 1) / cnt
            odd = np.linalg.norm(M - mean, axis=1) > 0.045
            if not odd.any():
                break
            M[odd] = mean[odd]
        Q = (Pf + M).astype(np.float32)
        W = W0.copy()
        W[face] = to_world(Q)
        kb = ob.shape_key_add(name=name, from_mix=False)
        kb.data.foreach_set("co", W.reshape(-1).astype(np.float32))
        kb.slider_min, kb.slider_max = 0.0, 1.0
        kb.value = 0.0              # new keys start switched on
        print("KEY", name, round(float(np.abs(Q - Pf).max()), 2), "cm", flush=True)


def set_face(ob, E):
    kb = ob.data.shape_keys.key_blocks
    for k, v in key_values(dict(NEUTRAL, **E)).items():
        if k in kb:                                     # (a laughing face has no smile to add)
            kb[k].value = float(np.clip(v, 0, 1))


def bust(E=None, h=0.14, lo=(-28, -14, -62), hi=(28, 15, 13), keys=True):
    """The bust in the neutral face, with the expression keys. E: settings baked into the paint (the tear)."""
    E = dict(NEUTRAL, **(E or {}))
    paint_E = E
    E = dict(NEUTRAL) if keys else E
    f = lambda p: field(p, E)
    P, F = nets(f, lo, hi, h)
    P = relax(f, P, F, h)
    ngons = []
    for k, (hw, z0, z1) in enumerate(((6.6, min(-9.0, MOUTH_FINE[1] - 0.6), 2.6), (5.6, MOUTH_FINE[1], 1.7))):  # the face, then eyes and mouth
        def where(c, hw=hw, z0=z0, z1=z1, k=k):
            m = (c[:, 1] < -5.0) & (np.abs(c[:, 0]) < hw) & (c[:, 2] > z0) & (c[:, 2] < z1)
            if k:
                eye = (np.abs(np.abs(c[:, 0]) - EX) < EW + 0.4) & (np.abs(c[:, 2]) < 1.65)
                m &= eye | ((np.abs(c[:, 0]) < MOUTH_FINE[0]) & (c[:, 2] < MOUTH[1] + 1.2))
            return m
        P, F, ng = refine(f, P, F, where, h / 2 ** k)
        ngons += ng
    ob = mesh(PRE + "bust", P, F, skin_material(), {"skin": paint(P, dict(E, tear=paint_E.get("tear", 1)))}, ngons)
    if keys:
        add_keys(ob, P, E)
    return ob
