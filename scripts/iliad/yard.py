"""The yard before Achilles' hall after nine years: earth and sand trodden as hard as a floor (iliad/ACHILLES_HUT.md).

    import yard
    G = yard.Ground(cam, M, cols, rows)     # M: the hall's matrix. Inside the fence hard ground, outside it the soft beach
    G.at(x, y)                              # its height (also where this camera doesn't see it)

Everything is given in metres ahead (f) and to the right (r) of the scene's first camera, as in briseis_cut.py. Change the
lists below to move a path, the drain or the ashes. Along the fence the wind has left loose sand; under the porch the floor is
swept; at the gate the hard ground ends, so whoever comes in steps out of soft sand onto it.
"""
import bpy, math
import numpy as np
from mathutils import Matrix, Vector
import hall, shore
from hut import Heap, clay, dry_sand, lathe, plain, tube
from shore import Sh, attr, fbm, mix, new_mat, noise, sstep, vec

YAW, X0, Y0 = math.radians(-50), 60.0, -30.0
FWD, RIGHT = Vector((math.sin(YAW), math.cos(YAW), 0)), Vector((math.cos(YAW), -math.sin(YAW), 0))
SLOPE = (-0.01172, -0.01389, 0.5492)                      # the beach here, as a flat slope: per metre ahead, per metre right, at (0, 0)
FENCE = [(-14, 13.2), (-8.5, 13.2), (-5.2, 13.6), (-2.05, 13.0), (0.75, 13.0)]        # (right, ahead)
GATE = (13.0, -0.65)
PATHS = [(0.62, [(13.6, -0.65), (12.0, -0.45), (10.4, 0.75), (9.35, 2.2), (9.0, 3.4), (10.1, 4.2)]),      # (half width, points): gate to door
         (0.55, [(12.0, -0.6), (9.0, -1.0), (6.0, -0.7), (3.4, 0.1), (0.0, 0.5), (-4.0, 0.4)]),            # gate to the place where he sits
         (0.26, [(3.6, 0.2), (5.4, 0.7), (7.0, 1.9), (8.8, 3.0)])]                                                     # and from there to the door
DRAIN = [(3.2, -4.6), (6.5, -4.1), (9.6, -3.75), (12.2, -3.35), (13.7, -3.30), (15.5, -3.6)]               # cut for the rain; out under the fence
ASHES = [(8.6, -3.05, 0.55)]                               # (ahead, right, radius)
SEATS = [(4.5, 1.5, 0.95), (3.15, -0.86, 0.80)]            # where Patroclus and Achilles sit every day (briseis_cut.py), pressed flat: (ahead, right, radius)
BEACH = [(13.4, -0.65), (16.8, -0.7), (20.0, -2.6), (31.0, -12.0)]                                          # the way along the shore, in soft sand


hall.PLANE[:] = [SLOPE[0] * FWD.x + SLOPE[1] * RIGHT.x, SLOPE[0] * FWD.y + SLOPE[1] * RIGHT.y, 0.0]
hall.PLANE[2] = SLOPE[2] - hall.PLANE[0] * X0 - hall.PLANE[1] * Y0


def slope(x, y):
    """The height of the flat slope itself (for what was built level with it: the sill)."""
    f, r = places(x, y)
    return float(SLOPE[0] * f + SLOPE[1] * r + SLOPE[2])


def hall_matrix():
    """Where the hall stands (briseis_shot.py's M)."""
    x, y = on(7.0, 6.3)
    X = (FWD * 0.82 + RIGHT * 0.572).normalized()
    z = float(shore.sand_height(np.array([x]), np.array([y]))[0]) + 0.06
    return Matrix.Translation((x, y, z)) @ Matrix((X, Vector((0, 0, 1)).cross(X), Vector((0, 0, 1)))).transposed().to_4x4()


def footing(p, q, before=1.0, after=1.0):
    """The ground under a foot, along the line from p to q (ahead, right): a function of the metres from p. Lumps smaller than a
    foot are left out; what is one step deep (the porch's edge, the sand at the gate) is kept."""
    L = math.dist(p, q)
    s = np.arange(-before, L + after, 0.01)
    a = np.array([(q[0] - p[0]) / L, (q[1] - p[1]) / L])
    Z = []
    for side in (-0.09, -0.05, 0.05, 0.09):
        f, r = p[0] + a[0] * s - a[1] * side, p[1] + a[1] * s + a[0] * side
        x, y = X0 + FWD.x * f + RIGHT.x * r, Y0 + FWD.y * f + RIGHT.y * r
        Z.append(lay(x, y, hall_matrix())[0])
    w = np.exp(-0.5 * (np.arange(-15, 16) / 6.0) ** 2)
    z = np.convolve(np.pad(np.mean(Z, 0), 15, mode="edge"), w / w.sum(), "valid")
    return lambda x: float(np.interp(x, s, z))


def places(x, y):
    """World to (ahead, right)."""
    a, b = np.asarray(x, float) - X0, np.asarray(y, float) - Y0
    return a * FWD.x + b * FWD.y, a * RIGHT.x + b * RIGHT.y


