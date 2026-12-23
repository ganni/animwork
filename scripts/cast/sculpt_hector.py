"""Hector, sculpted with Andromache's kit (sculpt.py): head, neck and bare arms as one skin, a muscled bronze
cuirass, strand hair and beard. Centimetres from the point between his eyes, x to his left, y backward, z up, and
the whole sculpt is S.AT["hecx_"] times larger. The joints match the old hec_rig, so the animation still fits.
"""
import bpy, math
import numpy as np
import sculpt as S
import sculpt_dress as D
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

S.become("hecx_", lids=(0.82, 0.6), lips=0.85, iris=("#1c0e07", "#4a2c16", "#38200f", "#180c06"))
D.BROW.update(color=("#120b07", "#2c1c12"), z=(1.55, 2.0, 2.15, 1.3), count=620, wide=1.55, radius=0.00012)
D.LASH = 0.62
D.SK, D.SR = np.array((0, 0.9, 3.2)), np.array((7.3, 9.2, 8.1))       # his skull, as in head()

STACHE, SWEEP = 1.35, 1.0               # the length of the moustache, and how far it is brushed aside

# the rig's joints in sculpt units
SHO, ELB, WRI = (20.3, 2.6, -30.1), (25.9, 3.6, -54.9), (29.4, 1.7, -77.9)


def head(Q, E):
    d = ellipsoid(Q, (0, 0.9, 3.2), (7.3, 9.2, 8.1))
    d = smin(d, ellipsoid(Q, (0, -2.0, -2.4), (6.0, 6.3, 8.0)), 2.2)
    # a square jaw: wide at the angle below the ear, a broad chin
    d = smin(d, chain(Q, [(5.9, 1.2, -2.5), (5.3, 0.2, -7.0), (2.9, -5.0, -9.7), (0, -6.9, -10.2)],
                      [1.2, 1.35, 1.3, 1.35]), 1.9)
    d = smin(d, ball(Q, (0.6, -7.55, -9.9), 1.4), 1.2)
    d = smin(d, ellipsoid(Q, (4.2, -4.7, -2.1), (2.0, 2.3, 1.4), 0.5), 1.8)          # cheekbone
    d = smin(d, ellipsoid(Q, (2.8, -5.2, -5.0), (2.1, 2.0, 2.7)), 1.8)
    d = smin(d, ellipsoid(Q, (0, -6.9, -6.5), (2.6, 2.1, 2.6)), 1.4)
    # a heavy brow over deep eyes
    d = smin(d, chain(Q, [(0.5, -7.75, 1.8), (2.6, -7.55, 2.35), (5.0, -5.4, 1.8)], [0.8, 0.88, 0.75]), 1.5)
    d = cut(d, ellipsoid(Q, (3.3, -9.1, 0.25), (2.4, 1.65, 1.5)), 1.2)
    d = cut(d, ball(Q, (1.6, -8.9, 0.5), 0.6), 0.9)
    d = cut(d, ellipsoid(Q, (6.9, -3.2, 3.2), (0.9, 2.6, 2.6)), 1.5)                 # temple
    # nose: a strong straight bridge
    d = smin(d, chain(Q, [(0, -7.0, 0.8), (0, -7.6, -1.6), (0, -8.3, -3.5)], [1.0, 1.15, 1.2], 0.3), 0.9)      # its root
    d = smin(d, chain(Q, [(0, -7.8, 1.9), (0, -8.95, -1.2), (0, -9.95, -3.6)], [0.72, 0.66, 0.66], 0.3), 0.9)
    d = smin(d, ball(Q, (0, -10.2, -3.9), 0.75), 0.5)
    d = smin(d, ellipsoid(Q, (0.92, -8.95, -4.15), (0.5, 1.1, 0.5), 0.25), 1.1)
    d = smin(d, chain(Q, [(0, -9.9, -4.4), (0, -8.8, -4.9)], [0.3, 0.38]), 0.45)
    d = cut(d, ellipsoid(Q, (0.56, -9.15, -4.98), (0.24, 0.46, 0.2), 0.3), 0.14)
    d = cut(d, chain(Q, [(1.85, -8.25, -4.5), (2.75, -7.4, -6.4)], [0.02, 0.02]), 0.5)   # fold from nose to mouth
    # mouth
    u, l = S.lips(Q, E)
    d = smin(d, u, 0.3)
    d = smin(d, l, 0.32)
    d = cut(d, ellipsoid(Q, (0, -9.35, -8.5), (1.3, 0.75, 0.4)), 0.7)
    _, _, seam = S.lip_curves(E)
    o = E["part"]
    d = cut(d, chain(Q, seam, np.interp(np.linspace(0, 1, 9), [0, 0.3, 0.6, 1],
                                        [0.02, 0.05, 0.07 + 0.3 * o, 0.08 + 0.5 * o])), 0.14)
    if o > 0.05:
        d = cut(d, ellipsoid(Q, (0, -8.3, -7.1 - 0.5 * o), (1.1, 1.2, 0.05 + 0.6 * o)), 0.14)
    d = S.lids(d, Q, E)
    # a soldier's face: two lines across the forehead, crow's feet
    front = sstep(-3.0, -5.5, Q[:, 1])
    for z, a in ((4.5, 0.05), (5.7, 0.04)):
        d = d + a * front * np.exp(-((Q[:, 2] - z - 0.25 * np.cos(Q[:, 0] * 0.8)) / 0.13) ** 2) * sstep(4.6, 2.5, Q[:, 0])
    for s in (-0.45, 0.0, 0.4):
        t = Q[:, 0] - 5.25
        d = d + 0.045 * np.exp(-((Q[:, 2] - 0.1 - s - s * t) / 0.09) ** 2) * sstep(0.0, 0.3, t) * sstep(1.5, 0.7, t) * front
    ear = ellipsoid(Q, (7.3, 1.2, -1.2), (0.6, 1.8, 3.1), -0.35)
    ear = cut(ear, ellipsoid(Q, (7.95, 0.9, -0.8), (0.55, 1.1, 1.95), -0.35), 0.3)
    ear = cut(ear, ball(Q, (7.6, 0.5, -1.3), 0.6), 0.3)
    return smin(d, ear, 0.35)


