"""Achilles' hut: the hall that an army built for its king, and nine years of use (what it looks like and why: iliad/ACHILLES_HUT.md).

    import hall
    H = hall.Hall(matrix)               # posts, clay walls, porch, gable, thatch
    hall.gate(p, q)                     # the gate of the yard, open, between two points on the ground, with its one bar of fir
    hall.black_ship(matrix)             # his ship, propped up on the sand

The hall's own axes: X inward along its length, 0 (the porch end) to LONG; Y across, 0 to WIDE; Z up. Homer says: lofty, of
timbers of fir, thatched, with a porch. The clay on woven branches between the posts, and the size, are our choice.
The tools (logs, reeds, wood, ground, stakes) are hut.py's.
"""
import bpy, math
import numpy as np
from mathutils import Matrix, Vector
import hut, shore
from hut import Heap, plain, slab, tube, wood
from shore import Sh, attr, fbm, mix, new_mat, noise, sstep, vec

LONG, WIDE, WALL, RIDGE, PORCH = 14.0, 7.0, 2.35, 6.3, 2.6
POSTS, DOOR, LINTEL = (2.25, 4.75), (2.95, 4.05), 2.0


PLANE = [0.0, 0.0, 0.0]                                               # the lie of the ground, z = ax + by + c (yard.py sets it): how high above it a thing is decides where the damp sits


def above(nt):
    x, y, z = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]).xyz()
    return z - x * PLANE[0] - y * PLANE[1] - PLANE[2]


