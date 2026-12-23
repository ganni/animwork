"""Achilles' hut and the ground around it (Iliad 24.448-456: fir logs, a roof of downy reeds mown in the meadows, a courtyard
of close-set stakes, a door held by one bar). For Episode 1, scene 9, and every later scene that is played at this door.

    import hut
    H = hut.Hut(matrix)                 # logs, thatch, doorway, and what leans and stands by the door
    hut.stakes(points)                  # the fence of the courtyard, along a line of (x, y) in world metres
    G = hut.Ground(cam, trodden)        # dry sand from under the camera to the tide line, and trodden where people walk

The hut's own axes: X along the front wall, 0 to LONG; Y inward, 0 to DEEP; Z up. The door is in the front wall, from
DOOR[0] to DOOR[1], and leads into a dark room. All pieces are plain meshes made once, so nothing is worked out per frame.
"""
import bpy, math
import numpy as np
from mathutils import Matrix, Vector
import shore
from shore import Sh, attr, fbm, mix, new_mat, noise, sstep, vec

LONG, DEEP, WALL, RIDGE = 7.4, 5.0, 2.20, 4.70
DOOR, LINTEL = (2.45, 3.55), 1.92
OUT = 0.62                              # how far the eaves come out


# ---------------------------------------------------------------- meshes from many pieces

class Heap:
    """Pieces gathered into one mesh. Each point carries g = (metres along the piece, metres across, its own number, end grain)."""
    def __init__(self):
        self.V, self.F, self.G, self.n = [], [], [], 0

    def add(self, V, F, G):
        self.V.append(np.asarray(V, np.float32))
        self.F.append(np.asarray(F, np.int64) + self.n)
        self.G.append(np.asarray(G, np.float32))
        self.n += len(V)

    def mesh(self, name, mat, M=Matrix(), smooth=True):
        V, F, G = np.concatenate(self.V), np.concatenate(self.F), np.concatenate(self.G)
        me = bpy.data.meshes.new(name)
        me.vertices.add(len(V))
        me.vertices.foreach_set("co", V.ravel())
        tri = F[:, 3] < 0
        size = np.where(tri, 3, 4)
        flat = F.ravel()
        flat = flat[flat >= 0]
        me.loops.add(len(flat))
        me.loops.foreach_set("vertex_index", flat.astype(np.int32))
        me.polygons.add(len(F))
        me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(size)[:-1]]).astype(np.int32))
        me.update(calc_edges=True)
        me.polygons.foreach_set("use_smooth", np.full(len(F), smooth))
        a = me.color_attributes.new("g", "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", G.ravel())
        me.materials.append(mat)
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        ob.matrix_world = M
        return ob