def body(Q, arms=True):
    d = cone(Q, (0, 2.0, -4.0), (0, 3.2, -20.0), 5.5, 6.2)
    d = smin(d, cone(Q, (5.6, 2.2, -5.0), (1.5, -2.2, -22.0), 0.95, 0.75), 1.6)      # the long neck muscle
    d = smin(d, ball(Q, (0, -3.0, -13.2), 0.9), 1.5)                                 # Adam's apple
    d = smin(d, cone(Q, (2.0, 5.2, -13.0), (15.5, 4.4, -26.0), 2.4, 3.2), 3.0)       # trapezius
    d = smin(d, cone(Q, (0, 3.6, -30.0), (14.5, 3.0, -29.5), 6.5, 5.0), 2.5)
    d = smin(d, ellipsoid(Q, (0, 3.4, -42.0), (13.5, 7.8, 15.0)), 3.0)               # (inside the cuirass)
    d = smin(d, chain(Q, curve([(1.9, -2.0, -22.4), (5.5, -1.6, -22.4), (9.0, 0.2, -22.4), (12.5, 2.0, -24.0)], 9),
                      [0.75] * 9), 1.5)
    d = cut(d, ball(Q, (0, -4.0, -21.8), 0.9), 1.4)
    if arms:
        d = smin(d, ellipsoid(Q, (20.4, 2.6, -31.0), (5.4, 5.8, 7.2), -0.1), 2.4)    # deltoid
        d = smin(d, chain(Q, [SHO, (23.2, 3.0, -43.0), ELB, (27.0, 2.7, -62.5), (28.5, 2.1, -71.0), WRI],
                          [4.4, 4.0, 3.5, 3.6, 2.7, 2.5], 1.2), 1.6)
        d = smin(d, ellipsoid(Q, (22.6, 0.4, -43.5), (3.1, 3.0, 6.4), 0.1), 1.3)     # biceps
        d = smin(d, ellipsoid(Q, (23.4, 5.4, -41.5), (3.2, 2.6, 7.4)), 1.3)          # triceps
        d = smin(d, ellipsoid(Q, (28.2, 1.4, -60.5), (2.7, 3.0, 6.6)), 1.4)          # forearm
        d = smin(d, ellipsoid(Q, (25.6, 3.4, -61.5), (2.3, 2.7, 6.0)), 1.3)
        d = smin(d, ball(Q, (25.9, 6.6, -55.2), 1.2), 1.2)                           # point of the elbow
    return smin(d, ellipsoid(Q, (0, 3.0, -57.0), (11.0, 7.0, 10.0)), 3.5)