def off(line, f, r):
    """Metres from a line of points."""
    d = np.full(np.shape(f), 1e9)
    for (a, b), (a2, b2) in zip(line[:-1], line[1:]):
        u = np.clip(((f - a) * (a2 - a) + (r - b) * (b2 - b)) / ((a2 - a) ** 2 + (b2 - b) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(f - a - u * (a2 - a), r - b - u * (b2 - b)))
    return d


def lay(x, y, M):
    """Height, and what lies where: (z, pack, path, ash, porch, drain), all but z from 0 to 1."""
    f, r = places(x, y)
    I = M.inverted()
    hx = I[0][0] * x + I[0][1] * y + I[0][3]
    hy = I[1][0] * x + I[1][1] * y + I[1][3]
    n1, n2 = fbm(f * 0.9 + 3, r * 0.9, 3) - 0.5, fbm(f * 2.6 + 9, r * 2.6 + 4, 3) - 0.5
    inside = np.interp(r, *zip(*FENCE)) - f
    inside = np.where(hy > hall.WIDE + 0.15, np.minimum(inside, 0.72 - r), np.where(hx > -0.3, 3.0, inside))
    path = np.zeros_like(f)
    for w, line in PATHS:
        path = np.maximum(path, sstep(1.5, 0.45, off(line, f, r) / w + 0.9 * n1 + 1.1 * n2))
    path = np.maximum(path, sstep(1.75, 1.25, np.abs(r - GATE[1]) + 0.5 * n1) * sstep(1.9, 0.9, inside + 0.8 * n1))      # everyone comes through the gate
    path = path * sstep(-0.35, 0.15, inside)
    porch = sstep(-0.22, 0.02, hx + 0.10 * n2) * (hy > -0.3) * (hy < hall.WIDE + 0.15)
    drift = np.maximum(sstep(1.15, 0.10, inside + 1.5 * n1 + 0.5 * n2), sstep(1.0, 0.2, np.hypot(np.maximum(-hx, 0), np.maximum(np.abs(hy - 7.0) - 0.2, 0)) + 0.6 * n1) * 0.7)
    pack = np.maximum(sstep(-0.12, 0.12, inside) * (1 - drift * (1 - path)), porch)
    drain = sstep(0.20, 0.04, off(DRAIN, f + 0.10 * n2, r + 0.45 * n1)) * (1 - porch)
    bank = np.exp(-((off(DRAIN, f + 0.10 * n2, r + 0.45 * n1) - 0.30) / 0.10) ** 2)
    ash = np.zeros_like(f)
    for a, b, w in ASHES:
        ash = np.maximum(ash, sstep(1.25, 0.35, np.hypot(f - a, r - b) / w + 0.8 * n1 + 0.5 * n2))
    z = SLOPE[0] * f + SLOPE[1] * r + SLOPE[2]
    lumps = 0.050 * (fbm(f * 4.6, r * 4.6 + 7, 4) - 0.5) + 0.022 * (fbm(f * 13 + 5, r * 13, 3) - 0.5)       # rain softens it, feet knead it, the sun bakes it
    hard = z + 0.034 * n1 - 0.036 * path + (0.010 * n2 + lumps) * (1 - 0.82 * path) - 0.060 * drain + 0.016 * bank + 0.030 * ash
    seat = np.zeros_like(f)
    for a, b, w in SEATS:                                            # (level there: clothes lie on it)
        seat = np.maximum(seat, sstep(1.0, 0.62, np.hypot(f - a, r - b) / w + 0.25 * n1))
    hard = hard * (1 - seat) + (z - 0.004) * seat
    hard = hard * (1 - porch) + (M.translation.z - 0.025 + 0.006 * n1) * porch
    soft = np.where(y < 4, shore.sand_height(x, np.minimum(y, 4.0)), -0.18 - 0.05 * (y - 4)) + 0.050 * drift * (inside > -0.3) * (0.6 + n1)
    return hard * pack + soft * (1 - pack), pack, path, ash, porch, drain


def earth():
    """dry_sand, and over it, where g.pack says so, earth: brown, dense, smooth on the paths, with small stones trodden into it,
    a skin of blown sand, damp where the rain stood, ashes, and the marks of a broom under the porch."""
    m = dry_sand()
    m.name = "yard_earth"
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    sand, sand_rough, sand_bump = (Sh(nt, b.inputs[k].links[0].from_socket) for k in ("Base Color", "Roughness", "Normal"))
    pack, path, ash, porch = attr(nt, "yard")
    drain, _, _, deep = attr(nt, "more")
    P = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
    x, y, z = P.xyz()
    big, mid, fine, grit = noise(nt, P, 0.75, 5.0), noise(nt, P, 5.0, 6.0), noise(nt, P, 48.0, 5.0), noise(nt, P, 420.0, 2.0)
    c = mix(nt, big, (0.070, 0.052, 0.037), (0.128, 0.098, 0.069))
    c = mix(nt, (mid * 2.6 - 0.95).clamp() * 0.55, c, (0.175, 0.138, 0.100))
    way = ((path - 0.42 + (mid - 0.5) * 1.5 + (fine - 0.5) * 0.5) * 3.2).clamp()                       # its edge is broken: it is walked here and there
    c = mix(nt, way * 0.42, c, mix(nt, mid, (0.165, 0.131, 0.096), (0.232, 0.190, 0.143)))             # polished, not pale
    dust = ((noise(nt, vec(nt, x * 0.9, y * 1.5, 4.0), 1.0, 6.0) - 0.50) * 5.0).clamp() * (1.0 - path * 0.55) * (1.0 - porch * 0.75)
    c = mix(nt, dust * 0.38, c, (0.290, 0.246, 0.192))                                                      # sand that the wind has blown over it
    damp = ((noise(nt, vec(nt, x * 0.55, y * 0.55, 9.0), 1.0, 5.0) - 0.55) * 7.0).clamp() * (1.0 - porch)
    c = mix(nt, (damp * 0.50 + drain * 0.75).clamp(), c, (0.082, 0.062, 0.046))
    c = mix(nt, porch * 0.50, c, (0.150, 0.118, 0.088))
    vo = nt.nodes.new("ShaderNodeTexVoronoi")                                                               # little stones, trodden in
    vo.inputs["Scale"].default_value = 29.0
    nt.links.new(vec(nt, x + (fine - 0.5) * 0.02, y, 0.0).s, vo.inputs["Vector"])
    pick, tone, size = Sh(nt, vo.outputs["Color"]).xyz()
    stone = ((size * 0.26 + 0.06 - Sh(nt, vo.outputs["Distance"])) * 22.0).clamp() * ((pick - 0.80) * 40.0).clamp() * (1.0 - porch * 0.8)
    c = mix(nt, stone * 0.85, c, mix(nt, tone, (0.085, 0.079, 0.072), (0.225, 0.207, 0.182)))
    c = mix(nt, ((grit - 0.60) * 7.0).clamp() * 0.45, c, (0.060, 0.047, 0.036))
    ck = nt.nodes.new("ShaderNodeTexVoronoi")                                                               # where puddles dried, it has cracked
    ck.feature, ck.inputs["Scale"].default_value = "DISTANCE_TO_EDGE", 8.5
    nt.links.new(vec(nt, x + (mid - 0.5) * 0.16, y + (fine - 0.5) * 0.05, 0.0).s, ck.inputs["Vector"])
    crack = ((0.030 - Sh(nt, ck.outputs["Distance"])) * 60.0).clamp() * ((big - 0.50 + (mid - 0.5) * 0.4) * 9.0).clamp() * (1.0 - way * 0.75) * (1.0 - porch)
    c = mix(nt, crack * 0.72, c, (0.032, 0.024, 0.018))
    c = mix(nt, (ash * 1.6).clamp() * 0.55, c, (0.045, 0.039, 0.034))                                       # soot trodden out around it
    c = mix(nt, ((ash - 0.45 + (mid - 0.5) * 0.9) * 4.0).clamp() * 0.85, c, mix(nt, fine, (0.110, 0.105, 0.099), (0.250, 0.242, 0.231)))
    c = mix(nt, ash * ((noise(nt, P, 17.0, 3.0) - 0.56) * 12.0).clamp(), c, (0.013, 0.012, 0.011))          # and charcoal
    c = mix(nt, deep * 0.30, c, (0.100, 0.078, 0.058))
    c = mix(nt, pack, sand, c)
    nt.links.new(c.s, b.inputs["Base Color"])
    rough = (0.93 - path * 0.10 - damp * 0.12 - drain * 0.25).clamp(0.3, 1.0)
    nt.links.new((sand_rough * (1.0 - pack) + rough * pack).s, b.inputs["Roughness"])
    # its relief: fine crumbs, stones, and the broom's strokes, which lie in arcs
    u = x * 0.9 + y * 0.45 + (noise(nt, P, 0.9, 2.0) - 0.5) * 2.2
    broom = noise(nt, vec(nt, u * 95.0, (y * 0.9 - x * 0.45) * 2.0, 1.0), 1.0, 3.0) * porch
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.0105
    nt.links.new((mid * 1.1 * (1.0 - way * 0.6) + fine * 0.80 * (1.0 - way * 0.75) - crack * 1.1 + stone * 0.9 + grit * 0.10 + broom * 0.55).s, bp.inputs["Height"])
    way = nt.nodes.new("ShaderNodeMix")
    way.data_type = "VECTOR"
    nt.links.new(pack.s, way.inputs["Factor"])
    vectors = [s for s in way.inputs if s.type == "VECTOR" and s.enabled]
    nt.links.new(sand_bump.s, vectors[-2])
    nt.links.new(bp.outputs[0], vectors[-1])
    nt.links.new(next(s for s in way.outputs if s.type == "VECTOR" and s.enabled), b.inputs["Normal"])
    return m


def fence(points, ground, seed=12, height=1.60, gap=0.118):
    """Stakes set close together (24.453), nine years on: some have sunk or lean, a few have been replaced with new, paler and
    thicker ones, two have broken off, and old ship's rope holds them to a rail behind."""
    rng = np.random.default_rng(seed)
    old, new, rope = Heap(), Heap(), Heap()
    P = np.array(points, float)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    at = lambda s: np.array((np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])))
    lean, tied = 0.0, None
    S, s = [], 0.0
    while s < d[-1]:
        S.append(s)
        s += gap * rng.uniform(0.86, 1.16)
    for n, s in enumerate(S):
        x, y = at(s) + rng.normal(0, 0.020, 2)
        t = (at(min(s + 0.1, d[-1])) - at(max(s - 0.1, 0)))
        t /= np.linalg.norm(t)
        z = ground(x, y)
        kind = rng.random()
        lean = 0.75 * lean + rng.normal(0, 0.028)                     # neighbours lean together
        a = t * (lean + rng.normal(0, 0.018)) + np.array((-t[1], t[0])) * rng.normal(0, 0.035)
        r, tall = rng.uniform(0.046, 0.068), height * (1 + 0.035 * math.sin(s * 1.3)) + rng.normal(0, 0.075)
        h = old
        if kind < 0.09:
            h, r, tall = new, rng.uniform(0.058, 0.074), tall + rng.uniform(0.02, 0.16)
        elif kind < 0.13:
            tall *= rng.uniform(0.55, 0.78)
        q = np.array((x + a[0], y + a[1], z + tall))
        tube(h, (x, y, z - 0.12), q, r, r * 0.86, rng, around=12, step=0.10, rough=0.022, bend=0.020)
        tip = rng.uniform(0.09, 0.20) if h is old else 0.20
        tube(h, q - (0, 0, 0.004), q + (a[0] * 0.1, a[1] * 0.1, tip), r * 0.86, r * rng.uniform(0.10, 0.45), rng, around=10, step=0.04, rough=0.006)
    side = lambda s: (lambda t: np.array((-t[1], t[0])) / np.linalg.norm(t))(at(min(s + 0.1, d[-1])) - at(max(s - 0.1, 0)))
    for up in (0.62, 1.22):                                           # the rope: over one stake, under the next, knotted and slack
        a, s0 = [], rng.uniform(0, 0.3)
        for s in np.arange(s0, d[-1] - 0.05, 0.030):
            c = at(s) + side(s) * 0.074 * math.copysign(abs(math.sin(math.pi * s / (gap * 3))) ** 0.4, math.sin(math.pi * s / (gap * 3)))
            a.append((*c, ground(*at(s)) + up + 0.035 * math.sin(s * 2.1 + up) + 0.02 * math.sin(s * 5.7)))
        if len(a) > 4:
            hall.sweep(rope, a, 0.0125, rng, around=7)
        for s in np.arange(s0 + 0.8, d[-1] - 0.2, 1.9):                 # and wound round three times where it is tied
            c, n = at(s), side(s)
            for k in range(3):
                w = np.linspace(0, 2 * math.pi, 15)
                t = np.array((n[1], -n[0]))
                ring = [(*(c + n * 0.082 * math.cos(q) + t * 0.082 * math.sin(q)), ground(*c) + up + 0.027 * k - 0.02 + 0.012 * math.sin(q)) for q in w]
                hall.sweep(rope, ring, 0.0125, rng, around=7)
            end = [(*(c + n * (0.10 + 0.02 * math.sin(u * 5)) + np.array((n[1], -n[0])) * 0.03 * u), ground(*c) + up - 0.32 * u) for u in np.linspace(0, 1, 9)]
            hall.sweep(rope, end, 0.0105, rng, around=6)
    keep = [old.mesh("stakes", bpy.data.materials.get("old_stake") or hall.timber("old_stake", (0.245, 0.210, 0.170), (0.088, 0.070, 0.056), 0.60))]
    if new.V:
        keep.append(new.mesh("new_stakes", bpy.data.materials.get("new_stake") or hall.timber("new_stake", (0.430, 0.335, 0.225), (0.215, 0.158, 0.102), 0.12)))
    keep.append(rope.mesh("rope", bpy.data.materials.get("ship_rope") or plain("ship_rope", (0.175, 0.145, 0.108), 0.95, 0, 60.0, 0.6, 0.004)))
    return keep