def tube(h, p, q, r0, r1, rng, around=18, step=0.07, rough=0.012, bend=0.0, square=0.0):
    """A log or a pole from p to q: not quite round, not quite straight, with flat sawn or hewn ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    L = np.linalg.norm(q - p)
    d = (q - p) / L
    s = np.cross(d, (0.31, 0.17, 0.93) if abs(d[2]) < 0.8 else (1.0, 0.2, 0.0))
    s /= np.linalg.norm(s)
    t = np.cross(d, s)
    n, me = max(3, int(L / step)), rng.uniform(0, 90)
    u, a = np.linspace(0, 1, n), np.arange(around) / around * 2 * math.pi
    U, A = np.meshgrid(u, a, indexing="ij")
    R = r0 + (r1 - r0) * U
    if square:                                                       # hewn with an adze to four faces
        R = R * (1 - square + square * 0.93 / np.maximum(np.abs(np.cos(A)), np.abs(np.sin(A))) ** 0.9)
    R = R + rough * 2 * (fbm(U * L * 1.3 + me, 1.6 * np.cos(A) + 0.9 * np.sin(A) + me, 3) - 0.5) * (r0 / 0.13)
    R = R + rough * 0.9 * (fbm(U * L * 3 + 2 * me, 5 * np.cos(A) + 4 * np.sin(A) + me, 3) - 0.5)
    c = p + d * (U * L)[..., None] + (bend * np.sin(math.pi * U) * math.cos(me))[..., None] * s + (bend * np.sin(math.pi * U) * math.sin(me))[..., None] * t
    V = c + (np.cos(A) * R)[..., None] * s + (np.sin(A) * R)[..., None] * t
    G = np.stack([U * L, A * r0, 0 * U + me / 90, 0 * U], -1)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(around), indexing="ij")
    k = (j + 1) % around
    F = np.stack([i * around + j, i * around + k, (i + 1) * around + k, (i + 1) * around + j], -1).reshape(-1, 4)
    h.add(V.reshape(-1, 3), F, G.reshape(-1, 4))
    for ring, sign in ((0, -1), (n - 1, 1)):                           # its ends, cut across: two rings and a middle
        rim = V[ring]
        mid = rim.mean(0)
        P = np.concatenate([rim, mid + (rim - mid) * 0.5 + d * sign * 0.006 * rng.random(), [mid + d * sign * 0.008]])
        a0 = np.arange(around)
        b0 = (a0 + 1) % around
        F1 = np.stack([a0, b0, b0 + around, a0 + around], -1)
        F2 = np.stack([a0 + around, b0 + around, 0 * a0 + 2 * around, 0 * a0 - 1 - 10 ** 9], -1)
        rad = np.concatenate([np.full(around, r0), np.full(around, r0 / 2), [0]])
        g = np.stack([rad, np.concatenate([a, a, [0]]) * 0.1, 0 * rad + me / 90, 0 * rad + 1], -1)
        F = np.concatenate([F1, F2])
        h.add(P, F if sign > 0 else np.where(F[:, 3:] < 0, F[:, [1, 0, 2, 3]], F[:, ::-1]), g)


# ---------------------------------------------------------------- what they are made of

def wood(name, light, dark, grey=0.55, bark=0.0):
    """Timber that has stood in the salt wind: silver on the outside, warmer in the cracks and where bark is left."""
    m, nt, out = new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    along, across, own, end = attr(nt, "g")
    P = vec(nt, along * 1.0 + own * 57.0, across * 9.0, own * 31.0)
    fibre = noise(nt, vec(nt, along * 2.2 + own * 40.0, across * 85.0, own * 9.0), 1.0, 5.0)
    crack = noise(nt, vec(nt, along * 0.8 + own * 23.0, across * 26.0, own * 5.0), 1.0, 4.0)
    blot = noise(nt, P, 1.3, 4.0)
    c = mix(nt, (fibre * 1.6 - 0.3).clamp(), dark, light)
    c = mix(nt, (blot * 2.2 - 0.6).clamp() * grey, c, (0.245, 0.240, 0.228))
    split = ((crack - 0.62) * 14.0).clamp()
    c = mix(nt, split * 0.85, c, (0.018, 0.014, 0.011))
    if bark:
        flake = noise(nt, vec(nt, along * 2.4 + own * 57.0, across * 30.0, own * 31.0), 1.0, 8.0)
        on = ((flake - (0.72 - 0.25 * bark)) * 7.0).clamp()
        c = mix(nt, on * 0.65, c, mix(nt, fibre, (0.045, 0.034, 0.026), (0.140, 0.108, 0.080)))
    rings = ((along * 210.0 + (noise(nt, vec(nt, along * 30.0, across * 30.0, own * 7.0), 1.0, 2.0)) * 5.0).m("SINE") * 0.5 + 0.5)
    cut = mix(nt, rings, (0.115, 0.086, 0.060), (0.185, 0.148, 0.108))
    c = mix(nt, end, c, cut)
    c = mix(nt, own.m("FRACT") * 0.35, c, (0.075, 0.062, 0.052))
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.86
    b.inputs["Specular IOR Level"].default_value = 0.25
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value, bp.inputs["Strength"].default_value = 0.006, 0.8
    nt.links.new((fibre * 0.5 - split * 1.2 + blot * 0.4).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def reed():
    m, nt, out = new_mat("reed")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    along, across, own, tip = attr(nt, "g")
    P = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
    old = noise(nt, P, 1.1, 4.0)
    c = mix(nt, own, (0.150, 0.118, 0.078), (0.390, 0.325, 0.225))
    c = mix(nt, (old * 2.6 - 0.75).clamp() * 0.80, c, (0.165, 0.160, 0.145))                     # weathered grey in patches
    c = mix(nt, ((noise(nt, P, 0.7, 3.0) - 0.60) * 7.0).clamp() * 0.45, c, (0.075, 0.082, 0.045))    # and a little moss
    c = mix(nt, tip * 0.45, c, (0.050, 0.040, 0.030))
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.78
    b.inputs["Specular IOR Level"].default_value = 0.22
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def plain(name, color, rough=0.9, metal=0.0, scale=9.0, vary=0.35, bump=0.004):
    m, nt, out = new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    P = Sh(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"])
    n = noise(nt, P, scale, 5.0)
    c = mix(nt, n, tuple(v * (1 - vary) for v in color), tuple(v * (1 + vary) for v in color))
    nt.links.new(c.s, b.inputs["Base Color"])
    nt.links.new((rough + (n - 0.5) * 0.3).clamp(0.05, 1.0).s, b.inputs["Roughness"])
    b.inputs["Metallic"].default_value = metal
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = bump
    nt.links.new(noise(nt, P, scale * 4, 4.0).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def clay():
    """An old water jar: smoked, stained by salt where the damp comes through, sandy at the foot."""
    m, nt, out = new_mat("clay")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    P = Sh(nt, nt.nodes.new("ShaderNodeTexCoord").outputs["Object"])
    x, y, z = P.xyz()
    n, fine = noise(nt, P, 4.0, 6.0), noise(nt, P, 34.0, 5.0)
    c = mix(nt, n, (0.095, 0.064, 0.047), (0.185, 0.118, 0.080))
    c = mix(nt, ((noise(nt, vec(nt, x * 9.0, y * 9.0, z * 1.6), 1.0, 5.0) - 0.52) * 6.0).clamp() * 0.55, c, (0.260, 0.235, 0.200))       # runs of salt
    c = mix(nt, ((0.30 - z + (n - 0.5) * 0.35) * 4.0).clamp() * 0.7, c, (0.200, 0.170, 0.135))
    c = mix(nt, ((fine - 0.60) * 8.0).clamp() * 0.5, c, (0.040, 0.030, 0.025))
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = 0.92, 0.2
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.008
    nt.links.new((fine + (z * 90.0 + n * 3.0).m("SINE") * 0.25).s, bp.inputs["Height"])       # and the potter's fingers
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


# ---------------------------------------------------------------- the hut

def reeds(h, root, down, side, up, L, r, rng, lift):
    """Reeds lying on a slope: one long thin blade each, three-sided, its lower end lifted a little and cut off."""
    n = len(root)
    a = rng.normal(0, 0.075, n)[:, None]
    d = down * np.cos(a) + side * np.sin(a) + up * lift[:, None]
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    w = np.cross(d, up)
    w /= np.linalg.norm(w, axis=1, keepdims=True)
    v = np.cross(w, d)
    sag = up * (-0.05 * L ** 2)[:, None]
    rows = []
    for f, k in ((0.0, 0.8), (0.55, 1.0), (1.0, 0.75)):
        c = root + d * (L * f)[:, None] + sag * f ** 2
        rows += [c + w * (r * k)[:, None], c + v * (r * k * 1.2)[:, None], c - w * (r * k)[:, None]]
    V = np.stack(rows, 1).reshape(-1, 3)
    q = np.array([(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)])
    F = (q[None] + 9 * np.arange(n)[:, None, None]).reshape(-1, 4)
    end = np.concatenate([[[6, 7, 8]] + 9 * np.arange(n)[:, None, None]]).reshape(-1, 3)
    F = np.concatenate([F, np.concatenate([end, np.full((n, 1), -10 ** 9)], 1)])
    own = np.repeat(rng.random(n) ** 1.3, 9)
    f = np.tile(np.repeat([0.0, 0.55, 1.0], 3), n)
    h.add(V, F, np.stack([f * np.repeat(L, 9), 0 * f, own, (f == 1.0) * np.repeat(rng.random(n), 9)], 1))


def thatch(M, mat, rng, thick=1.0):
    h = Heap()
    pitch = math.atan2(RIDGE - WALL, DEEP / 2)
    slope = (DEEP / 2 + OUT) / math.cos(pitch)
    x0, x1 = -0.55, LONG + 0.55
    for s, y0 in ((1, -OUT), (-1, DEEP + OUT)):
        down, up, side = np.array((0, -s * math.cos(pitch), -math.sin(pitch))), np.array((0, -s * math.sin(pitch), math.cos(pitch))), np.array((1.0, 0, 0))
        top = np.array((0, DEEP / 2, RIDGE + 0.05))
        gap = 0.21
        many = 190 if s > 0 else 60
        for k in range(int(slope / gap) + 2):                          # courses, laid from the eave upward
            n = int((x1 - x0) * many * thick)
            x = rng.uniform(x0, x1, n)
            L = rng.normal(0.95, 0.08, n)
            wave = 0.05 * np.sin(x * 1.7 + 1.1 * k) + 0.05 * (fbm(x * 0.8, 0 * x + k, 3) - 0.5)       # no course is laid with a ruler
            tip = slope - 0.02 - gap * k + wave * (k > 0) + rng.normal(0, 0.022, n) + 0.035 * (fbm(x * 6, 0 * x + 3 * k, 2) - 0.5)
            hump = 0.09 * (fbm(x * 0.45 + 7, 0 * x + tip * 0.5, 3) - 0.5)
            root = top + down * (tip - L)[:, None] + side * x[:, None] + up * (0.055 + 0.085 * rng.random(n) + hump)[:, None]
            reeds(h, root, down, side, up, L, rng.uniform(0.0022, 0.0042, n), rng, rng.normal(0.045, 0.022, n))
        for lay in range(4):                                         # the cut edge along the eave, a hand and a half thick
            n = int((x1 - x0) * many * 1.6 * thick)
            x = rng.uniform(x0, x1, n)
            L = rng.normal(0.70, 0.05, n)
            tip = slope + 0.015 * lay + 0.05 * np.sin(x * 1.3) * 0.5 + rng.normal(0, 0.014, n)
            root = top + down * (tip - L)[:, None] + side * x[:, None] + up * (-0.135 + 0.048 * lay + 0.03 * rng.random(n))[:, None]
            reeds(h, root, down, side, up, L, rng.uniform(0.0025, 0.0045, n), rng, rng.normal(0.0, 0.015, n))
    # the ridge: a long roll of reeds laid across it
    n = int(LONG * 420 * thick)
    x, a = rng.uniform(x0, x1, n), rng.uniform(-1.9, 1.9, n)
    root = np.stack([x, DEEP / 2 + 0.19 * np.sin(a), RIDGE + 0.05 + 0.15 * np.cos(a)], 1)
    reeds(h, root, np.array((1.0, 0, 0)), np.array((0, 1.0, 0)), np.array((0, 0, 1.0)), rng.normal(0.8, 0.1, n), rng.uniform(0.002, 0.004, n), rng, rng.normal(0, 0.03, n))
    return h.mesh("thatch", mat, M)


def slab(h, corners):
    """A flat piece, both sides."""
    h.add(corners, [(0, 1, 2, 3)], [(0, 0, 0.5, 0)] * 4)


def lathe(profile, around=40):
    P = np.array(profile, float)
    a = np.arange(around) / around * 2 * math.pi
    V = np.stack([P[:, None, 0] * np.cos(a), P[:, None, 0] * np.sin(a), np.broadcast_to(P[:, None, 1], (len(P), around))], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(len(P) - 1), np.arange(around), indexing="ij")
    k = (j + 1) % around
    return V, np.stack([i * around + j, i * around + k, (i + 1) * around + k, (i + 1) * around + j], -1).reshape(-1, 4)


class Hut:
    def __init__(self, M=Matrix(), seed=4, thick=1.0, props=True):
        rng = np.random.default_rng(seed)
        self.M, self.objects = M, []
        keep = self.objects.append
        logs, beams, dark = Heap(), Heap(), Heap()
        z, k = 0.10, 0
        while z < WALL + 0.02:                                       # the walls: logs lying on each other, crossing at the corners
            r = rng.uniform(0.118, 0.142)
            for y in (0.0, DEEP):
                ends = (-rng.uniform(0.20, 0.36), LONG + rng.uniform(0.20, 0.36))
                flip = rng.random() < 0.5
                span = [ends] if y or z > LINTEL + 0.02 else [(ends[0], DOOR[0] - 0.05), (DOOR[1] + 0.05, ends[1])]
                for a, b in span:
                    p, q = (a, y, z + rng.normal(0, 0.006)), (b, y, z + rng.normal(0, 0.006))
                    tube(logs, *((q, p) if flip else (p, q)), r, r * 0.90, rng, around=22, step=0.06, rough=0.016, bend=0.012)
            for x in (0.0, LONG):
                tube(logs, (x, -rng.uniform(0.20, 0.36), z + 0.115), (x, DEEP + 0.28, z + 0.115), r, r * 0.92, rng, around=20, step=0.10, rough=0.016, bend=0.012)
            z += 2 * r - 0.024
            k += 1
        # moss and clay packed between them, and behind it the dark
        for y in (0.045, DEEP - 0.045):
            slab(dark, [(0, y, 0), (DOOR[0], y, 0), (DOOR[0], y, WALL), (0, y, WALL)])
            slab(dark, [(DOOR[1], y, 0), (LONG, y, 0), (LONG, y, WALL), (DOOR[1], y, WALL)])
            slab(dark, [(DOOR[0], y, LINTEL if y < 1 else 0), (DOOR[1], y, LINTEL if y < 1 else 0), (DOOR[1], y, WALL), (DOOR[0], y, WALL)])
        for x in (0.045, LONG - 0.045):
            slab(dark, [(x, 0, 0), (x, DEEP, 0), (x, DEEP, WALL), (x, 0, WALL)])
            slab(dark, [(x, 0, WALL), (x, DEEP, WALL), (x, DEEP / 2, RIDGE - 0.12), (x, DEEP / 2, RIDGE - 0.12)])
        pitch = math.atan2(RIDGE - WALL, DEEP / 2)
        drop = OUT * math.tan(pitch) - 0.10
        for a, b in ((-OUT + 0.08, DEEP / 2), (DEEP + OUT - 0.08, DEEP / 2)):
            slab(dark, [(-0.45, a, WALL - drop + 0.02), (LONG + 0.45, a, WALL - drop + 0.02), (LONG + 0.45, b, RIDGE), (-0.45, b, RIDGE)])
        # the frame of the door, the plate, the rafters that come out under the eaves, the gable poles
        for x in (DOOR[0] - 0.02, DOOR[1] + 0.02):
            tube(beams, (x, -0.03, -0.05), (x, -0.03, LINTEL + 0.02), 0.125, 0.115, rng, around=28, step=0.05, rough=0.010, square=1.0)
        tube(beams, (DOOR[0] - 0.42, -0.05, LINTEL + 0.10), (DOOR[1] + 0.40, -0.05, LINTEL + 0.115), 0.135, 0.125, rng, around=28, step=0.05, rough=0.012, square=1.0)
        tube(beams, (DOOR[0] - 0.1, -0.02, 0.02), (DOOR[1] + 0.1, -0.02, 0.02), 0.095, 0.09, rng, around=24, step=0.06, rough=0.012, square=0.8)
        for i in range(13):
            x = -0.32 + i * (LONG + 0.64) / 12 + rng.normal(0, 0.03)
            for a, s in ((-OUT + 0.12, 1), (DEEP + OUT - 0.12, -1)):
                tube(beams, (x, a, WALL - drop + 0.015), (x + rng.normal(0, 0.03), DEEP / 2 + 0.1 * s, RIDGE - 0.04), 0.050, 0.040, rng, around=12, step=0.15, rough=0.012, bend=0.02)
        # the rods that hold the thatch down, and the ropes over them
        for f, up in ((0.20, 0.17), (0.60, 0.17)):
            y = DEEP / 2 - f * (DEEP / 2 + OUT)
            zz = RIDGE + 0.05 - f * (DEEP / 2 + OUT) * math.tan(pitch)
            c = np.array((0, y, zz)) + np.array((0, -math.sin(pitch), math.cos(pitch))) * up
            tube(beams, (-0.45, c[1], c[2]), (LONG * 0.52, c[1] + 0.02, c[2] + 0.01), 0.022, 0.015, rng, around=10, step=0.08, rough=0.02, bend=0.03)
            tube(beams, (LONG * 0.47, c[1] - 0.03, c[2]), (LONG + 0.45, c[1], c[2] + 0.02), 0.022, 0.014, rng, around=10, step=0.08, rough=0.02, bend=0.03)
        # the door itself, pushed open into the dark, and its bar standing against the wall
        for i in range(5):
            u = 0.06 + 0.2 * i
            x, y = DOOR[1] - 0.06 - u * 0.24, 0.14 + u * 0.97
            tube(beams, (x, y, 0.08), (x, y, LINTEL - 0.03), 0.098, 0.096, rng, around=20, step=0.10, rough=0.008, square=1.0)
        old = wood("logs", (0.330, 0.250, 0.170), (0.090, 0.062, 0.042), 0.50, bark=0.70)
        hewn = wood("hewn", (0.340, 0.262, 0.180), (0.115, 0.084, 0.058), 0.40)
        keep(logs.mesh("logs", old, M))
        keep(beams.mesh("beams", hewn, M))
        keep(dark.mesh("packing", plain("packing", (0.050, 0.043, 0.034), 1.0), M, smooth=False))
        room = Heap()                                                # the room: nothing of it is lit
        a, b, c, e = 0.10, LONG - 0.10, 0.10, DEEP - 0.10
        slab(room, [(a, c, 0.012), (b, c, 0.012), (b, e, 0.012), (a, e, 0.012)])
        slab(room, [(a, e, 0), (b, e, 0), (b, e, WALL), (a, e, WALL)])
        slab(room, [(a, c, WALL - 0.02), (b, c, WALL - 0.02), (b, e, WALL - 0.02), (a, e, WALL - 0.02)])
        for x in (1.9, 5.2):
            slab(room, [(x, c, 0), (x, e, 0), (x, e, WALL), (x, c, WALL)])
        keep(room.mesh("room", plain("room", (0.020, 0.016, 0.013), 1.0), M, smooth=False))
        keep(thatch(M, reed(), rng, thick))
        if props:
            self.by_the_door(M, rng, hewn)

    def by_the_door(self, M, rng, hewn):
        """What can stand outside: two ash spears against the roof, a shield, a jar, wood for the fire. The way out of the door stays clear."""
        put = lambda h, name, mat, m=Matrix(), smooth=True: self.objects.append(h.mesh(name, mat, M @ m, smooth))
        bronze = plain("bronze", (0.150, 0.102, 0.056), 0.50, 0.90, 7.0, 0.55, 0.0015)
        poles, tips = Heap(), Heap()
        for x, lean, L in ((1.42, 0.10, 2.50), (1.70, -0.05, 2.38)):            # they lean on the edge of the roof, outside it
            foot, d = np.array((x + lean, -1.27, -0.03)), np.array((-lean, 0.50, 1.80))
            d /= np.linalg.norm(d)
            head = foot + d * L
            tube(poles, foot, head, 0.0165, 0.0135, rng, around=10, step=0.10, rough=0.003, bend=0.008)
            m = Matrix.Translation(head) @ Vector(d).to_track_quat("Z", "Y").to_matrix().to_4x4()
            V, F = lathe([(0.0155, -0.02), (0.017, 0.05), (0.012, 0.10), (0.036, 0.16), (0.030, 0.22), (0.014, 0.31), (0.0005, 0.37)], 16)
            V[:, 1] *= np.where(V[:, 2] > 0.09, 0.28, 1.0)
            V = np.array([m @ Vector(v) for v in V])
            tips.add(V, F, np.zeros((len(V), 4)))
        put(poles, "spears", hewn)
        put(tips, "points", bronze)
        # the shield: a shallow bowl of bronze with a rim, leaning on the logs
        r = np.linspace(0, 1, 150)                                   # beaten up into rings, and a boss in the middle
        ring = lambda q: sum(0.0065 * math.exp(-((q - c) / 0.014) ** 2) for c in (0.30, 0.355, 0.62, 0.675, 0.90)) + 0.030 * math.exp(-(q / 0.11) ** 4)
        prof = [(0.43 * q, 0.105 * (1 - q ** 2.2) + ring(q)) for q in r] + [(0.435, -0.004), (0.470, 0.002), (0.478, -0.008), (0.470, -0.016), (0.43, -0.014)]
        V, F = lathe(prof[::-1], 72)
        sh = Heap()
        sh.add(V, F, np.zeros((len(V), 4)))
        put(sh, "shield", bronze, Matrix.Translation((4.24,-0.34, 0.462)) @ Matrix.Rotation(math.radians(76), 4, "X"))
        jar = Heap()
        V, F = lathe([(0.0, 0.0), (0.10, 0.0), (0.13, 0.05), (0.21, 0.22), (0.255, 0.42), (0.235, 0.58), (0.15, 0.70), (0.105, 0.75), (0.105, 0.80), (0.145, 0.83), (0.14, 0.85), (0.115, 0.845), (0.09, 0.80), (0.09, 0.6)], 48)
        jar.add(V, F, np.zeros((len(V), 4)))
        put(jar, "jar", clay(), Matrix.Translation((2.12, -0.36, -0.06)) @ Matrix.Rotation(0.07, 4, "X") @ Matrix.Rotation(-0.05, 4, "Y") @ Matrix.Scale(0.72, 4))
        logs = Heap()
        for i in range(22):                                          # split wood, stacked against the wall toward the corner
            row = 0 if i < 9 else 1 if i < 16 else 2
            x = 0.28 + 0.145 * (i - (0, 9, 16)[row]) + 0.07 * row + rng.normal(0, 0.012)
            tube(logs, (x, -0.62 - rng.uniform(0, 0.08), 0.07 + 0.128 * row), (x + rng.normal(0, 0.02), -0.15, 0.07 + 0.128 * row), 0.066, 0.060, rng, around=12, step=0.08, rough=0.02, square=0.4 * rng.random())
        put(logs, "firewood", wood("split", (0.265, 0.200, 0.135), (0.120, 0.088, 0.062), 0.3, bark=0.6))


def stakes(points, rng=None, height=1.75, gap=0.115, ground=None):
    """The fence of the courtyard, "close-set stakes" (24.453): split trunks side by side, their tops hacked to points."""
    rng = rng or np.random.default_rng(12)
    h = Heap()
    P = np.array(points, float)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    for s in np.arange(0, d[-1], gap):
        x, y = np.interp(s, d, P[:, 0]) + rng.normal(0, 0.018), np.interp(s, d, P[:, 1]) + rng.normal(0, 0.018)
        z = float(shore.sand_height(np.array([x]), np.array([y]))[0]) if ground is None else ground
        t = height + rng.normal(0, 0.09)
        a = (rng.normal(0, 0.03), rng.normal(0, 0.03))
        r = rng.uniform(0.050, 0.068)
        tube(h, (x, y, z - 0.1), (x + a[0], y + a[1], z + t), r, r * 0.86, rng, around=11, step=0.14, rough=0.022, bend=0.015)
        tube(h, (x + a[0], y + a[1], z + t - 0.004), (x + a[0] * 1.1, y + a[1] * 1.1, z + t + 0.17), r * 0.86, 0.010, rng, around=9, step=0.05, rough=0.004)
    return h.mesh("stakes", bpy.data.materials.get("logs") or wood("logs", (0.235, 0.190, 0.140), (0.105, 0.080, 0.060), 0.62, bark=0.75))


# ---------------------------------------------------------------- the ground

def dry_sand():
    m, nt, out = new_mat("dry_sand")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    P = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
    wet, trod, deep, _ = attr(nt, "sand")
    q = P.xyz()
    damp = ((noise(nt, vec(nt, q[0] * 0.10, q[1] * 0.42, 3.0), 1.0, 6.0) - 0.47) * 6.0).clamp() * (1.0 - trod * 0.6)
    speck, blot = noise(nt, P, 520.0, 2.0), noise(nt, P, 1.4, 6.0)
    c = mix(nt, blot, (0.300, 0.258, 0.205), (0.215, 0.180, 0.142))
    c = mix(nt, ((speck - 0.57) * 6.0).clamp() * 0.65, c, (0.070, 0.056, 0.046))
    c = mix(nt, ((noise(nt, P, 300.0, 1.0) - 0.62) * 8.0).clamp() * 0.6, c, (0.50, 0.46, 0.40))              # bits of shell
    c = mix(nt, trod * 0.45, c, (0.165, 0.132, 0.102))                 # by the door the damp is trodden up
    c = mix(nt, deep * 0.55, c, (0.120, 0.095, 0.075))
    c = mix(nt, damp * 0.75, c, (0.128, 0.100, 0.076))                 # rain in the night, dried off in patches
    c = mix(nt, wet, c, (0.085, 0.066, 0.052))
    nt.links.new(c.s, b.inputs["Base Color"])
    nt.links.new((0.95 - wet * 0.62 + (blot - 0.5) * 0.2 * wet).clamp(0.12, 1.0).s, b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.25
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.0025
    nt.links.new((speck + noise(nt, P, 70.0, 4.0) * 2.0).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


def fan(cam, z, cols, rows, y0, y1, over=1.10):
    """shore.screen_grid for a camera that is turned well away from straight out to sea."""
    c, f = np.array(cam.matrix_world.translation), cam.data.lens / cam.data.sensor_width
    inv = np.linspace(1 / (y0 - c[1]), 1 / (y1 - c[1]), rows)
    yy = 1 / inv
    fwd = cam.matrix_world.to_3x3() @ Vector((0, 0, -1))
    az = math.atan2(fwd.x, fwd.y) + np.arctan(np.linspace(-1, 1, cols) * 0.5 / f * over)
    X = c[0] + yy[:, None] * np.tan(np.clip(az, -1.50, 1.50))[None]
    Y = np.broadcast_to(yy[:, None] + c[1], X.shape)
    dy = np.broadcast_to(np.abs(np.gradient(yy))[:, None], X.shape)
    return X.ravel(), Y.ravel().copy(), dy.ravel().copy()


class Ground:
    """The beach as this camera sees it, meshed evenly on the screen. trodden: [(x, y, radius, how much)], tracks: [[(x, y), ...]]."""
    def __init__(self, cam, trodden=(), tracks=(), cols=1500, rows=1100, far=400.0, seed=3):
        rng = np.random.default_rng(seed)
        c, f = np.array(cam.matrix_world.translation), cam.data.lens / cam.data.sensor_width
        fwd = cam.matrix_world.to_3x3() @ Vector((0, 0, -1))
        az = math.atan2(fwd.x, fwd.y) + np.arctan(np.linspace(-1, 1, cols) * 0.5 / f * 1.12)
        d = 1 / np.linspace(1 / 1.3, 1 / far, rows)
        x, y = (c[0] + d[:, None] * np.sin(az)).ravel(), (c[1] + d[:, None] * np.cos(az)).ravel()
        near = np.repeat(d, cols) < 45
        z = np.where(y < 4, shore.sand_height(x, np.minimum(y, 4.0)), -0.18 - 0.05 * (y - 4))
        trod = np.zeros_like(x)
        for a, b, r, k in trodden:
            trod = np.maximum(trod, k * sstep(1.25, 0.45, np.hypot(x - a, y - b) / r + 0.7 * (fbm(x * 0.9 + 3, y * 0.9, 3) - 0.5)))
        for path in tracks:
            Q = np.array(path, float)
            for (a, b), (a2, b2) in zip(Q[:-1], Q[1:]):
                L2 = (a2 - a) ** 2 + (b2 - b) ** 2
                u = np.clip(((x - a) * (a2 - a) + (y - b) * (b2 - b)) / L2, 0, 1)
                trod = np.maximum(trod, 0.75 * sstep(1.0, 0.25, np.hypot(x - a - u * (a2 - a), y - b - u * (b2 - b)) + 0.8 * (fbm(x * 0.8, y * 0.8 + 5, 3) - 0.5)))
        # wind has laid the rest in low soft ripples; dunes far up the beach
        q = sstep(-2.5, -9, y) * (1 - trod)
        bent = x * 0.86 + y * 0.5 + 0.55 * fbm(x * 0.5, y * 0.5, 3)
        rip = np.abs(np.sin(bent * 26 + 5 * fbm(x * 0.8 + 4, y * 0.8, 2)))
        z = z + q * (0.050 * (fbm(x * 0.55, y * 0.55, 4) - 0.5) + 0.008 * rip ** 1.4 * sstep(0.35, 0.60, fbm(x * 0.33 + 9, y * 0.33, 3)) * (np.repeat(d, cols) < 25))
        z = z + 0.9 * sstep(-45, -90, y) * fbm(x * 0.05, y * 0.07, 3)
        deep = np.zeros_like(x)
        # feet, hundreds of them, one over the other: soft dents with a pushed-up edge, as dry sand keeps them
        T = []
        for a, b, r, k in trodden:
            for _ in range(int(42 * r * r * k)):
                w, s = rng.uniform(0, 2 * math.pi), r * math.sqrt(rng.random()) * 1.05
                T.append((a + s * math.cos(w), b + s * math.sin(w), rng.uniform(0, 2 * math.pi)))
        for path in tracks:
            Q = np.array(path, float)
            for (a, b), (a2, b2) in zip(Q[:-1], Q[1:]):
                L, h = math.hypot(a2 - a, b2 - b), math.atan2(b2 - b, a2 - a)
                for _ in range(int(9 * L)):
                    u, v = rng.random(), rng.normal(0, 0.34)
                    T.append((a + u * (a2 - a) - v * math.sin(h), b + u * (b2 - b) + v * math.cos(h), h + rng.normal(0, 0.25) + (math.pi if rng.random() < 0.4 else 0)))
        T = np.array(T) if T else np.zeros((0, 3))
        T = T[np.hypot(T[:, 0] - c[0], T[:, 1] - c[1]) < 40] if len(T) else T
        cell = np.floor(np.stack([x, y], 1)[near] / 0.5).astype(np.int64)                 # look only at the points around each foot
        code = cell[:, 0] * 100003 + cell[:, 1]
        order = np.argsort(code)
        code, idx = code[order], np.nonzero(near)[0][order]
        for a, b, h in T:
            i, j = math.floor(a / 0.5), math.floor(b / 0.5)
            k = np.concatenate([idx[np.searchsorted(code, m, "left"):np.searchsorted(code, m, "right")] for m in ((i + p) * 100003 + j + q_ for p in (-1, 0, 1) for q_ in (-1, 0, 1))])
            if not len(k):
                continue
            cs, sn = math.cos(h), math.sin(h)
            u, v = (x[k] - a) * cs + (y[k] - b) * sn, -(x[k] - a) * sn + (y[k] - b) * cs
            e = np.hypot(u / 0.155, v / (0.062 + 0.012 * np.tanh(u * 14))) + 0.35 * (fbm(x[k] * 14, y[k] * 14, 2) - 0.5)
            m = rng.uniform(0.55, 1.0)
            dent = 0.030 * m * sstep(1.25, 0.35, e)
            z[k] += -dent + 0.011 * m * np.exp(-((e - 1.42) / 0.30) ** 2)
            deep[k] = np.maximum(deep[k] * 0.8, m * sstep(1.1, 0.3, e))
        wet = np.clip(sstep(-6.4, -1.9, y + 1.7 * (fbm(x * 0.42, y * 0.8 + 3, 4) - 0.5)), 0, 1)
        P = np.stack([x, y, z], 1)
        self.x, self.y, self.z = x, y, z
        self.ob = shore.grid_mesh("ground", P, rows, cols, dry_sand(), {"sand": np.stack([wet, trod, deep, 0 * x], 1)})

    def at(self, x, y):
        k = np.argpartition((self.x - x) ** 2 + (self.y - y) ** 2, 12)[:12]
        return float(np.median(self.z[k]))


def litter(ground, spots, n=900, seed=5):
    """Bits of reed fallen from the roof, twigs and pebbles, where the wind and feet have left them. spots: (x, y, radius)."""
    rng = np.random.default_rng(seed)
    h, st = Heap(), Heap()
    each = n // max(1, len(spots))
    for a, b, r in spots:
        w, s = rng.uniform(0, 2 * math.pi, each), r * np.sqrt(rng.random(each))
        px, py = a + s * np.cos(w), b + s * np.sin(w)
        for x, y in zip(px, py):
            z = ground.at(x, y)
            if rng.random() < 0.90:
                L, q = 0.03 + 0.20 * rng.random() ** 2.5, rng.uniform(0, 2 * math.pi)
                p0 = np.array((x, y, z + 0.006))
                x1, y1 = x + L * math.cos(q), y + L * math.sin(q)
                tube(h, p0, (x1, y1, ground.at(x1, y1) + 0.005), 0.0021, 0.0014, rng, around=5, step=0.2, rough=0.0)
            else:
                rr = 0.006 + 0.020 * rng.random() ** 3
                V, F = lathe([(0.0, -0.4), (0.7, -0.3), (1.0, 0.0), (0.75, 0.42), (0.0, 0.6)], 9)
                V = V * rr * rng.uniform(0.7, 1.3, 3) + (x, y, z + 0.2 * rr)
                st.add(V, F, np.tile((0, 0, rng.random(), 0), (len(V), 1)))
    o = [h.mesh("litter", bpy.data.materials.get("reed") or reed())]
    if st.V:
        o.append(st.mesh("pebbles", plain("pebble", (0.17, 0.155, 0.14), 0.75, 0, 30.0, 0.5)))
    return o


def wrack(ground, x0, x1, y0=-8.2, n=1500, seed=9):
    """The line of weed and sticks that the highest tide left along the beach, from x0 to x1."""
    rng = np.random.default_rng(seed)
    h = Heap()
    for _ in range(n):
        x = rng.uniform(x0, x1)
        lie = float(fbm(np.array([x * 0.22]), np.array([1.0]), 4)[0])
        if rng.random() > 0.15 + 1.5 * float(fbm(np.array([x * 0.6]), np.array([9.0]), 3)[0]) ** 2:
            continue
        y = y0 + 3.4 * (lie - 0.5) + rng.normal(0, 0.16)
        z, L, q = ground.at(x, y), rng.uniform(0.12, 0.60), rng.normal(0, 0.7)
        tube(h, (x, y, z + 0.01), (x + L * math.cos(q), y + L * math.sin(q), z + rng.uniform(0.01, 0.07)), rng.uniform(0.010, 0.030), 0.006, rng, around=6, step=0.06, rough=0.05, bend=0.05)
    return h.mesh("wrack", plain("wrack", (0.040, 0.034, 0.024), 0.7, 0, 12.0, 0.5))


def grass(ground, spots, seed=7):
    """Tufts of the hard grass that holds the sand together. spots: (x, y, size)."""
    rng = np.random.default_rng(seed)
    m, nt, out = new_mat("marram")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    along, _, own, _ = attr(nt, "g")
    c = mix(nt, own, (0.070, 0.090, 0.048), (0.215, 0.200, 0.115))
    c = mix(nt, (along * 1.6).clamp(), c, (0.260, 0.225, 0.145))
    nt.links.new(c.s, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.6
    nt.links.new(b.outputs[0], out.inputs[0])
    h = Heap()
    for x, y, size in spots:
        n, seg = int(210 * size), 7
        a, r = rng.uniform(0, 2 * math.pi, n), 0.13 * size * np.sqrt(rng.random(n))
        L, lean, z = rng.uniform(0.35, 0.80, n) * size, rng.uniform(0.10, 0.75, n), ground.at(x, y) - 0.02
        q = a + rng.normal(0, 0.5, n)
        f = np.linspace(0, 1, seg)
        bend = lean[:, None] * f ** 1.8 * L[:, None]
        cx = x + (r * np.cos(a))[:, None] + bend * np.cos(q)[:, None] - 0.18 * L[:, None] * f ** 2           # (the wind comes off the sea)
        cy = y + (r * np.sin(a))[:, None] + bend * np.sin(q)[:, None] - 0.10 * L[:, None] * f ** 2
        cz = z + L[:, None] * (f - 0.42 * lean[:, None] * f ** 2.4)
        w = 0.0030 * (1 - f ** 2.2)[None] + 0.0003
        s = np.stack([-np.sin(q), np.cos(q), 0 * q], 1)[:, None]
        C = np.stack([cx, cy, cz], -1)
        V = np.stack([C - s * w[..., None], C + s * w[..., None]], 2).reshape(-1, 3)
        i = np.arange(seg - 1) * 2
        F = np.stack([i, i + 1, i + 3, i + 2], -1)
        F = (F[None] + (np.arange(n) * 2 * seg)[:, None, None]).reshape(-1, 4)
        g = np.stack([np.tile(np.repeat(f, 2), n) * np.repeat(L, 2 * seg), 0 * V[:, 0], np.repeat(rng.random(n), 2 * seg), 0 * V[:, 0]], 1)
        h.add(V, F, g)
    return h.mesh("marram", m)