def armhole(Q):
    return ellipsoid(Q, (22.6, 2.8, -33.5), (7.4, 11.0, 12.0))


def neckhole(Q):
    return ellipsoid(Q, (0, -0.3, -15.6), (8.3, 9.0, 7.9))


def cuirass(Q):
    """The bronze: a chest modelled over the real one, with rolled edges at the neck, the arms and the waist."""
    d = ellipsoid(Q, (0, 3.2, -40.0), (16.6, 11.0, 19.0))
    d = smin(d, cone(Q, (5.0, 3.4, -27.0), (13.5, 3.2, -28.0), 7.4, 5.6), 3.0)
    d = smin(d, ellipsoid(Q, (0, 2.6, -60.0), (13.4, 9.9, 13.0)), 4.0)
    d = smin(d, ellipsoid(Q, (0, 2.6, -70.5), (15.6, 12.2, 4.5)), 3.0)                # flares over the hips
    d = smin(d, chain(Q, [(7.0, 4.6, -21.0), (12.0, 4.0, -23.2), (16.0, 3.2, -25.6)], [5.3, 5.1, 4.9]), 2.0)     # shoulders
    # the muscles are low relief worked into the plate, not lumps on it: height as a drawing in x and z
    x, z = Q[:, 0], Q[:, 2]
    low = np.interp(x, [0, 2, 5, 8, 11, 13.5], [-39.0, -41.0, -42.0, -41.4, -39.2, -35.5])
    rel = 1.25 * sstep(low - 0.2, low + 2.4, z) * sstep(-24.0, -33.0, z) * sstep(0.1, 2.2, x) * sstep(15.5, 11.0, x)
    arch = -46.0 - 0.085 * x ** 2
    rel += 0.5 * sstep(arch - 0.4, arch + 1.0, z) * sstep(low + 0.6, low - 1.0, z) * sstep(0.1, 1.2, x) * sstep(14.0, 11.0, x)
    for a, b, h in ((-53.0, -47.6, 0.5), (-58.4, -52.6, 0.55), (-66.4, -58.0, 0.5)):        # the belly, in pairs
        r = np.sqrt((np.clip(x - 3.3, -9, 9) / 3.1) ** 2 + ((z - (a + b) / 2) / ((b - a) / 2)) ** 2 + 1e-9)
        rel += h * sstep(1.12, 0.35, r)
    hip = -66.5 + 0.55 * np.clip(x - 3.0, 0, 20)
    rel += 0.45 * sstep(hip - 0.4, hip + 1.2, z) * sstep(-54.0, -58.0, z) * sstep(6.6, 8.2, x)
    d = d - rel * sstep(1.0, -3.5, Q[:, 1])
    d = smin(d, ellipsoid(Q, (7.4, 11.0, -36.5), (5.8, 3.0, 7.5)), 2.2)               # shoulder blades
    d = cut(d, chain(Q, [(0, 14.6, -28.0), (0, 13.6, -66.0)], [0.6, 0.5]), 1.6)
    a, n = armhole(Q), neckhole(Q)
    rim = np.minimum(np.minimum(np.abs(a - 0.55), np.abs(n - 0.55)), np.abs(Q[:, 2] + 70.4))
    d = d - 0.55 * np.exp(-(rim / 0.42) ** 2)                                         # rolled edges
    d = cut(d, a, 0.25)
    d = cut(d, n, 0.25)
    return np.maximum(d, -(Q[:, 2] + 71.2))


S.head, S.body = head, body
_hz = np.convolve(np.pad(np.interp(np.linspace(0, math.pi, 80), [0, 0.45, 0.8, 1.05, 1.25, 1.5, 1.8, 2.4, 3.15],
                                   [7.4, 7.7, 6.4, 4.0, 1.8, -1.0, -2.6, -7.0, -8.6]), 6, mode="edge"),
                  np.hanning(15)[1:-1] / np.hanning(15).sum(), "valid")