def on(f, r):
    p = Vector((X0, Y0, 0)) + FWD * f + RIGHT * r
    return p.x, p.y


def bronze():
    """Good bronze that nobody polishes any more: brown, green in the hollows, still bright where it is taken hold of."""
    m, nt, out = new_mat("old_bronze")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    P = Sh(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"])
    z = P.xyz()[2]
    n, fine = noise(nt, P, 9.0, 6.0), noise(nt, P, 60.0, 4.0)
    green = ((n - 0.55) * 7.0).clamp() * 0.75
    c = mix(nt, n, (0.145, 0.085, 0.040), (0.330, 0.205, 0.095))
    c = mix(nt, ((z - 0.17) * 40.0).clamp() * 0.7, c, (0.620, 0.420, 0.200))
    c = mix(nt, green, c, (0.075, 0.125, 0.098))
    nt.links.new(c.s, b.inputs["Base Color"])
    nt.links.new((1.0 - green * 0.9).s, b.inputs["Metallic"])
    nt.links.new((0.36 + green * 0.5 + (fine - 0.5) * 0.25).clamp(0.2, 1.0).s, b.inputs["Roughness"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def cloth(name, color, stripe):
    m = plain(name, color, 0.95, 0, 40.0, 0.25, 0.002)
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    was = Sh(nt, b.inputs["Base Color"].links[0].from_socket)
    down = attr(nt, "g")[1]
    band = ((0.022 - (down - 0.10).m("ABSOLUTE")) * 300.0).clamp()
    nt.links.new(mix(nt, band * 0.85, was, stripe).s, b.inputs["Base Color"])
    return m


def household(M, ground, seed=21):
    """Few things, and each one used: in the porch two storage jars, a bench by the door, and a fine bronze basin that catches the
    drip of the roof; by the fence the fire place, firewood, and a line with a blanket and a net on it. Between the place where
    he sits and the gate there is nothing."""
    rng = np.random.default_rng(seed)
    keep = []
    floor = -0.025                                                    # the porch, in the hall's axes
    # the jars, against the far side of the porch
    for x, y, k, tilt in ((1.72, 6.42, 1.22, 0.03), (1.02, 6.52, 0.94, -0.05)):
        jar = Heap()
        V, F = lathe([(0.0, 0.0), (0.10, 0.0), (0.13, 0.05), (0.22, 0.22), (0.275, 0.44), (0.268, 0.58), (0.20, 0.72), (0.150, 0.775), (0.150, 0.81), (0.185, 0.835), (0.180, 0.86), (0.150, 0.852), (0.13, 0.80), (0.13, 0.6)], 56)
        jar.add(V, F, np.zeros((len(V), 4)))
        keep.append(jar.mesh("jar", bpy.data.materials.get("clay") or clay(), M @ Matrix.Translation((x, y, floor - 0.05)) @ Matrix.Rotation(tilt, 4, "X") @ Matrix.Scale(k, 4)))
    lid = Heap()                                                      # (one is covered with a board and a stone)
    tube(lid, (1.44, 6.42, 1.022), (2.00, 6.42, 1.026), 0.14, 0.14, rng, around=20, step=0.05, rough=0.006, square=0.9)
    lid.V[:] = [np.where(np.arange(3) == 2, 1.02 + (v - (0, 0, 1.02)) * 0.13, v) for v in lid.V]
    # the bench by the door
    wood_ = Heap()
    for k, y in enumerate((2.275, 2.425)):
        tube(wood_, (y - 0.02, 4.56, floor + 0.44), (y, 6.02, floor + 0.44), 0.074, 0.076, rng, around=26, step=0.04, rough=0.006, square=0.95)
        wood_.V[-3:] = [np.where(np.arange(3) == 2, floor + 0.44 + (v - (0, 0, floor + 0.44)) * 0.42, v) for v in wood_.V[-3:]]
    for y in (4.78, 5.80):
        for x in (2.23, 2.46):
            tube(wood_, (x + 0.02 * (x - 2.35), y, floor - 0.03), (x, y, floor + 0.42), 0.040, 0.044, rng, around=14, step=0.05, rough=0.008, square=0.6)
    keep.append(wood_.mesh("bench", hall.timber("bench_wood", (0.250, 0.185, 0.122), (0.095, 0.066, 0.043), 0.15), M))
    keep.append(lid.mesh("lid", bpy.data.materials.get("old_fir"), M))
    # the basin
    basin = Heap()
    V, F = lathe([(0.0, 0.012), (0.10, 0.010), (0.19, 0.045), (0.245, 0.115), (0.262, 0.185), (0.300, 0.200), (0.303, 0.212), (0.262, 0.205), (0.250, 0.180), (0.232, 0.118), (0.180, 0.058), (0.09, 0.024), (0.0, 0.024)], 72)
    basin.add(V, F, np.zeros((len(V), 4)))
    b = M @ Matrix.Translation((0.40, 6.16, floor + 0.004)) @ Matrix.Rotation(0.05, 4, "X")
    keep.append(basin.mesh("basin", bronze(), b))
    # the fire place: a ring of stones, burnt ends in it
    st, black = Heap(), Heap()
    f, r, _ = ASHES[0]
    stone = plain("yard_stone", (0.230, 0.208, 0.182), 0.9, 0, 14.0, 0.45, 0.010)
    for k in range(9):
        w = 2 * math.pi * (k + rng.uniform(-0.25, 0.25)) / 9.6
        x, y = on(f + 0.44 * math.cos(w), r + 0.44 * math.sin(w))
        V, F = lathe([(0.0, -0.55), (0.7, -0.45), (1.0, -0.05), (0.86, 0.35), (0.45, 0.56), (0.0, 0.60)], 14)
        V = V * (1 + 0.35 * (fbm(V[:, 0] * 1.3 + 9 * k, V[:, 1] * 1.3 + V[:, 2], 3) - 0.5))[:, None] * rng.uniform(0.085, 0.135) * rng.uniform(0.75, 1.25, 3)
        st.add(V + (x, y, ground(x, y) + 0.035), F, np.tile((0, 0, rng.random(), 0), (len(V), 1)))
    for w, L in ((0.3, 0.42), (2.0, 0.34), (3.9, 0.38)):
        p, q = on(f + 0.05 * math.cos(w), r + 0.05 * math.sin(w)), on(f + L * math.cos(w), r + L * math.sin(w))
        tube(black, (*p, ground(*p) + 0.05), (*q, ground(*q) + 0.075), 0.032, 0.040, rng, around=12, step=0.03, rough=0.02)
    keep += [st.mesh("fire_stones", stone), black.mesh("burnt", plain("burnt", (0.020, 0.018, 0.016), 0.95, 0, 30.0, 0.5))]
    # firewood along the fence, half used, and the block it is split on
    logs = Heap()
    for row, many in enumerate((13, 10, 6)):
        for k in range(many):
            a = -4.05 - 0.135 * (k + 0.5 * row) + rng.normal(0, 0.012)
            p, q = on(11.75 + rng.normal(0, 0.03), a), on(12.30 + rng.normal(0, 0.03), a + rng.normal(0, 0.02))
            z = slope(*p) + 0.055 + 0.112 * row + rng.normal(0, 0.006)
            tube(logs, (*p, z), (*q, z), rng.uniform(0.050, 0.068), rng.uniform(0.045, 0.062), rng, around=11, step=0.07, rough=0.022, square=0.5 * rng.random())
    p = on(10.9, -4.25)
    tube(logs, (*p, slope(*p) - 0.05), (*p, slope(*p) + 0.38), 0.19, 0.185, rng, around=30, step=0.05, rough=0.022)
    p, q = on(10.55, -4.05), on(10.78, -3.60)
    tube(logs, (*p, ground(*p) + 0.05), (*q, ground(*q) + 0.05), 0.052, 0.050, rng, around=11, step=0.07, rough=0.022, square=0.5)
    keep.append(logs.mesh("firewood", hall.timber("split_wood", (0.300, 0.225, 0.148), (0.130, 0.092, 0.060), 0.25)))
    # the line between two poles by the fence: a grey-brown blanket, and a net that has been mended
    poles, rope, wool, net = Heap(), Heap(), Heap(), Heap()
    A, B = on(12.35, -5.05), on(12.05, -8.3)
    za, zb = slope(*A) + 1.92, slope(*B) + 1.86
    for p, z, lean in ((A, za, 0.05), (B, zb, -0.06)):
        tube(poles, (*p, slope(*p) - 0.1), (p[0] + lean, p[1], z + 0.08), 0.042, 0.034, rng, around=12, step=0.10, rough=0.014, bend=0.03)
    A, B = np.array((A[0] + 0.05, A[1], za)), np.array((B[0] - 0.06, B[1], zb))
    line = lambda u: A + (B - A) * np.asarray(u, float)[..., None] - np.array((0, 0, 1.0)) * (0.62 * np.asarray(u) * (1 - np.asarray(u)))[..., None]
    hall.sweep(rope, line(np.linspace(0, 1, 60)), 0.008, rng, around=6)
    side = np.cross((B - A) / np.linalg.norm(B - A), (0, 0, 1.0))
    u, v = np.meshgrid(np.linspace(0.10, 0.47, 150), np.linspace(-0.62, 0.92, 90), indexing="ij")            # the blanket hangs over it, longer on this side
    fold = 0.045 * np.sin(u * 95 + 2.2 * np.sin(u * 31)) * sstep(0.0, 0.5, np.abs(v)) + 0.05 * (fbm(u * 14, v * 2.2 + 4, 3) - 0.5)
    over = np.abs(v)
    V = line(u) + side * (np.sign(v) * np.minimum(over, 0.03) + fold + 0.03 * np.sign(v))[..., None] - np.array((0, 0, 1.0)) * (np.maximum(over - 0.02, 0) * (1 - 0.03 * np.sin(u * 47)))[..., None]
    i, j = np.meshgrid(np.arange(149), np.arange(89), indexing="ij")
    F = np.stack([i * 90 + j, (i + 1) * 90 + j, (i + 1) * 90 + j + 1, i * 90 + j + 1], -1).reshape(-1, 4)
    wool.add(V.reshape(-1, 3), F, np.stack([u * 3.3, np.where(v > 0, 0.92 - v, 0.62 + v), 0 * u, 0 * u], -1).reshape(-1, 4))
    many = 26
    for k in range(many):                                             # the net: two families of cord that cross
        for way in (1, -1):
            s = np.linspace(0, 1, 26)
            a = 0.56 + 0.34 * k / many
            uu = np.clip(a + way * 0.10 * (s - 0.0) * (1 - 0.3 * s), 0.55, 0.93)
            drop = 0.95 * s * (0.80 + 0.35 * np.sin(uu * 21)) + 0.02 * np.abs(np.sin(s * 30))
            hall.sweep(net, line(uu) + side * (0.03 * np.sin(uu * 60 + s * 3))[:, None] - np.array((0, 0, 1.0)) * drop[:, None], 0.0038, rng, around=4)
    keep += [poles.mesh("poles", bpy.data.materials.get("old_stake")), rope.mesh("line", bpy.data.materials.get("ship_rope")),
             wool.mesh("blanket", cloth("blanket", (0.168, 0.146, 0.118), (0.045, 0.037, 0.031))), net.mesh("net", plain("net", (0.100, 0.080, 0.058), 0.95, 0, 40.0, 0.4))]
    return keep


class Ground:
    """hut.Ground's successor: one mesh, even on the screen, from under the camera to far down the beach."""
    def __init__(self, cam, M, cols=1260, rows=900, far=400.0, seed=3):
        self.M, rng = M, np.random.default_rng(seed)
        c, lens = np.array(cam.matrix_world.translation), cam.data.lens / cam.data.sensor_width
        ahead = cam.matrix_world.to_3x3() @ Vector((0, 0, -1))
        az = math.atan2(ahead.x, ahead.y) + np.arctan(np.linspace(-1, 1, cols) * 0.5 / lens * 1.12)
        d = 1 / np.linspace(1 / 1.0, 1 / far, rows)
        x, y = (c[0] + d[:, None] * np.sin(az)).ravel(), (c[1] + d[:, None] * np.cos(az)).ravel()
        dist = np.repeat(d, cols)
        z, pack, path, ash, porch, drain = lay(x, y, M)
        f, r = places(x, y)
        trod = np.maximum(pack * 0.3, sstep(1.4, 0.3, off(BEACH, f, r) + 1.0 * (fbm(x * 0.8, y * 0.8 + 5, 3) - 0.5)) * 0.9)
        q = sstep(-2.5, -9, y) * (1 - trod) * (1 - pack)             # the free beach: low soft ripples, and dunes far off
        bent = x * 0.86 + y * 0.5 + 0.55 * fbm(x * 0.5, y * 0.5, 3)
        rip = np.abs(np.sin(bent * 26 + 5 * fbm(x * 0.8 + 4, y * 0.8, 2)))
        z = z + q * (0.050 * (fbm(x * 0.55, y * 0.55, 4) - 0.5) + 0.008 * rip ** 1.4 * sstep(0.35, 0.60, fbm(x * 0.33 + 9, y * 0.33, 3)) * (dist < 25))
        z = z + 0.9 * sstep(-45, -90, y) * fbm(x * 0.05, y * 0.07, 3)
        # feet: deep in the soft sand, hardly to be seen on the hard
        T = []
        for line, many, wide in [(BEACH, 9, 0.36)] + [(p, 5.0, w * 1.25) for w, p in PATHS]:
            for (a, b), (a2, b2) in zip(line[:-1], line[1:]):
                L, h = math.hypot(a2 - a, b2 - b), math.atan2(b2 - b, a2 - a)
                for _ in range(int(many * L)):
                    u, v = rng.random(), rng.normal(0, wide)
                    T.append((a + u * (a2 - a) - v * math.sin(h), b + u * (b2 - b) + v * math.cos(h), h + rng.normal(0, 0.3) + (math.pi if rng.random() < 0.45 else 0)))
        T += [(GATE[0] + rng.uniform(0.2, 2.2), GATE[1] + rng.normal(0, 0.9), rng.uniform(0, 2 * math.pi)) for _ in range(130)]       # where people wait, outside
        T += [(rng.uniform(-3, 13), rng.uniform(-7, 3.5), rng.uniform(0, 2 * math.pi)) for _ in range(620)]          # and old ones, made in the wet and dried hard
        deep = np.zeros_like(x)
        near = np.nonzero(dist < 40)[0]
        cell = np.floor(np.stack([f, r], 1)[near] / 0.5).astype(np.int64)
        code = cell[:, 0] * 100003 + cell[:, 1]
        order = np.argsort(code)
        code, idx = code[order], near[order]
        for a, b, h in T:
            if any(math.hypot(a - p, b - q) < w * 0.95 for p, q, w in SEATS):
                continue
            i, j = math.floor(a / 0.5), math.floor(b / 0.5)
            k = np.concatenate([idx[np.searchsorted(code, m, "left"):np.searchsorted(code, m, "right")] for m in ((i + p) * 100003 + j + s for p in (-1, 0, 1) for s in (-1, 0, 1))])
            if not len(k):
                continue
            cs, sn = math.cos(h), math.sin(h)
            u, v = (f[k] - a) * cs + (r[k] - b) * sn, -(f[k] - a) * sn + (r[k] - b) * cs
            e = np.hypot(u / 0.155, v / (0.062 + 0.012 * np.tanh(u * 14))) + 0.35 * (fbm(f[k] * 14, r[k] * 14, 2) - 0.5)
            old = rng.choice((0.42, 0.68, 0.80), p=(0.16, 0.34, 0.50))        # (a few are crisp still, most of them half trodden away)
            m = rng.uniform(0.55, 1.0) * (1 - pack[k] * (old + (0.94 - old) * path[k])) * (1 - 0.95 * porch[k])
            z[k] += -0.030 * m * sstep(1.25, 0.35, e) + 0.011 * m * np.exp(-((e - 1.42) / 0.30) ** 2)
            deep[k] = np.maximum(deep[k] * 0.8, m * sstep(1.1, 0.3, e))
        wet = np.clip(sstep(-6.4, -1.9, y + 1.7 * (fbm(x * 0.42, y * 0.8 + 3, 4) - 0.5)), 0, 1)
        self.x, self.y, self.z = x, y, z
        self.ob = shore.grid_mesh("ground", np.stack([x, y, z], 1), rows, cols, earth(), {
            "sand": np.stack([wet, trod, deep, 0 * x], 1), "yard": np.stack([pack, path, ash, porch], 1), "more": np.stack([drain, 0 * x, 0 * x, deep], 1)})

        self.view, self.shape = (c, lens, math.atan2(ahead.x, ahead.y), far), (rows, cols)

    def heights(self, x, y):
        """Of many places at once: from the mesh where this camera has it (its rows and columns are even in 1/distance and across
        the picture), elsewhere from lay()."""
        c, lens, az0, far = self.view
        rows, cols = self.shape
        x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float))
        a = (np.arctan2(x - c[0], y - c[1]) - az0 + math.pi) % (2 * math.pi) - math.pi
        d = np.hypot(x - c[0], y - c[1])
        j = (np.tan(np.clip(a, -1.4, 1.4)) * lens / (0.5 * 1.12) + 1) / 2 * (cols - 1)
        i = (1 - 1 / np.maximum(d, 1e-3)) / (1 - 1 / far) * (rows - 1)
        on_it = (np.abs(a) < 1.4) & (i >= 0) & (i < rows - 1) & (j >= 0) & (j < cols - 1)
        i0, j0 = np.clip(i.astype(int), 0, rows - 2), np.clip(j.astype(int), 0, cols - 2)
        u, v, Z = i - i0, j - j0, self.z
        k = i0 * cols + j0
        z = (Z[k] * (1 - u) + Z[k + cols] * u) * (1 - v) + (Z[k + 1] * (1 - u) + Z[k + cols + 1] * u) * v
        return z if on_it.all() else np.where(on_it, z, lay(x, y, self.M)[0])

    def at(self, x, y):
        """The height under a foot or a stone: the middle of the ground just there, not one grain of it."""
        g = np.array([(p, q) for p in (-0.03, 0, 0.03) for q in (-0.03, 0, 0.03)])
        return float(np.median(self.heights(x + g[:, 0], y + g[:, 1])))


def scatter(G, cam, near=0.8, far=9.5, seed=31):
    """The small sharp things that give the ground its size: grit, broken shell, straw from the roof and from bedding, chips of
    wood by the block. More of them where nobody walks; the broom keeps the porch clean."""
    rng = np.random.default_rng(seed)
    c, lens, az0, _ = G.view

    def places_(n, keep, a=near, b=far):
        d, w = np.sqrt(rng.uniform(a * a, b * b, n)), az0 + np.arctan(rng.uniform(-1, 1, n) * 0.5 / lens * 1.06)
        x, y = c[0] + d * np.sin(w), c[1] + d * np.cos(w)
        _, pack, path, ash, porch, drain = lay(x, y, G.M)
        f, r = places(x, y)
        lump = fbm(f * 1.3 + 50, r * 1.3, 4)
        ok = rng.random(n) < keep(lump) * (1 - 0.80 * path) * (1 - 0.93 * porch) * (0.25 + 0.75 * pack)
        return x[ok], y[ok]

    def strew(name, V, F, x, y, size, mat, flat=1.0, sink=0.25):
        n, m = len(x), len(V)
        w, t = rng.uniform(0, 2 * math.pi, n), rng.normal(0, 0.25, (n, 2))
        S = size[:, None, None] * rng.uniform(0.7, 1.3, (n, 1, 3)) * np.array((1, 1, flat))
        P = V[None] * S
        X = P[..., 0] * np.cos(w)[:, None] - P[..., 1] * np.sin(w)[:, None]
        Y = P[..., 0] * np.sin(w)[:, None] + P[..., 1] * np.cos(w)[:, None]
        Z = P[..., 2] + X * t[:, :1] + Y * t[:, 1:] + (G.heights(x, y) + size * flat * (0.5 - sink))[:, None]
        h = Heap()
        h.add(np.stack([X + x[:, None], Y + y[:, None], Z], -1).reshape(-1, 3), (F[None] + m * np.arange(n)[:, None, None]).reshape(-1, 4),
              np.stack([np.zeros(n * m), np.zeros(n * m), np.repeat(rng.random(n), m), np.zeros(n * m)], 1))
        return h.mesh(name, mat, smooth=False)

    def own(name, dark, light, rough):
        m, nt, out = new_mat(name)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        nt.links.new(mix(nt, attr(nt, "g")[2], dark, light).s, b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = rough
        nt.links.new(b.outputs[0], out.inputs[0])
        return m
    keep = []
    V, F = lathe([(0.0, -0.5), (0.85, -0.25), (1.0, 0.1), (0.55, 0.5), (0.0, 0.55)], 6)
    x, y = places_(26000, lambda k: np.clip(k * 2.4 - 0.75, 0.05, 1))
    keep.append(strew("grit", V, F, x, y, 0.0022 + 0.0105 * rng.random(len(x)) ** 4, own("grit", (0.060, 0.050, 0.042), (0.260, 0.235, 0.200), 0.9), 0.8))
    V, F = lathe([(0.0, 0.10), (0.5, 0.18), (1.0, -0.10), (0.96, -0.16), (0.5, 0.10), (0.0, 0.03)], 7)       # a chip of a mussel or a cockle
    V = V * (1.0, 0.7, 1.0)
    x, y = places_(1100, lambda k: np.clip(k * 2.0 - 0.6, 0.1, 1))
    keep.append(strew("shell", V, F, x, y, rng.uniform(0.005, 0.013, len(x)), own("shell", (0.100, 0.098, 0.105), (0.480, 0.450, 0.400), 0.45)))
    V = np.array([(-0.5, -0.5, 0), (0.5, -0.5, 0), (0.5, 0.5, 0), (-0.5, 0.5, 0), (-0.5, 0, 1), (0.5, 0, 1)], float) * (1, 0.028, 0.022)
    F = np.array([(0, 1, 5, 4), (2, 3, 4, 5)])
    x, y = places_(5200, lambda k: np.clip(k * 4.0 - 1.75, 0.02, 1))
    keep.append(strew("straw", V, F, x, y, 0.025 + 0.11 * rng.random(len(x)) ** 2.2, own("straw", (0.120, 0.092, 0.058), (0.400, 0.325, 0.205), 0.7), sink=0.46))
    w, s = rng.uniform(0, 2 * math.pi, 260), 0.75 * np.sqrt(rng.random(260))
    bx, by = on(10.9, -4.25)
    V = np.array([(-0.5, -0.2, 0), (0.5, -0.16, 0.02), (0.45, 0.2, 0.10), (-0.4, 0.15, 0.06), (0, 0, 0.16), (0, 0, 0.16)], float)
    F = np.array([(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 4, 5)])
    keep.append(strew("chips", V, F, bx + s * np.cos(w), by + s * np.sin(w), rng.uniform(0.02, 0.07, 260), own("chips", (0.200, 0.140, 0.085), (0.460, 0.350, 0.225), 0.8)))
    print("SCATTER " + ", ".join(f"{o.name} {len(o.data.polygons)} faces" for o in keep), flush=True)
    return keep