def soot(nt):
    """0 to 1: where smoke has come out for nine years, in the hall's own axes: over the door, and at the top of the gable."""
    x, y, z = Sh(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"]).xyz()
    n = noise(nt, vec(nt, y * 1.6, z * 0.7, x), 1.0, 5.0) - 0.5
    side = (y - WIDE / 2).m("ABSOLUTE")
    door = (1.0 - (side - 0.30 - (z - LINTEL).clamp() * 0.35 + n * 0.9).clamp() * 1.9).clamp() * ((z - LINTEL + 0.12) * 5.0).clamp() * ((x - 1.6) * 3.0).clamp()
    gable = ((z - 4.55 - side * 0.55 + n * 1.5) * 1.1).clamp()
    lick = noise(nt, vec(nt, y * 5.5, z * 0.55, x * 2.0), 1.0, 4.0) - 0.5                # in tongues, upward, with an edge
    front = ((1.05 - side * 0.95 + (z - 2.6) * 0.25 + n * 1.0 + lick * 2.4) * 3.2).clamp() * ((z - 2.42 + lick * 0.5) * 6.0).clamp() * (1.0 - (x - 0.6) * 3.0).clamp()       # what comes out of the door rolls up under the porch roof and over its beam
    return (door * 0.95 + gable * 0.9 + front * 0.97).clamp()


def timber(name, light, dark, grey=0.6, smoked=False):
    """hut.wood seen from near: fir that has stood nine years in salt wind. Silver, split along the grain as it dried, with knots
    that the grain runs round, the marks of the adze, dark and damp at the foot, and rubbed smooth and warm where hands and
    shoulders have passed."""
    m, nt, out = new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    along, across, own, end = attr(nt, "g")
    h = above(nt)
    vo = nt.nodes.new("ShaderNodeTexVoronoi")
    vo.inputs["Scale"].default_value, vo.inputs["Randomness"].default_value = 1.0, 0.9
    nt.links.new(vec(nt, along * 1.7 + own * 57.0, across * 3.0, own * 31.0).s, vo.inputs["Vector"])
    far, on = Sh(nt, vo.outputs["Distance"]), ((Sh(nt, vo.outputs["Color"]).xyz()[0] - 0.66) * 30.0).clamp()
    halo, knot = (1.0 - far * 2.6).clamp() * on, ((0.105 - far) * 45.0).clamp() * on
    a2 = across + halo * halo * 0.055 + (noise(nt, vec(nt, along * 0.8 + own * 40.0, across * 1.5, own * 9.0), 1.0, 3.0) - 0.5) * 0.05       # the grain wanders
    fibre = noise(nt, vec(nt, along * 3.5 + own * 40.0, a2 * 240.0, own * 9.0), 1.0, 4.0)
    band = noise(nt, vec(nt, along * 0.5 + own * 23.0, a2 * 52.0, own * 5.0), 1.0, 3.0)
    blot = noise(nt, vec(nt, along * 1.3 + own * 57.0, across * 5.0, own * 31.0), 1.3, 5.0)
    s1 = noise(nt, vec(nt, along * 0.42 + own * 71.0, (across * 0.88 + (a2 - halo * halo * 0.055) * 0.12) * 9.0, own * 3.0), 1.0, 1.0)      # (a deep split runs nearly straight, past knots and wandering grain)
    s2 = noise(nt, vec(nt, along * 1.5 + own * 13.0, a2 * 34.0, own * 7.0), 1.0, 3.0)
    some = ((noise(nt, vec(nt, along * 0.8 + own * 19.0, across * 2.4, own * 2.0), 1.0, 2.0) - 0.43) * 7.0).clamp()
    split = ((0.0095 - (s1 - 0.5).m("ABSOLUTE")) * 190.0).clamp() * some                      # deep: the trunk opened to its heart
    check = ((0.018 - (s2 - 0.46).m("ABSOLUTE")) * 90.0).clamp() * (1.0 - some * 0.4)          # and fine ones everywhere
    c = mix(nt, (band * 1.9 - 0.45).clamp(), dark, light)
    c = mix(nt, (fibre * 2.0 - 0.6).clamp() * 0.45, c, tuple(v * 0.45 for v in light))
    c = mix(nt, (blot * 2.4 - 0.7).clamp() * grey, c, (0.205, 0.200, 0.190))
    pale = ((noise(nt, vec(nt, along * 2.2, across * 6.0, own * 77.0), 1.0, 6.0) - 0.64) * 11.0).clamp()
    c = mix(nt, pale * 0.35, c, (0.270, 0.275, 0.235))                                           # lichen
    rub = ((0.42 - (h - 1.02).m("ABSOLUTE") + (blot - 0.5) * 0.5) * 3.0).clamp() * (1.0 - end)
    c = mix(nt, rub * 0.42, c, mix(nt, band, (0.075, 0.052, 0.035), (0.185, 0.140, 0.098)))      # hands
    c = mix(nt, halo * 0.30, c, (0.085, 0.060, 0.042))
    c = mix(nt, knot * 0.85, c, mix(nt, ((far * 330.0).m("SINE") * 0.5 + 0.5), (0.032, 0.021, 0.014), (0.100, 0.066, 0.042)))
    foot = ((0.46 - h + (blot - 0.5) * 0.75 + (band - 0.5) * 0.25) * 2.6).clamp()
    c = mix(nt, foot * 0.78, c, (0.036, 0.030, 0.024))                                           # the damp climbs, higher in one trunk than in the next
    c = mix(nt, foot * ((blot - 0.50) * 7.0).clamp() * 0.45, c, (0.052, 0.062, 0.030))
    c = mix(nt, check * 0.55, c, (0.024, 0.019, 0.015))
    c = mix(nt, split * 0.94, c, (0.009, 0.007, 0.006))
    rings = ((along * 210.0 + noise(nt, vec(nt, along * 30.0, across * 30.0, own * 7.0), 1.0, 2.0) * 5.0).m("SINE") * 0.5 + 0.5)
    c = mix(nt, end, c, mix(nt, rings, (0.085, 0.068, 0.052), (0.150, 0.126, 0.100)))
    c = mix(nt, own * 0.35, c, (0.060, 0.050, 0.042))
    if smoked:
        c = mix(nt, soot(nt) * 0.85, c, (0.017, 0.014, 0.012))
    nt.links.new(c.s, b.inputs["Base Color"])
    nt.links.new((0.88 - rub * 0.26 - foot * 0.12).clamp(0.3, 1.0).s, b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.28
    ad = nt.nodes.new("ShaderNodeTexVoronoi")                                                       # the adze: shallow scoops, one beside the other
    ad.inputs["Scale"].default_value = 1.0
    nt.links.new(vec(nt, along * 8.5 + own * 9.0, across * 13.0, own * 3.0).s, ad.inputs["Vector"])
    scoop = Sh(nt, ad.outputs["Distance"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value, bp.inputs["Strength"].default_value = 0.010, 1.0
    nt.links.new((band * 0.42 * (1.0 - rub * 0.6) + fibre * 0.14 + scoop * scoop * 0.55 + knot * 0.35 - check * 0.45 - split * 2.4).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def old_thatch():
    """Reeds of three ages, in the hall's own axes: most of them old, dark and sunken, moss where the wet stays longest (low on
    the slope that looks to the sea), and a piece at the front corner mended last summer, still yellow."""
    m, nt, out = new_mat("old_thatch")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    along, across, own, tip = attr(nt, "g")
    P = Sh(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"])
    x, y, z = P.xyz()
    n, big = noise(nt, P, 1.1, 5.0) - 0.5, noise(nt, P, 0.45, 3.0) - 0.5
    c = mix(nt, own, (0.070, 0.058, 0.044), (0.215, 0.186, 0.145))
    c = mix(nt, ((n + 0.12) * 3.0).clamp() * 0.65, c, (0.125, 0.120, 0.108))
    c = mix(nt, ((big + 0.02) * 6.0).clamp() * 0.55, c, mix(nt, own, (0.045, 0.036, 0.028), (0.120, 0.098, 0.074)))         # the oldest courses
    new = ((1.0 - ((x - 0.9) * 0.42).m("ABSOLUTE") - ((y - 5.25) * 0.95).m("ABSOLUTE") + n * 0.5) * 7.0).clamp()        # (over the gate side of the porch: the first camera sees its edge)
    c = mix(nt, new, c, mix(nt, own, (0.300, 0.228, 0.128), (0.620, 0.500, 0.300)))
    low = ((3.4 - z) * 0.55).clamp()
    moss = ((n * 1.7 + big * 1.4 + low * 0.55 - 0.18) * 5.0).clamp() * (1.0 - new)
    c = mix(nt, moss * 0.80, c, mix(nt, own, (0.028, 0.036, 0.012), (0.105, 0.122, 0.040)))
    c = mix(nt, soot(nt) * 0.6, c, (0.020, 0.017, 0.014))
    c = mix(nt, tip * 0.45 * (1.0 - new * 0.9), c, (0.034, 0.028, 0.021))       # (fresh reeds are cut clean and pale; from the yard one sees mostly their ends)
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = 0.82, 0.2
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def daub():
    """Clay and chopped straw on woven branches, patched year after year: every patch another colour, cracked, washed thin
    at the foot by the rain, and gone in places, so that the branches show."""
    m, nt, out = new_mat("daub")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    u, w, own, bare = attr(nt, "g")
    P = vec(nt, u, w, own * 40.0)
    big = noise(nt, P, 0.9, 2.0)
    warp = vec(nt, u + (noise(nt, P, 2.5, 3.0) - 0.5) * 0.5, w + (noise(nt, vec(nt, w, u, 7.0), 2.5, 3.0) - 0.5) * 0.5, own * 40.0)
    vo = nt.nodes.new("ShaderNodeTexVoronoi")
    vo.inputs["Scale"].default_value = 0.95
    nt.links.new(warp.s, vo.inputs["Vector"])
    patch = Sh(nt, vo.outputs["Color"]).xyz()
    fine, straw = noise(nt, P, 26.0, 6.0), noise(nt, vec(nt, u * 60.0, w * 16.0, own), 1.0, 3.0)
    c = mix(nt, patch[0], (0.255, 0.205, 0.150), (0.170, 0.128, 0.090))
    c = mix(nt, ((patch[1] - 0.62) * 9.0).clamp() * 0.8, c, (0.335, 0.290, 0.225))            # last year's, still pale
    c = mix(nt, ((patch[2] - 0.75) * 9.0).clamp() * 0.7, c, (0.190, 0.105, 0.068))            # and some of redder clay
    c = mix(nt, (fine * 1.8 - 0.6).clamp() * 0.4, c, (0.110, 0.084, 0.062))
    c = mix(nt, ((straw - 0.66) * 10.0).clamp() * 0.35, c, (0.400, 0.340, 0.240))
    ck = nt.nodes.new("ShaderNodeTexVoronoi")
    ck.feature = "DISTANCE_TO_EDGE"
    ck.inputs["Scale"].default_value = 7.0
    nt.links.new(vec(nt, u + (fine - 0.5) * 0.10, w + (big - 0.5) * 0.2, own * 9.0).s, ck.inputs["Vector"])
    crack = ((0.016 - Sh(nt, ck.outputs["Distance"])) * 70.0).clamp() * ((noise(nt, P, 1.7, 2.0) - 0.53) * 6.0).clamp()
    c = mix(nt, crack * 0.65, c, (0.035, 0.026, 0.020))
    c = mix(nt, ((0.42 - w + (big - 0.5) * 0.7) * 3.0).clamp() * 0.75, c, (0.085, 0.066, 0.048))      # damp from the ground
    coat = (bare * 2.5).clamp()                                         # under the outer coat: rough brown clay full of straw
    c = mix(nt, coat * 0.85, c, mix(nt, (fine * 0.6 + straw * 0.7 - 0.2).clamp(), (0.070, 0.050, 0.034), (0.215, 0.165, 0.112)))
    c = mix(nt, ((bare - 0.45) * 2.2).clamp(), c, (0.030, 0.023, 0.017))
    c = mix(nt, soot(nt) * 0.80, c, (0.019, 0.016, 0.014))
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = 0.95, 0.2
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.012
    hands = noise(nt, vec(nt, u * 5.5, w * 7.5, own * 13.0), 1.0, 2.0)                       # smoothed with the flat of the hand; each patch laid over the last
    nt.links.new((fine * 0.6 + straw * (0.2 + coat * 0.7) - crack * 1.2 + patch[0] * 0.75 + hands * 0.9).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def panel(h, sticks, p, q, top, rng, bottom=-0.25, step=0.018, gone=0.35):
    """One field of wall from ground point p to q (x, y), up to top(u) metres: clay bulging between the posts. Where it has
    fallen off, the woven branches behind it are laid bare (they go into `sticks`)."""
    p, q = np.array(p, float), np.array(q, float)
    L = np.linalg.norm(q - p)
    d = (q - p) / L
    n = np.array((d[1], -d[0]))
    nu, hi = max(4, int(L / step)), max(top(np.linspace(0, L, 9)))
    nv = max(4, int((hi - bottom) / step))
    U, K = np.meshgrid(np.linspace(0, L, nu), np.linspace(0, 1, nv), indexing="ij")
    T = top(U)
    W = bottom + (np.maximum(T, bottom + 0.01) - bottom) * K
    me = rng.uniform(0, 80)
    a, b = U + me, W + me * 0.7
    out = 0.050 * (fbm(a * 0.9, b * 0.9, 3) - 0.5) + 0.022 * (fbm(a * 4, b * 4, 3) - 0.5) + 0.030 * np.sin(math.pi * U / L) ** 0.5
    hole = sstep(0.0, 0.05, fbm(a * 1.1 + 30, b * 1.4, 4) - (0.74 - 0.10 * gone) - 0.10 * sstep(0.2, 0.9, W)) if gone else 0 * U
    coat = sstep(0.0, 0.016, fbm(a * 0.8 + 11, b * 1.0 + 6, 5) - 0.565 - 0.05 * sstep(1.6, 0.1, W)) * (1 - hole)      # the outer coat has come off in plates, two fingers thick
    out = out - 0.055 * hole - 0.024 * coat + 0.006 * coat * (fbm(a * 9, b * 9, 3) - 0.5)
    V = np.stack([p[0] + d[0] * U + n[0] * out, p[1] + d[1] * U + n[1] * out, W], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing="ij")
    F = np.stack([i * nv + j, (i + 1) * nv + j, (i + 1) * nv + j + 1, i * nv + j + 1], -1).reshape(-1, 4)
    h.add(V, F, np.stack([U + me, W, 0 * U + me / 80, np.maximum(0.4 * coat, hole)], -1).reshape(-1, 4))
    if gone and hole.max() > 0.3:
        z = bottom + 0.05
        while z < hi:
            k = np.argmin(np.abs(np.linspace(bottom, hi, nv) - z))
            on = np.nonzero(hole[:, min(k, nv - 1)] > 0.25)[0]
            if len(on):
                u0, u1 = max(U[on[0], 0] - 0.08, 0), min(U[on[-1], 0] + 0.08, L)
                if z < float(top(np.array([u0]))[0]):
                    tube(sticks, (*(p + d * u0 + n * rng.uniform(-0.03, 0.0)), z), (*(p + d * u1 + n * rng.uniform(-0.03, 0.0)), z + rng.normal(0, 0.01)), 0.011, 0.009, rng, around=7, step=0.08, rough=0.006, bend=0.012)
            z += 0.034


class Hall:
    def __init__(self, M=Matrix(), seed=11, thick=1.0):
        rng = np.random.default_rng(seed)
        self.M = M
        beams, clay, sticks, dark = Heap(), Heap(), Heap(), Heap()
        flat = lambda z: (lambda u: np.full_like(np.asarray(u, float), z))
        post = lambda x, y, r=0.15, top=WALL + 0.05, sq=0.9: tube(beams, (x, y, -0.2), (x + rng.normal(0, 0.015), y + rng.normal(0, 0.015), top), r * 1.06, r * 0.95, rng, around=30, step=0.045, rough=0.016, bend=0.012, square=sq)
        # the two long walls: a post every two metres, clay between
        xs = [0.0, 1.35, PORCH] + list(np.arange(PORCH + 1.9, LONG + 0.1, 1.9))
        for y, s in ((0.0, 1), (WIDE, -1)):
            for a, b in zip(xs[:-1], xs[1:]):
                p, q = ((a + 0.12, y), (b - 0.12, y)) if s > 0 else ((b - 0.12, y), (a + 0.12, y))
                panel(clay, sticks, p, q, flat(WALL), rng)
                slab(dark, [(a, y + 0.07 * s, 0), (b, y + 0.07 * s, 0), (b, y + 0.07 * s, WALL), (a, y + 0.07 * s, WALL)])
            for x in xs:
                post(x, y)
            tube(beams, (-0.35, y, WALL + 0.14), (LONG + 0.35, y, WALL + 0.14), 0.15, 0.14, rng, around=26, step=0.07, rough=0.018, square=0.9)
        # the porch: two heavy posts, the beam over them, and the closed front of the roof above
        for y in POSTS:
            post(0.05, y, 0.21, WALL + 0.05, 0.35)
            tube(beams, (0.05, y - 0.42, WALL + 0.10), (0.05, y + 0.42, WALL + 0.10), 0.115, 0.115, rng, around=22, step=0.05, rough=0.012, square=1.0)
        tube(beams, (0.05, -0.45, WALL + 0.34), (0.05, WIDE + 0.45, WALL + 0.33), 0.165, 0.155, rng, around=28, step=0.05, rough=0.020, square=0.9)
        pitch = math.atan2(RIDGE - WALL, WIDE / 2)
        under = lambda y: WALL + 0.10 + np.minimum(y, WIDE - y) * math.tan(pitch)
        edges = [0.35, 1.45, 2.55, 3.10]                             # the smoke goes out in the middle, at the top
        for a, b in zip(edges[:-1], edges[1:]):
            panel(clay, sticks, (0.10, b), (0.10, a), lambda u, b=b: under(b - np.asarray(u)) - 0.05, rng, WALL + 0.46, gone=0.2)
            panel(clay, sticks, (0.10, WIDE - a), (0.10, WIDE - b), lambda u, a=a: under(a + np.asarray(u)) - 0.05, rng, WALL + 0.46, gone=0.2)
        panel(clay, sticks, (0.10, WIDE - 3.10), (0.10, 3.10), flat(RIDGE - 1.35), rng, WALL + 0.46, gone=0)
        for y in (1.45, 2.55, 3.10, 3.90, 4.45, 5.55):
            tube(beams, (0.06, y, WALL + 0.45), (0.06, y, float(under(y)) + 0.05), 0.085, 0.075, rng, around=20, step=0.06, rough=0.012, square=0.8)
        for s, y0 in ((1, -0.45), (-1, WIDE + 0.45)):                 # the outer pair of rafters, crossing over the ridge
            e = 0.35
            tube(beams, (-0.28, y0, WALL - 0.45 * math.tan(pitch) + 0.10), (-0.28, WIDE / 2 + s * e, RIDGE + e * math.tan(pitch) + 0.05), 0.095, 0.075, rng, around=20, step=0.07, rough=0.016, bend=0.02, square=0.7)
        slab(dark, [(0.2, 0, WALL), (0.2, WIDE, WALL), (0.2, WIDE / 2, RIDGE), (0.2, WIDE / 2, RIDGE)])
        # the back of the porch, and the door (and the long walls as they are seen from inside the porch)
        panel(clay, sticks, (PORCH, 0.10), (0.1, 0.10), flat(WALL), rng, gone=0)
        panel(clay, sticks, (0.1, WIDE - 0.10), (PORCH, WIDE - 0.10), flat(WALL), rng, gone=0)
        panel(clay, sticks, (PORCH, DOOR[0] - 0.12), (PORCH, 0.1), flat(3.6), rng, gone=0)
        panel(clay, sticks, (PORCH, WIDE - 0.1), (PORCH, DOOR[1] + 0.12), flat(3.6), rng, gone=0)
        panel(clay, sticks, (PORCH, DOOR[1] + 0.12), (PORCH, DOOR[0] - 0.12), flat(3.6), rng, LINTEL + 0.2, gone=0)
        for y in (DOOR[0] - 0.06, DOOR[1] + 0.06):
            tube(beams, (PORCH - 0.02, y, -0.1), (PORCH - 0.02, y, LINTEL + 0.02), 0.13, 0.12, rng, around=28, step=0.05, rough=0.012, square=1.0)
        tube(beams, (PORCH - 0.04, DOOR[0] - 0.42, LINTEL + 0.12), (PORCH - 0.04, DOOR[1] + 0.42, LINTEL + 0.13), 0.14, 0.135, rng, around=28, step=0.05, rough=0.014, square=1.0)
        tube(beams, (PORCH, DOOR[0] - 0.1, 0.03), (PORCH, DOOR[1] + 0.1, 0.03), 0.10, 0.10, rng, around=24, step=0.05, rough=0.014, square=0.8)
        # the inside: dark, with the last of a fire on the hearth
        slab(dark, [(PORCH + 0.1, 0.1, 0.02), (LONG, 0.1, 0.02), (LONG, WIDE - 0.1, 0.02), (PORCH + 0.1, WIDE - 0.1, 0.02)])
        slab(dark, [(LONG - 0.1, 0, 0), (LONG - 0.1, WIDE, 0), (LONG - 0.1, WIDE, RIDGE), (LONG - 0.1, 0, RIDGE)])
        for y in (-0.42, WIDE + 0.42):                                # under the thatch, out to its edges, so that no sky shows through
            z = WALL + 0.12 - 0.42 * math.tan(pitch)
            slab(dark, [(-0.46, y, z), (LONG + 0.4, y, z), (LONG + 0.4, WIDE / 2, RIDGE + 0.12), (-0.46, WIDE / 2, RIDGE + 0.12)])
        self.inside(rng, beams, clay)
        self.mend = self.mended(rng, pitch, M)
        silver = timber("old_fir", (0.235, 0.204, 0.168), (0.082, 0.066, 0.053), 0.62, True)     # (darker than the people: the posts must not draw the eye)
        keep = [beams.mesh("beams", silver, M), clay.mesh("clay", daub(), M), dark.mesh("inside", plain("inside", (0.030, 0.023, 0.018), 1.0), M, smooth=False)]
        if sticks.V:
            keep.append(sticks.mesh("sticks", wood("sticks", (0.215, 0.170, 0.120), (0.090, 0.068, 0.050), 0.4), M))
        was = hut.LONG, hut.DEEP, hut.WALL, hut.RIDGE
        hut.LONG, hut.DEEP, hut.WALL, hut.RIDGE = LONG, WIDE, WALL + 0.12, RIDGE + 0.12
        keep.append(hut.thatch(M, old_thatch(), rng, thick))
        hut.LONG, hut.DEEP, hut.WALL, hut.RIDGE = was
        self.objects = keep + self.fire(rng, M)

    def mended(self, rng, pitch, M):
        """Where a storm tore the front edge of the roof on the gate's side: new bundles laid over the old ones last summer, still
        yellow, held down with two rods. It stands a hand higher than the rest, so that it shows from the yard."""
        h, rods = Heap(), Heap()
        down, up, side = np.array((0, math.cos(pitch), -math.sin(pitch))), np.array((0, math.sin(pitch), math.cos(pitch))), np.array((1.0, 0, 0))
        top = np.array((0, WIDE / 2, RIDGE + 0.17))
        a, b = 1.15 / math.cos(pitch), 3.05 / math.cos(pitch)         # from the ridge, along the slope
        for tip in np.arange(b, a + 0.5, -0.16):
            n = 520
            x = rng.uniform(-0.66, 0.75, n)
            L = rng.normal(0.62, 0.05, n)
            root = top + down * (tip + rng.normal(0, 0.03, n) - L)[:, None] + side * x[:, None] + up * (0.10 + 0.11 * rng.random(n))[:, None]
            hut.reeds(h, root, down, side, up, L, rng.uniform(0.0028, 0.0048, n), rng, rng.normal(0.03, 0.02, n))
        for s in (a + 0.45, b - 0.45):
            p = top + down * s + up * 0.225
            tube(rods, p + side * -0.70, p + side * 0.80, 0.016, 0.013, rng, around=8, step=0.08, rough=0.01, bend=0.02)
        m, nt, out = new_mat("new_reed")
        q = nt.nodes.new("ShaderNodeBsdfPrincipled")
        nt.links.new(mix(nt, attr(nt, "g")[2], (0.250, 0.165, 0.070), (0.560, 0.410, 0.195)).s, q.inputs["Base Color"])
        q.inputs["Roughness"].default_value = 0.75
        nt.links.new(q.outputs[0], out.inputs[0])
        return [h.mesh("mended_thatch", m, M), rods.mesh("thatch_rods", plain("thatch_rod", (0.060, 0.048, 0.036), 0.9), M)]

    def inside(self, rng, beams, clay):
        """What the open door lets us guess: the posts that carry the roof, on both sides of the hearth, and the long wall behind."""
        for x in (4.6, 7.4, 10.2):
            for y in (2.15, WIDE - 2.15):
                tube(beams, (x, y, -0.1), (x, y, 3.9), 0.15, 0.14, rng, around=24, step=0.06, rough=0.014, square=0.6)
        for x in (4.6, 7.4):
            tube(beams, (x, 0.2, 2.75), (x, WIDE - 0.2, 2.75), 0.11, 0.10, rng, around=16, step=0.10, rough=0.014, square=0.7)
        panel(clay, Heap(), (LONG - 3, WIDE - 0.16), (PORCH + 0.2, WIDE - 0.16), lambda u: np.full_like(np.asarray(u, float), WALL), rng, step=0.07, gone=0)
        panel(clay, Heap(), (LONG - 0.5, 0.2), (LONG - 0.5, WIDE - 0.2), lambda u: np.full_like(np.asarray(u, float), 3.4), rng, step=0.07, gone=0)

    def fire(self, rng, M, watts=26.0):
        """The last of the night's fire on the hearth, in the middle of the floor: embers, and the light they give. (The door hides
        the hearth itself from the yard; only its light is seen, on a post and on the wall.)"""
        stones, coals = Heap(), Heap()
        cx, cy = 6.0, 3.0                                            # (out of the first camera's sight)
        for k in range(13):
            w = 2 * math.pi * k / 13
            V, F = hut.lathe([(0.0, -0.5), (0.8, -0.4), (1.0, 0.0), (0.8, 0.45), (0.0, 0.62)], 10)
            stones.add(V * 0.13 * rng.uniform(0.8, 1.25, 3) + (cx + 0.68 * math.cos(w), cy + 0.68 * math.sin(w), 0.08), F, np.tile((0, 0, rng.random(), 0), (len(V), 1)))
        for k in range(60):
            w, s = rng.uniform(0, 2 * math.pi), 0.42 * math.sqrt(rng.random())
            V, F = hut.lathe([(0.0, -0.5), (0.8, -0.3), (1.0, 0.0), (0.7, 0.4), (0.0, 0.5)], 7)
            coals.add(V * 0.035 * rng.uniform(0.6, 1.5, 3) + (cx + s * math.cos(w), cy + s * math.sin(w), 0.07), F, np.zeros((len(V), 4)))
        ember, nt, out = new_mat("ember")
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs[0].default_value, em.inputs[1].default_value = (1.0, 0.24, 0.05, 1), 1.2
        nt.links.new(em.outputs[0], out.inputs[0])
        ld = bpy.data.lights.new("hearth", "POINT")
        ld.energy, ld.color, ld.shadow_soft_size = watts, (1.0, 0.52, 0.25), 0.22
        lamp = bpy.data.objects.new("hearth", ld)
        bpy.context.scene.collection.objects.link(lamp)
        lamp.location = M @ Vector((cx, cy, 0.38))
        self.hearth = lamp
        return [stones.mesh("hearth_stones", plain("hearth_stone", (0.075, 0.066, 0.058), 0.95), M), coals.mesh("embers", ember, M), lamp]


def gate(p, q, ground, seed=3):
    """Two heavy posts at p and q; the leaf swung open outward; and the bar of fir that three men lift, drawn and leaning."""
    rng = np.random.default_rng(seed)
    p, q = Vector((*p, ground(*p))), Vector((*q, ground(*q)))
    h = Heap()
    for a in (p, q):
        tube(h, a - Vector((0, 0, 0.3)), a + Vector((rng.normal(0, 0.03), rng.normal(0, 0.03), 2.45)), 0.17, 0.15, rng, around=28, step=0.05, rough=0.020, bend=0.02, square=0.4)
    d = (q - p).normalized()
    foot, head = p + d * -0.55 + Vector((0, 0, 0.0)), p + d * -0.10 + Vector((0, 0, 2.55))
    side = Vector((d.y, -d.x, 0))
    tube(h, foot + side * 0.75, head + side * 0.22, 0.125, 0.105, rng, around=24, step=0.06, rough=0.014, square=0.8)
    return h.mesh("gate", timber("gate_fir", (0.235, 0.204, 0.168), (0.082, 0.066, 0.053), 0.62))


def sill(p, q, ground, seed=6):
    """The timber let into the sand between the gate's posts: nobody comes over it unasked. Nine years of feet have worn a
    hollow in the middle and rounded its edge; the sand has blown up against it."""
    rng = np.random.default_rng(seed)
    p, q = Vector((*p, 0)), Vector((*q, 0))
    n, around = 260, 40
    d = (q - p).normalized()
    side = Vector((-d.y, d.x, 0))
    u, a = np.linspace(0, 1, n), np.arange(around) / around * 2 * math.pi
    c, s = np.cos(a), np.sin(a)
    box = 1 / (np.abs(c) ** 5 + np.abs(s) ** 5) ** (1 / 5)               # squared with the axe, the edges long gone
    U, A = np.meshgrid(u, a, indexing="ij")
    L = (q - p).length
    worn = 0.034 * np.exp(-((U - 0.52) / 0.24) ** 2) + 0.012 * (fbm(U * 9, 0 * U + 2, 3) - 0.5)
    grain = 0.0045 * (fbm(U * 5, A * 5.5 + 3, 4) - 0.5) + 0.0035 * np.minimum(0, np.sin(A * 9 + 1.5 * fbm(U * 4, A, 2)) + 0.75)      # (the soft wood gone, the hard left; and cracks)
    w = 0.105 * box * c + grain * c
    z = 0.075 * box * s + grain * s - worn * sstep(0.2, 0.9, s)[None]
    line = np.array([ground(*(p + d * (L * k)).xy) for k in np.linspace(0, 1, 24)])
    base = np.interp(u, np.linspace(0, 1, 24), np.convolve(np.pad(line, 3, mode="edge"), np.ones(7) / 7, "valid"))
    V = np.stack([p.x + d.x * L * U + side.x * w, p.y + d.y * L * U + side.y * w, base[:, None] + 0.002 + z], -1)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(around), indexing="ij")
    k = (j + 1) % around
    F = np.stack([i * around + j, (i + 1) * around + j, (i + 1) * around + k, i * around + k], -1).reshape(-1, 4)
    h = Heap()
    h.add(V.reshape(-1, 3), F, np.stack([(U * L).ravel(), (A * 0.1).ravel(), np.full(U.size, 0.4), np.zeros(U.size)], 1))
    return h.mesh("sill", wood("trodden_fir", (0.255, 0.225, 0.190), (0.070, 0.056, 0.046), 0.55))


def sweep(h, line, radius, rng, around=14):
    """A curved timber along a line of points, as one piece."""
    C = np.array(line, float)
    r = np.broadcast_to(radius, len(C))
    T = np.gradient(C, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    side = np.cross(T, (0.05, 1.0, 0.0))
    side /= np.linalg.norm(side, axis=1)[:, None]
    up = np.cross(T, side)
    a = np.arange(around) / around * 2 * math.pi
    V = C[:, None] + (side[:, None] * np.cos(a)[None, :, None] + up[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))])
    i, j = np.meshgrid(np.arange(len(C) - 1), np.arange(around), indexing="ij")
    k = (j + 1) % around
    F = np.stack([i * around + j, i * around + k, (i + 1) * around + k, (i + 1) * around + j], -1).reshape(-1, 4)
    G = np.stack([np.repeat(s, around), np.tile(a * 0.1, len(C)), np.full(len(C) * around, rng.random()), np.zeros(len(C) * around)], 1)
    h.add(V.reshape(-1, 3), F, G)


def black_ship(x, y, z, turn, L=20.0, seed=8):
    """His ship, hauled up stern first and held upright by props (1.485-486): a long low hull, a stern post that curls up
    and over, an upright stem. Nine years dry: the planks have shrunk, and the seams between them stand open (2.135)."""
    rng = np.random.default_rng(seed)
    h, inside = Heap(), Heap()
    n, strakes, K = 90, 10, 4
    u = np.linspace(0, 1, n)                                          # from the stern to the bow
    half = 1.75 * np.clip(np.sin(math.pi * np.clip(u, 0, 1)), 0, 1) ** 0.55
    keel = 0.35 + 1.15 * np.clip((0.13 - u) / 0.13, 0, 1) ** 1.8 + 0.30 * np.clip((u - 0.94) / 0.06, 0, 1) ** 2
    rail = 1.75 + 0.95 * np.clip((0.35 - u) / 0.35, 0, 1) ** 1.7 + 0.55 * np.clip((u - 0.70) / 0.30, 0, 1) ** 1.6
    px = (u - 0.5) * L
    at = lambda v: (half * np.sin(v * math.pi / 2) ** 0.75, keel + (rail - keel) * (1 - np.cos(v * math.pi / 2)) ** 0.85)
    for sd in (-1, 1):
        for q in range(strakes):
            v0, v1 = (q + 0.02) / strakes, (q + 0.90 - 0.06 * rng.random()) / strakes
            rows = []
            for k in range(K):
                w, zz = at(np.full(n, v0 + (v1 - v0) * k / (K - 1)))
                sag = 0.012 * (fbm(u * 14 + 9 * q, 0 * u + sd * 3 + k * 0.2, 3) - 0.5)
                rows.append(np.stack([px, sd * (w + sag + 0.02), zz], 1))
            V = np.stack(rows, 1)
            i, j = np.meshgrid(np.arange(n - 1), np.arange(K - 1), indexing="ij")
            F = np.stack([i * K + j, (i + 1) * K + j, (i + 1) * K + j + 1, i * K + j + 1], -1).reshape(-1, 4)
            G = np.stack([np.repeat(u * L, K), np.tile(np.arange(K) * 0.07, n) + q, np.full(n * K, rng.random()), np.zeros(n * K)], 1)
            h.add(V.reshape(-1, 3), F if sd > 0 else F[:, ::-1], G)
        for v0, v1 in ((0.0, 0.5), (0.5, 0.97)):                       # behind the open seams it is dark
            (w0, z0), (w1, z1) = at(np.full(n, v0)), at(np.full(n, v1))
            V = np.stack([np.stack([px, sd * np.maximum(w0 - 0.05, 0), z0 + 0.03], 1), np.stack([px, sd * np.maximum(w1 - 0.05, 0), z1], 1)], 1).reshape(-1, 3)
            i = np.arange(n - 1) * 2
            inside.add(V, np.stack([i, i + 1, i + 3, i + 2], -1), np.zeros((2 * n, 4)))
        sweep(h, np.stack([px, sd * (half + 0.05), rail], 1), 0.065, rng)                          # the rail
        sweep(h, np.stack([px, sd * (at(np.full(n, 0.80))[0] + 0.05), at(np.full(n, 0.80))[1]], 1), 0.040, rng)
        for a in (0.24, 0.42, 0.60, 0.78):                             # the props
            k = int(a * n)
            tube(h, (px[k] + 0.2, sd * (half[k] + 1.25), -0.15), (px[k], sd * (half[k] + 0.02), rail[k] - 0.35), 0.075, 0.060, rng, around=12, step=0.15, rough=0.02, bend=0.03)
    # keel, stern post curling up and in over the deck, stem
    s = np.linspace(0, 1, 40)
    top = np.stack([px[0] - 0.55 * np.sin(s * 2.0) + 1.15 * s ** 2.4, 0 * s, keel[0] + 2.75 * np.sin(s * 1.75) / np.sin(1.75)], 1)
    sweep(h, np.concatenate([np.stack([px[::-1], 0 * px, keel[::-1]], 1)[:-1], top]), np.concatenate([np.full(n - 1, 0.13), np.interp(s, [0, 0.7, 1], [0.13, 0.10, 0.045])]), rng)
    sweep(h, np.stack([px[-1] + 0.10 * np.sin(s * 3), 0 * s, keel[-1] - 0.1 + (rail[-1] - keel[-1] + 0.75) * s], 1), 0.12, rng)
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, "Z")
    inside.mesh("hold", plain("hold", (0.010, 0.009, 0.008), 1.0), M)
    return h.mesh("black_ship", wood("pitched", (0.085, 0.074, 0.064), (0.022, 0.018, 0.016), 0.22), M)