S.HAIR_Z = lambda a: np.interp(a, np.linspace(0, math.pi, 80), _hz)


def beard_mask(P):
    """0..1 over the skin where the beard grows: jaw, chin, upper throat, moustache; the cheeks stay clear."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    a = np.arctan2(x, np.maximum(0.4 - y, 0.01))             # round the face from the front
    line = np.interp(a, [0, 0.2, 0.33, 0.55, 0.8, 1.0, 1.2, 1.35, 1.5], [-5.2, -5.4, -6.5, -6.4, -5.5, -4.2, -2.2, 0, 1.6])
    line = line + 0.22 * np.sin(x * 7.0 + z * 3.0) + 0.15 * np.sin(y * 9.0 - z * 4.0)
    under = np.interp(y, [-8, -5, -1.5, 0.5], [-12.0, -11.4, -9.6, -7.4])             # it ends just under the jaw
    k = sstep(0.5, -0.7, z - line) * sstep(1.4, 0.0, y) * sstep(under - 0.5, under + 0.5, z)
    u, l = S.lips(np.stack([x, y, z], 1).astype(np.float32), dict(S.NEUTRAL))
    k *= sstep(0.06, 0.3, np.minimum(u, l))
    k *= 1 - np.exp(-(x / 0.9) ** 2 - ((z + 8.45) / 0.35) ** 2)                       # bare just under the lip
    return k * (y < 1.4)


def paint(P, E):
    Q = P.copy()
    Q[:, 0] = np.abs(Q[:, 0])

    def g(c, r):
        return np.exp(-(((Q - np.array(c)) / np.array(r)) ** 2).sum(1))
    col = np.tile(S.srgb("#bd835d"), (len(P), 1))

    def mix(c, k):
        nonlocal col
        k = np.clip(np.asarray(k), 0, 1)[:, None]
        col = col * (1 - k) + S.srgb(c) * k
    mix("#a4583f", 0.55 * g((4.2, -6.2, -2.6), (2.3, 3, 1.8)))
    mix("#a65a45", 0.55 * g((0, -10.2, -3.9), (1.4, 1.5, 1.2)))
    mix("#a8654a", 0.35 * g((0, -8, 4.5), (4.5, 4, 2.0)))                             # sunburnt forehead
    mix("#a3543f", 0.6 * g((7.7, 1.2, -1.2), (0.9, 2.2, 3.2)))
    mix("#7d4837", 0.45 * g((S.EX, -7.6, 0.9), (2.0, 1.6, 0.8)))
    mix("#7a4a3e", 0.45 * g((S.EX - 0.2, -7.6, -1.1), (1.7, 1.6, 0.6)))               # tired eyes
    mix("#a5694a", 0.4 * sstep(-34, -46, Q[:, 2]) * (Q[:, 0] > 17))                   # forearms browner than shoulders
    mix("#a3604a", 0.4 * g((25.9, 7.0, -55.0), (3, 2.5, 3)))
    r = np.sqrt(((Q - np.array((S.EX, S.EY, S.EZ))) ** 2).sum(1))
    up, lo = S.lid_lines(Q[:, 0] - S.EX, E)
    rim = np.exp(-(np.minimum(np.abs(Q[:, 2] - up), np.abs(Q[:, 2] - lo)) / 0.1) ** 2) * (r < S.ER + S.LID + 0.12) \
        * (np.abs(Q[:, 0] - S.EX) < 1.75) * (Q[:, 1] < S.EY - 0.3)
    mix("#8f4238", 0.6 * rim)
    u, l = S.lips(Q.astype(np.float32), E)
    lm = sstep(0.16, 0.02, np.minimum(u, l)) * (Q[:, 1] < -7.4) * sstep(2.15, 1.7, Q[:, 0])
    mix("#96513f", 0.6 * lm)
    sd = chain(Q.astype(np.float32), S.lip_curves(E)[2], [0.1] * 9)
    mix("#250b0b", 0.85 * sstep(0.17, 0.02, sd) * (Q[:, 1] < -7.0) * sstep(2.2, 1.6, Q[:, 0]))
    # an old cut across his right cheekbone
    p, q, v = np.array((-5.5, -1.2)), np.array((-3.6, -3.5)), P[:, [0, 2]]
    t = np.clip(((v - p) @ (q - p)) / ((q - p) @ (q - p)), 0, 1)
    scar = np.exp(-(np.linalg.norm(v - p - t[:, None] * (q - p), axis=1) / 0.12) ** 2) * (P[:, 1] < -3)
    mix("#d8a287", 0.6 * scar)
    col = col * np.array((0.80, 0.76, 0.73))
    mix("#1d120c", 0.72 * beard_mask(P))                                               # roots under the beard
    rag = 0.25 * np.sin(P[:, 0] * 5.1) * np.sin(P[:, 0] * 2.3 + P[:, 1] * 3.7)
    ear = np.clip(1.6 * g((7.7, 1.2, -1.2), (1.3, 2.4, 3.6)), 0, 1)
    mix("#1a100b", sstep(-0.3, 1.1, S.hairline(P) + rag) * (P[:, 2] > -9) * (1 - ear) * 0.97)
    return np.concatenate([col, np.maximum(lm * 0.12, rim * 0.8)[:, None]], 1)


S.paint = paint


# ---------------------------------------------------------------- hair and beard

def scalp_hair(seed=4):
    """Short thick curls, combed back off the brow; each lock winds as one, its strands gathering toward the tip."""
    rng = np.random.default_rng(seed)
    K, locks, count = 12, 620, 21000
    u = np.linspace(0, 1, K)

    def dirs(n):
        out = np.zeros((0, 3))
        while len(out) < n:
            v = rng.normal(size=(n * 2, 3))
            v /= np.linalg.norm(v, axis=1, keepdims=True)
            a = np.arctan2(np.abs(v[:, 0]), -v[:, 1])
            z = D.SK[2] + v[:, 2] * D.SR[2]
            out = np.concatenate([out, v[z > S.HAIR_Z(a) + 0.1 - 0.35 * rng.random(len(v)) ** 3]])
        return out[:n]
    C, R0 = dirs(locks), dirs(count)
    own = np.concatenate([(R0[i:i + 2000] @ C.T).argmax(1) for i in range(0, count, 2000)])
    lens, turn = 3.4 * (0.75 + 0.5 * rng.random(locks)), rng.choice((-1, 1), locks)
    ph, amp, rise = 2 * math.pi * rng.random(locks), 0.42 + 0.3 * rng.random(locks), 0.75 + 0.55 * rng.random(locks)
    comb = np.stack([0.35 * C[:, 0] + 0 * C[:, 0], 0.9 + 0 * C[:, 0], -0.25 - 0.35 * np.abs(C[:, 0])], 1) \
        + rng.normal(0, 0.28, (locks, 3))
    P = np.zeros((count, K, 3))
    c0, n0 = D.scalp(C, np.zeros(locks))
    r0, nr = D.scalp(R0, np.full(count, 0.02))
    t0 = comb - n0 * (comb * n0).sum(1)[:, None]
    t0 /= np.linalg.norm(t0, axis=1)[:, None]
    s0 = np.cross(n0, t0)
    off = r0 - c0[own]
    L = lens[own] * (0.8 + 0.35 * rng.random(count))
    fly = (rng.random(count) < 0.06) * rng.random(count) * 0.5
    for j, v in enumerate(u):
        n, t, s = n0[own], t0[own], s0[own]
        along = L * v
        ang = ph[own] + turn[own] * 2 * math.pi * 1.35 * v
        a = amp[own] * sstep(0.05, 0.45, v)
        spine = c0[own] + t * along[:, None]
        # keep to the skull: drop the straight line back onto it, then lift the lock
        q = (spine + off * (1 - 0.72 * v) - D.SK) / D.SR
        q = q / np.linalg.norm(q, axis=1)[:, None]
        nn = q / D.SR
        nn = nn / np.linalg.norm(nn, axis=1)[:, None]
        h = 0.02 + rise[own] * sstep(0, 0.35, v) * (0.75 + 0.5 * np.sin(math.pi * min(v, 0.9))) + fly * v * 2
        P[:, j] = D.SK + q * D.SR + nn * (h + a * 0.55 * (1 + np.sin(ang)))[:, None] + s * (a * np.cos(ang))[:, None]
    # hair does not grow through the ears
    ear = (np.abs(P[..., 0]) > 6.4) & (np.abs(P[..., 1] - 1.0) < 2.4) & (P[..., 2] < 1.6)
    P = P[ear.mean(1) < 0.25]
    m = D.hair_material("hecx_hair", "#0b0604", "#38231a", 0.6, 0.05)      # (any shinier, and the low sun behind him turns the curls to white specks)
    return D.curves("hecx_hair", P, 0.00026, m, taper=0.35)


def beard(skin, seed=6):
    rng = np.random.default_rng(seed)
    me = skin.data
    co = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    P = S.from_world(co.reshape(-1, 3))
    nr = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("normal", nr)
    nr = nr.reshape(-1, 3)
    near = np.nonzero((P[:, 1] < 1.5) & (P[:, 2] < 1.5) & (P[:, 2] > -14) & (np.abs(P[:, 0]) < 8.2))[0]
    C = S.CALM(P[near]) if S.CALM else P[near]                 # where it grows is a matter of the calm face
    k = beard_mask(C)
    # even cover: weight by the skin area each vertex stands for (the face mesh is finer round the mouth)
    ar = np.zeros(len(P))
    for p in me.polygons:
        for v in p.vertices:
            ar[v] += p.area / len(p.vertices)
    w = k * ar[near]
    stache = (C[:, 2] > -6.7) & (np.abs(C[:, 0]) < 2.7) & (C[:, 1] < -7.0)
    m = D.hair_material("hecx_beard", "#0d0704", "#3a2418", 0.6, 0.05)
    out = []
    for name, sel, count, locks, ln in (("beard", ~stache, 15000, 300, 1.75), ("stache", stache, 3200, 40, STACHE)):
        ids, ww = near[sel], w[sel]
        pick = rng.choice(ids, count, p=ww / ww.sum())
        cid = rng.choice(ids, locks, p=ww / ww.sum())
        r0, n0 = P[pick] + rng.normal(0, 0.05, (count, 3)), nr[pick]
        own = np.concatenate([((r0[i:i + 2000, None] - P[cid][None]) ** 2).sum(-1).argmin(1)
                              for i in range(0, count, 2000)])
        x = r0[:, 0]
        if name == "beard":
            flow = np.stack([-0.12 * x / 6, -0.35 + 0 * x, -1 + 0 * x], 1)
        else:
            flow = np.stack([np.sign(x) * (0.55 + 0.25 * np.abs(x)) * SWEEP, -0.15 + 0 * x, -0.8 + 0 * x], 1)
        flow = flow + rng.normal(0, 0.2, (locks, 3))[own]
        t = flow - n0 * (flow * n0).sum(1)[:, None]
        t /= np.maximum(np.linalg.norm(t, axis=1), 1e-6)[:, None]
        s = np.cross(n0, t)
        K = 9
        ph, turn = 2 * math.pi * rng.random(locks), rng.choice((-1, 1), locks)
        # longest at the chin, close-cropped where it climbs the cheek
        full = np.interp(r0[:, 2], [-10, -7, -3, 0], [1.25, 1.0, 0.55, 0.4]) if name == "beard" else 1.0
        L = ln * full * (0.75 + 0.5 * rng.random(count))
        Q = np.zeros((count, K, 3))
        tgt = P[cid][own]
        for j, v in enumerate(np.linspace(0, 1, K)):
            a = (0.24 if name == "beard" else 0.08) * sstep(0.1, 0.6, v)
            ang = ph[own] + turn[own] * 2 * math.pi * 1.2 * v
            lift = (0.42 if name == "beard" else 0.25) * math.sin(math.pi * 0.5 * min(1, v * 1.5))
            Q[:, j] = r0 + (tgt - r0) * 0.5 * v ** 1.5 + t * (L * v)[:, None] \
                + n0 * (lift + a * (1 + np.sin(ang)))[:, None] + s * (a * np.cos(ang))[:, None]
        if S.CLEAR:                                            # none hangs across an open mouth
            Q = Q[~S.CLEAR(Q.reshape(-1, 3)).reshape(count, K).any(1)]
        out.append(D.curves("hecx_" + name, Q, 0.0002, m, taper=0.3))
    return out


# ---------------------------------------------------------------- bronze and leather

def bronze_material():
    """Worked bronze: warm metal, browner in the hollows (painted per vertex), fine hammer marks, a satin wear."""
    m = bpy.data.materials.new("hecx_bronze")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    b.inputs["Metallic"].default_value = 1.0
    at = N.new("ShaderNodeVertexColor")
    at.layer_name = "skin"
    L.new(at.outputs["Color"], b.inputs["Base Color"])
    rest = N.new("ShaderNodeAttribute")
    rest.attribute_name = "rest"

    def noise(scale, detail):
        n = N.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, detail
        L.new(rest.outputs["Vector"], n.inputs["Vector"])
        return n.outputs[0]
    rr = N.new("ShaderNodeMapRange")
    rr.inputs["From Min"].default_value, rr.inputs["From Max"].default_value = 0.3, 0.7
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = 0.24, 0.42
    L.new(noise(0.45, 6), rr.inputs["Value"])
    ad = N.new("ShaderNodeMath")
    ad.operation = "ADD"
    L.new(rr.outputs[0], ad.inputs[0])
    L.new(at.outputs["Alpha"], ad.inputs[1])
    L.new(ad.outputs[0], b.inputs["Roughness"])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.16, 0.0008
    L.new(noise(1.1, 3), bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    return m


def armour(h=0.24):
    def f(P):
        Q = P.astype(np.float32).copy()
        Q[:, 0] = np.abs(Q[:, 0])
        return cuirass(Q)
    P, F = S.nets(f, (-20, -14, -74), (20, 18, -18), h)
    P = S.relax(f, P, F, h)
    # hollows: where the surface lies below its own neighbourhood
    g = S.grad(f, P)
    n = g / np.maximum(np.linalg.norm(g, axis=1), 1e-6)[:, None]
    hollow = np.clip((0.9 - f(P + n.astype(np.float32) * 0.9)) / 0.35, 0, 1)
    col = S.srgb("#b98848") * (1 - hollow[:, None]) + S.srgb("#4a2f17") * hollow[:, None]
    return S.mesh("hecx_cuirass", P, F, bronze_material(), {"skin": np.concatenate([col, 0.2 * hollow[:, None]], 1)})


def straps():
    """Two rows of leather strips hanging from each armhole over the shoulder."""
    m, _ = D.mat("hecx_leather", "#4a2817", 0.55)
    V, F = [], []
    for sx in (1, -1):
        for row, (r, ln) in enumerate(((0.0, 7.6), (0.5, 11.0))):
            for i in range(9):
                a = math.radians(-78 + (i + r) * 156 / 8.5)
                # around the shoulder: a from the front, over the top of the arm, to the back
                n = np.array((math.cos(a) * 0.86, math.sin(a), 0.0))
                top = np.array((15.6 + 2.9 * math.cos(a), 2.7 + 6.9 * math.sin(a), -24.4 - 2.6 * abs(math.sin(a)) ** 2))
                side = np.array((-math.sin(a) * 0.86, math.cos(a), 0.0))
                base = len(V)
                for j in range(6):
                    v = j / 5
                    c = top + n * (0.3 + 3.6 * math.sin(v * 1.35) + 0.25 * (1 - row)) + np.array((0, 0, -ln * v ** 1.25))
                    w = 1.08 * (1 if j < 5 else 0.72)
                    for q in (-w, 0, w):
                        p = c + side * q + n * (0.14 if q == 0 else 0)
                        V.append((p[0] * sx, p[1], p[2]))
                for j in range(5):
                    for k in range(2):
                        q = [base + j * 3 + k, base + j * 3 + k + 1, base + j * 3 + k + 4, base + j * 3 + k + 3]
                        F.append(q if sx > 0 else q[::-1])
    # laid on the arm: every point pushed out to just clear of the skin
    V = np.array(V, np.float32)
    skin = lambda p: S.field(p, dict(S.NEUTRAL))
    for _ in range(6):
        g = S.grad(skin, V)
        V = V + g * (np.clip(0.55 - skin(V), 0, 1.5) / np.maximum(np.linalg.norm(g, axis=1), 0.3))[:, None]
    ob = S.mesh("hecx_straps", V.astype(np.float32), np.array(F), m)
    so = ob.modifiers.new("solidify", "SOLIDIFY")
    so.thickness = 0.0035
    ss = ob.modifiers.new("subsurf", "SUBSURF")
    ss.levels = ss.render_levels = 2
    return ob


def bracers():
    """Leather bracers moulded to his forearms: a shell over the arm's own shape, with raised bands and a laced slit."""
    m, b = D.mat("hecx_bracer", "#4a2817", 0.5)
    a, w = np.array(ELB, np.float32), np.array(WRI, np.float32)
    ln = float(np.linalg.norm(w - a))
    dr = (w - a) / ln
    skin = lambda p: S.field(p, dict(S.NEUTRAL))

    def f(P):
        t, s = (P - a) @ dr, skin(P)
        th = 0.42 + 0.0 * t
        for z in (0.41, 0.985):                               # rolled ends
            th = th + 0.32 * np.exp(-((t - z * ln) / 0.42) ** 2)
        for z in (0.5, 0.9):                                  # two stitched bands
            th = th + 0.13 * sstep(0.75, 0.6, np.abs(t - z * ln))
        # the slit on the inner side, and the lace across it
        q = P - a - t[:, None] * dr
        side = q[:, 0] + 0.5 * q[:, 1]
        inner = q[:, 0] < 0
        slit = np.exp(-(q[:, 1] / 0.16) ** 2) * inner
        zig = np.abs(((t / 2.4) % 1.0) - 0.5) * 4 - 1
        lace = np.exp(-((q[:, 1] - 0.9 * zig) / 0.16) ** 2) * inner * (np.abs(t - 0.7 * ln) < 0.17 * ln)
        th = th - 0.34 * slit + 0.2 * lace + 0 * side
        d = np.maximum(s - th, -(s + 0.25))
        return np.maximum(d, np.maximum(0.4 * ln - t, t - 1.0 * ln)).astype(np.float32)
    lo, hi = np.minimum(a, w) - 6, np.maximum(a, w) + 6
    P, F = S.nets(f, tuple(lo), tuple(hi), 0.16)
    t = (P - a) @ dr / ln
    wear = np.clip(np.exp(-((t - 0.41) / 0.012) ** 2) + np.exp(-((t - 0.985) / 0.012) ** 2), 0, 1)
    col = S.srgb("#54301c") * (1 - 0.5 * wear[:, None]) + S.srgb("#8a5a36") * 0.5 * wear[:, None]
    N, L = m.node_tree.nodes, m.node_tree.links
    at = N.new("ShaderNodeVertexColor")
    at.layer_name = "skin"
    L.new(at.outputs[0], b.inputs["Base Color"])
    ns = N.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 220.0, 4.0
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.3, 0.0008
    L.new(ns.outputs[0], bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    A = np.concatenate([col, np.zeros((len(P), 1))], 1)
    S.mesh("hecx_bracerL", P, F, m, {"skin": A})
    S.mesh("hecx_bracerR", P * np.array((-1, 1, 1), np.float32), F[:, ::-1], m, {"skin": A})


BOX = ((-34, -14, -80), (34, 17, 14))


def build(parts=("skin", "hair", "armour"), draft=False):
    """draft: a coarser skin without expression keys, for quick looks."""
    # eyes the size of real ones (set here, not at the top: chryses_real.py borrows this head and keeps its own)
    (S.EX, S.EY, S.EZ), S.ER, S.EW, S.LID = S.SOCKET["hecx_"], 1.6, 1.52, 0.19
    S.LIDS, S.lids = (0.62, 0.42), S.real_lids
    skin = S.bust(h=0.34 if draft else 0.17, lo=BOX[0], hi=BOX[1], keys=not draft)
    S.fine_skin(skin.data.materials[0], pores=0.34, rough=0.55, spec=0.32)
    S.eyes()
    if "hair" in parts:
        scalp_hair()
        beard(skin)
        D.brows_lashes(skin, S.NEUTRAL)
        D.soft_brows(skin, S.NEUTRAL, 520, ("#150d08", "#33221a"), wide=1.5, radius=0.00006, long=1.15)
        if not draft:
            D.ride(skin, list(bpy.data.objects))
    if "armour" in parts:
        armour(0.45 if draft else 0.24)
        straps()
        bracers()
    return skin
