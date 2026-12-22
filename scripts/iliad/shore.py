"""The shore of Episode 1, scene 4, in the realistic look: a painted evening sky, a real sea, wet sand and the camp.

    import shore
    place = shore.Place(scene, cam, t0, t1)
    place.set(t, steps=[(x, y, heading, 'L', steps ago), ...], staff=[(x, y), ...])

Metres, Z up. The tide line runs along X at y = 0 and a bit; the sea is +Y, the beach -Y. Sea and sand are meshed
once per camera, evenly on the screen, so detail is spent where it is seen. The water itself is sea.py: a wave spectrum
(three tiles of different size) plus breakers that run in and fall. Waves too small for the mesh are not lost: their
slopes are carried as a spread, which widens the sun's glitter as it does on real water.
"""
import bpy, math, os, sys
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "cast")]
import sky

SUN_AZ, SUN_EL = 83.2, 5.2              # degrees from +X toward +Y, and above the horizon
SUN = np.array((math.cos(math.radians(SUN_AZ)) * math.cos(math.radians(SUN_EL)),
                math.sin(math.radians(SUN_AZ)) * math.cos(math.radians(SUN_EL)), math.sin(math.radians(SUN_EL))))
SEA_Z = -0.012


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- shader arithmetic, written as arithmetic

class Sh:
    """A socket that can be added, multiplied and so on; each operation makes the node for it."""
    def __init__(self, nt, s):
        self.nt, self.s = nt, s

    def _n(self, kind, op, *a):
        n = self.nt.nodes.new(kind)
        n.operation = op
        for i, v in enumerate(a):
            if isinstance(v, Sh):
                self.nt.links.new(v.s, n.inputs[i])
            elif v is not None:
                n.inputs[i].default_value = v
        return n

    def m(self, op, *a):
        return Sh(self.nt, self._n("ShaderNodeMath", op, self, *a).outputs[0])

    def v(self, op, *a, out=0):
        return Sh(self.nt, self._n("ShaderNodeVectorMath", op, self, *a).outputs[out])

    __add__ = __radd__ = lambda s, o: s.m("ADD", o)
    __mul__ = __rmul__ = lambda s, o: s.m("MULTIPLY", o)
    __sub__ = lambda s, o: s.m("SUBTRACT", o)
    __rsub__ = lambda s, o: s.m("MULTIPLY", -1.0).m("ADD", o)
    __truediv__ = lambda s, o: s.m("DIVIDE", o)
    __pow__ = lambda s, o: s.m("POWER", o)

    def clamp(self, a=0.0, b=1.0):
        return self.m("MAXIMUM", a).m("MINIMUM", b)

    def dot(self, o):
        return self.v("DOT_PRODUCT", o, out=1)

    def scale(self, k):
        n = self._n("ShaderNodeVectorMath", "SCALE", self)
        if isinstance(k, Sh):
            self.nt.links.new(k.s, n.inputs[3])
        else:
            n.inputs[3].default_value = k
        return Sh(self.nt, n.outputs[0])

    def xyz(self):
        n = self.nt.nodes.new("ShaderNodeSeparateXYZ")
        self.nt.links.new(self.s, n.inputs[0])
        return [Sh(self.nt, o) for o in n.outputs]


def vec(nt, *a):
    n = nt.nodes.new("ShaderNodeCombineXYZ")
    for i, v in enumerate(a):
        if isinstance(v, Sh):
            nt.links.new(v.s, n.inputs[i])
        else:
            n.inputs[i].default_value = v
    return Sh(nt, n.outputs[0])


def mix(nt, k, a, b):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type = "RGBA"
    for i, v in ((0, k), (6, a), (7, b)):
        if isinstance(v, Sh):
            nt.links.new(v.s, n.inputs[i])
        else:
            n.inputs[i].default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 else v
    return Sh(nt, n.outputs[2])


def noise(nt, vector, scale, detail=3.0, out=0, kind="ShaderNodeTexNoise"):
    n = nt.nodes.new(kind)
    nt.links.new(vector.s, n.inputs["Vector"])
    n.inputs["Scale"].default_value = scale
    if "Detail" in n.inputs:
        n.inputs["Detail"].default_value = detail
    return Sh(nt, n.outputs[out])


def attr(nt, name):
    n = nt.nodes.new("ShaderNodeVertexColor")
    n.layer_name = name
    return [*Sh(nt, n.outputs[0]).xyz(), Sh(nt, n.outputs[1])]


def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    out = m.node_tree.nodes.new("ShaderNodeOutputMaterial")
    return m, m.node_tree, out


# ---------------------------------------------------------------- sky and light

def sky_image():
    """Painted by cast/sky.py for this sun; kept in a file of its own (that module's cache goes by height only)."""
    if "shore_sky" in bpy.data.images:
        return bpy.data.images["shore_sky"]
    path = os.path.join(ROOT, "renders", "cache", f"shore_sky_{SUN_AZ:.1f}_{SUN_EL:.1f}.npy")
    if os.path.exists(path) and os.path.getmtime(path) > os.path.getmtime(sky.__file__):
        col = np.load(path)
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        col = sky.paint(SUN)
        np.save(path, col)
    im = bpy.data.images.new("shore_sky", sky.W, sky.H, alpha=False, float_buffer=True)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(np.concatenate([col, np.ones((*col.shape[:2], 1), np.float32)], -1).ravel())
    im.update()
    return im


def sky_at(nt, d):
    """Colour of the painted sky in direction d (unit vector socket)."""
    x, y, z = d.xyz()
    u = (y.m("ARCTAN2", x) / (2 * math.pi)).m("FRACT")
    v = ((z.m("ARCSINE").m("DEGREES") - sky.LOW) / (sky.HIGH - sky.LOW)).clamp(0.002, 0.998)
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image, tx.extension = sky_image(), "EXTEND"
    nt.links.new(vec(nt, u, v, 0.0).s, tx.inputs[0])
    return Sh(nt, tx.outputs[0])


def light(scene):
    w = bpy.data.worlds.new("shore")
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out, bg = nt.nodes.new("ShaderNodeOutputWorld"), nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    col = sky_at(nt, Sh(nt, tc.outputs["Generated"]))
    # the painted sun is for the camera only: everything else is lit by the lamp below
    lp = nt.nodes.new("ShaderNodeLightPath")
    soft = col.v("MINIMUM", (1.6, 1.1, 0.8))
    nt.links.new(mix(nt, Sh(nt, lp.outputs[0]), soft, col).s, bg.inputs[0])
    nt.links.new(bg.outputs[0], out.inputs[0])
    scene.world = w
    if hasattr(w, "sun_threshold"):
        w.sun_threshold = 0.0
    ld = bpy.data.lights.new("sun", "SUN")
    ld.energy, ld.color, ld.angle = 7.5, (1.0, 0.60, 0.30), math.radians(0.8)
    ld.specular_factor = 0.035          # (wet sand and water carry the sun's reflection themselves)
    ob = bpy.data.objects.new("sun", ld)
    scene.collection.objects.link(ob)
    ob.rotation_euler = Vector(SUN).to_track_quat("Z", "Y").to_euler()
    return ob


# ---------------------------------------------------------------- waves

NZ = sky.Noise(21)


def fbm(x, y, o=4):
    return NZ.fbm(np.asarray(x, np.float32) + 100, np.asarray(y, np.float32) + 100, o)


def shoreline(x):
    """y of the water's edge: lobes, as each run of water leaves them."""
    return 0.62 + 0.75 * (fbm(x * 0.33 + 3.1, 0 * x, 2) - 0.5) + 0.22 * np.abs(np.sin(x * 1.05 + 0.6)) + 0.1 * (fbm(x * 2.1, 0 * x + 9, 3) - 0.5)


def screen_grid(cam, z, cols, rows, y0, y1, over=1.12):
    """Points on the plane z, spaced evenly on the screen, from y0 to y1. Returns x, y and the spacing along y."""
    c, f = np.array(cam.matrix_world.translation), cam.data.lens / cam.data.sensor_width
    h = c[2] - z
    # rows even in 1/distance, which is even in height on the screen
    inv = np.linspace(1 / (y0 - c[1]), 1 / (y1 - c[1]), rows)
    yy = 1 / inv
    fwd = cam.matrix_world.to_3x3() @ Vector((0, 0, -1))
    turn = fwd.x / fwd.y
    s = np.linspace(-1, 1, cols) * 0.5 / f * over
    X = c[0] + yy[:, None] * (turn + s[None])
    Y = np.broadcast_to(yy[:, None] + c[1], X.shape)
    dy = np.broadcast_to(np.abs(np.gradient(yy))[:, None], X.shape)
    return X.ravel(), Y.ravel().copy(), dy.ravel().copy()


def grid_mesh(name, P, rows, cols, mat, attrs):
    me = bpy.data.meshes.new(name)
    i, j = np.meshgrid(np.arange(rows - 1), np.arange(cols - 1), indexing="ij")
    F = np.stack([i * cols + j, i * cols + j + 1, (i + 1) * cols + j + 1, (i + 1) * cols + j], -1).reshape(-1, 4)
    me.vertices.add(len(P))
    me.vertices.foreach_set("co", P.astype(np.float32).ravel())
    me.loops.add(F.size)
    me.loops.foreach_set("vertex_index", F.ravel().astype(np.int32))
    me.polygons.add(len(F))
    me.polygons.foreach_set("loop_start", np.arange(0, F.size, 4, dtype=np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    for k, v in attrs.items():
        a = me.color_attributes.new(k, "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", v.astype(np.float32).ravel())
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------- sand (the water is in sea.py)

def footprint(u, v):
    """Depth (0..1) of a bare left foot pressed in sand; u forward from the heel, v to its left; metres."""
    def el(cu, cv, a, b, p=2.6):
        return 1 - (np.abs((u - cu) / a) ** p + np.abs((v - cv) / b) ** p)
    d = np.maximum(el(0.035, 0.0, 0.042, 0.033), 0.95 * el(0.165, 0.0, 0.05, 0.047))
    d = np.maximum(d, 0.8 * el(0.10, 0.017, 0.075, 0.021))
    for cu, cv, r in ((0.238, -0.030, 0.0165), (0.236, -0.006, 0.0125), (0.226, 0.012, 0.0115), (0.213, 0.028, 0.0105), (0.196, 0.042, 0.010)):
        d = np.maximum(d, 0.9 * el(cu, cv, r * 1.2, r))
    return d


def sand_dry(x, y):
    return sstep(-3.4, -5.2, y + 1.3 * (fbm(x * 0.5 + 4, y * 0.6, 3) - 0.5))


def sand_height(x, y):
    """The beach before anyone walks on it."""
    z = np.where(y < 0.4, -0.018 * (y - 0.4), -0.05 * (y - 0.4))
    z = z + 0.030 * (fbm(x * 0.35, y * 0.5, 3) - 0.5) * sstep(0.6, -3, y)
    z = z + 0.0035 * (fbm(x * 5, y * 7, 3) - 0.5)
    z = z + sand_dry(x, y) * 0.022 * (fbm(x * 3.2, y * 3.6, 4) - 0.5)
    # rills where the last water ran back down
    # (they wander, and come and go: straight ones looked like the joints of a floor)
    wx, wy = fbm(x * 1.7 + 31, y * 1.7 + 2, 3) - 0.5, fbm(x * 1.7 + 3, y * 1.7 + 47, 3) - 0.5
    rill = np.abs(fbm(x * 2.4 + 0.8 * y + 2.6 * wx, y * 1.15 + 5 + 2.6 * wy, 3) - 0.5)
    some = sstep(0.42, 0.62, fbm(x * 0.9 + 11, y * 0.9 + 17, 2))
    return z - 0.0022 * some * np.exp(-(rill / 0.045) ** 2) * sstep(-3.5, -1.0, y)


class Sand:
    def __init__(self, cam, cols=1700, rows=1000):
        x, y, _ = screen_grid(cam, 0.0, cols, rows, cam.matrix_world.translation.y + 1.6, 4.0)
        self.x, self.y, self.z = x, y, sand_height(x, y)
        wet = np.clip(sstep(-6.4, -1.9, y + 1.7 * (fbm(x * 0.42, y * 0.8 + 3, 4) - 0.5)), 0, 1)
        film = np.clip(sstep(-4.6, -0.6, y + 2.4 * (fbm(x * 0.55 + 8, y * 1.3, 4) - 0.5)), 0, 1)
        self.look = np.stack([wet, film, sand_dry(x, y), 0 * x], 1)
        self.ob, self.shown, self.size = None, None, (rows, cols)

    def set(self, steps=(), staff=()):
        """steps: (heel x, y, heading, side, how many steps ago); staff: marks of its foot (x, y)."""
        key = (tuple(tuple(s[:4]) for s in steps), tuple(staff))
        if key == self.shown:
            return self.ob
        self.shown = key
        x, y, z, A = self.x, self.y, self.z.copy(), self.look.copy()
        for fx, fy, ang, side, ago in steps:
            c, s = math.cos(ang), math.sin(ang)
            u, v = (x - fx) * c + (y - fy) * s, -(x - fx) * s + (y - fy) * c
            k = np.nonzero((np.abs(u - 0.12) < 0.3) & (np.abs(v) < 0.2))[0]
            if not len(k):
                continue
            d = footprint(u[k], v[k] * (1 if side == "L" else -1)) + 0.5 * (fbm(x[k] * 28, y[k] * 28, 3) - 0.5)
            fresh = 0.25 + 0.75 * math.exp(-ago / 4.5)          # wet sand creeps back
            dent = 0.015 * fresh * sstep(-0.25, 0.55, d)
            level = np.median(self.z[k]) - 0.0045 * fresh       # and water seeps in: its surface is flat
            pressed = z[k] - dent + 0.0065 * fresh * np.exp(-((d + 0.5) / 0.30) ** 2)
            pool = sstep(0.0015, -0.0015, pressed - level) * A[k, 0]
            z[k] = np.maximum(pressed, np.where(A[k, 0] > 0.6, level, -9))
            A[k, 1] = np.maximum(A[k, 1], pool)
            A[k, 3] = np.maximum(A[k, 3], pool)
        for fx, fy in staff:
            r = np.hypot(x - fx, y - fy)
            z += -0.020 * sstep(0.02, 0.008, r) + 0.004 * np.exp(-((r - 0.032) / 0.012) ** 2)
        P = np.stack([x, y, z], 1).astype(np.float32)
        if self.ob is None:
            self.ob = grid_mesh("sand", P, *self.size, sand_material(), {"sand": A})
        else:
            me = self.ob.data
            me.vertices.foreach_set("co", P.ravel())
            me.color_attributes["sand"].data.foreach_set("color", A.astype(np.float32).ravel())
            me.update()
        return self.ob


def sand_material():
    m, nt, out = new_mat("sand")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    P = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
    wet, film, dry, pool = attr(nt, "sand")
    speck = noise(nt, P, 420.0, 2.0)
    blot = noise(nt, P, 2.2, 5.0)
    c = mix(nt, blot, (0.36, 0.255, 0.165), (0.27, 0.185, 0.118))
    c = mix(nt, wet, c, (0.085, 0.058, 0.040))
    c = mix(nt, ((speck - 0.60) * 5.0).clamp() * 0.6, c, (0.05, 0.035, 0.028))
    nt.links.new(c.s, b.inputs["Base Color"])
    ro = 0.88 - wet * 0.42 - film * 0.385 + (blot - 0.5) * 0.10 * wet
    nt.links.new(ro.clamp(0.045, 0.95).s, b.inputs["Roughness"])
    nt.links.new((0.25 + film * 0.55).s, b.inputs["Specular IOR Level"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.0012
    nt.links.new((1.0 - film * 0.93).s, bp.inputs["Strength"])
    nt.links.new((speck + noise(nt, P, 90.0, 3.0) * 1.5).s, bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    nt.links.new(b.outputs[0], out.inputs[0])
    return m


# ---------------------------------------------------------------- the camp, far behind him

def far_material(name, color, haze, strength=1.0):
    """Things too far to be lit in detail: their own dark colour sunk into the colour of the air there."""
    m, nt, out = new_mat(name)
    V = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Incoming"]).scale(-1.0).xyz()
    air = sky_at(nt, vec(nt, V[0], V[1], 0.02).v("NORMALIZE")).v("MINIMUM", (1.6, 1.0, 0.6))
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(mix(nt, haze, color, air).s, em.inputs[0])
    em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def polar(cam, az, d):
    """A place at distance d, az degrees right of straight out to sea, as the camera sees it."""
    c = cam.matrix_world.translation
    return c.x + d * math.sin(math.radians(az)), c.y + d * math.cos(math.radians(az))


def obj(name, V, F, mat):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F])
    me.materials.append(mat)
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.visible_shadow = False
    return o


def ship(mat, x, y, z, turn, L=24.0, mast=False, seed=0):
    """A black ship hauled up on the beach: a long low hull, the stern curling high, the bow cut forward."""
    n, k = 40, 9
    u = np.linspace(0, 1, n)
    keel = 0.55 + 2.0 * np.clip((0.10 - u) / 0.10, 0, 1) ** 2 + 1.0 * np.clip((u - 0.93) / 0.07, 0, 1) ** 2
    rail = 2.0 + 1.0 * (2 * u - 1) ** 2 + 3.6 * np.clip((0.12 - u) / 0.12, 0, 1) ** 1.6 + 1.3 * np.clip((u - 0.90) / 0.10, 0, 1) ** 1.2
    half = 1.9 * np.clip(np.sin(math.pi * np.clip(u * 0.96 + 0.02, 0, 1)), 0, 1) ** 0.45
    px = (u - 0.5) * L - 1.6 * np.clip((0.10 - u) / 0.10, 0, 1) ** 2 * -1.0
    V, F = [], []
    for i in range(n):
        for j in range(k):
            a = math.pi * j / (k - 1)
            V.append((px[i], half[i] * math.cos(a), keel[i] + (rail[i] - keel[i]) * (1 - math.sin(a) ** 0.8)))
    for i in range(n - 1):
        for j in range(k - 1):
            F.append((i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j))

    def beam(p, q, r):
        p, q = Vector(p), Vector(q)
        d = (q - p).normalized()
        s = d.cross(Vector((0.3, 0.5, 0.8))).normalized()
        t = d.cross(s)
        o = len(V)
        for c in (p, q):
            for a in range(6):
                w = a * math.pi / 3
                V.append(tuple(c + (s * math.cos(w) + t * math.sin(w)) * r))
        for a in range(6):
            F.append((o + a, o + (a + 1) % 6, o + 6 + (a + 1) % 6, o + 6 + a))
    for a in (0.28, 0.5, 0.72):                               # the props that hold her upright
        for s in (-1, 1):
            beam(((a - 0.5) * L, 1.7 * s, 2.0), ((a - 0.5) * L, 3.6 * s, 0.0), 0.13)
    if mast:
        beam((0.5, 0, 1.0), (0.5, 0, 10.5), 0.17)
        beam((0.6, 0, 10.2), (-0.42 * L, 0, 3.6), 0.05)      # stays fore and aft; the yard is down on the deck
        beam((0.4, 0, 10.2), (0.44 * L, 0, 3.4), 0.05)
    c, s = math.cos(turn), math.sin(turn)
    V = [(x + a * c - b * s, y + a * s + b * c, z + h) for a, b, h in V]
    return obj(f"ship{seed}", V, F, mat)


def camp(cam):
    rng = np.random.default_rng(8)
    land = far_material("farland", (0.030, 0.021, 0.018), 0.34)
    hull = far_material("hulls", (0.010, 0.007, 0.007), 0.20)
    tent = far_material("tents", (0.045, 0.030, 0.024), 0.30)
    # the bay curves out: a low spit of beach running in from the left and tapering into the sea
    n, k = 160, 10
    V, F = [], []
    for i in range(n):
        f = i / (n - 1)
        az = -27 + 19.5 * f
        top = (2.2 + 5.5 * (1 - f) ** 1.4 + 1.5 * float(fbm(np.array([f * 9.0]), np.array([0.0]), 4)[0])) * min(1, (1 - f) * 7) ** 0.7
        for j in range(k):
            d = 330 + 130 * j / (k - 1) + 40 * f
            px, py = polar(cam, az, d)
            V.append((px, py, SEA_Z - 0.3 + top * math.sin(math.pi * 0.5 * min(1, j / 5.0))))
    for i in range(n - 1):
        for j in range(k - 1):
            F.append((i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1))
    obj("spit", V, F, land)
    for i in range(12):
        az = -21.5 + 1.02 * i + rng.uniform(-0.12, 0.12)
        px, py = polar(cam, az, 352 + rng.uniform(-6, 14))
        ship(hull, px, py, 1.1, math.radians(rng.uniform(12, 34)), 22 + 4 * rng.random(), i in (2, 5, 9), i)
    for i in range(26):
        az = -23 + 12.5 * rng.random()
        px, py = polar(cam, az, 395 + 30 * rng.random())
        # low shelters of hides over a ridge pole, sagging, no two alike
        w, h, b = 2 + 3.2 * rng.random(), 1.3 + 1.5 * rng.random(), 2.6 + 2.2 * (1 - (az + 23) / 13)
        q, r = rng.uniform(-0.45, 0.1) * w, rng.uniform(0.1, 0.5) * w
        top = [(-w, -1.0), (-w * 0.95, h * 0.18), ((q - w) / 2, h * 0.52), (q, h), ((q + r) / 2, h * 0.90), (r, h * rng.uniform(0.85, 1.05)),
               ((r + w) / 2, h * 0.46), (w * 0.97, h * 0.12), (w, -1.0)]
        obj(f"tent{i}", [(px + u, py, b + v) for u, v in top], [tuple(range(len(top)))], tent)
    # cooking fires, and their smoke leaning off with the wind
    for i in range(6):
        px, py = polar(cam, -20.5 + 1.9 * i + rng.uniform(-0.4, 0.4), 348)
        m, nt, out = new_mat(f"fire{i}")
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs[0].default_value, em.inputs[1].default_value = (1.0, 0.30, 0.05, 1), 3.0
        nt.links.new(em.outputs[0], out.inputs[0])
        s = 0.20 + 0.12 * rng.random()
        obj(f"fire{i}", [(px - s, py, 1.6), (px + s, py, 1.6), (px, py, 1.6 + 2.6 * s)], [(0, 1, 2)], m)
        smoke(px, py + 3, 3.0, 26 + 16 * rng.random(), i)


def smoke(x, y, z, h, seed):
    m, nt, out = new_mat(f"smoke{seed}")
    n = 24
    V, F = [], []
    for i in range(n):
        f = i / (n - 1)
        cx = x - (0.30 * h * f + 0.55 * h * f ** 2)            # blown back along the beach
        w = 0.5 + 0.17 * h * f ** 0.8
        V += [(cx - w, y, z + h * f), (cx + w, y, z + h * f)]
    for i in range(n - 1):
        F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    o = obj(f"smoke{seed}", V, F, m)
    uv = o.data.uv_layers.new(name="uv")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / (n - 1))
    u, v, _ = Sh(nt, nt.nodes.new("ShaderNodeUVMap").outputs[0]).xyz()
    P = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
    side = (1.0 - (u * 2.0 - 1.0).m("ABSOLUTE")).clamp()
    a = side * side * (noise(nt, P, 0.22, 5.0) * 1.9 - 0.45).clamp() * (1.0 - v).clamp() * (v * 12.0).clamp() * 0.55
    em, tr, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    em.inputs[0].default_value = (0.21, 0.125, 0.105, 1)
    nt.links.new(a.s, mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.surface_render_method = "BLENDED"


def islands(cam):
    """Imbros and the peak of Samothrace, which really do stand off this beach to the west."""
    for name, az0, az1, d, peak, hz, seed in (("samothrace", 9.5, 19.5, 5200, 135, 0.80, 3), ("imbros", 13.0, 30.0, 4200, 62, 0.70, 5)):
        n, V, F = 200, [], []
        for i in range(n):
            f = i / (n - 1)
            px, py = polar(cam, az0 + (az1 - az0) * f, d)
            h = peak * math.sin(math.pi * f) ** 1.3 * (0.55 + 0.9 * float(fbm(np.array([f * 5.0 + seed]), np.array([1.0]), 5)[0]))
            V += [(px, py, -20), (px, py, h)]
        for i in range(n - 1):
            F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
        obj(name, V, F, far_material(name, (0.10, 0.065, 0.075), hz))


# ---------------------------------------------------------------- everything

def bloom(scene, strength=0.5):
    ng = bpy.data.node_groups.new("finish", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N, L = ng.nodes, ng.links
    rl, gl, out = N.new("CompositorNodeRLayers"), N.new("CompositorNodeGlare"), N.new("NodeGroupOutput")
    gl.inputs["Type"].default_value = "Bloom"
    for k, v in (("Threshold", 1.8), ("Strength", strength), ("Size", 0.7), ("Saturation", 1.0), ("Maximum", 14.0)):
        if k in gl.inputs:
            gl.inputs[k].default_value = v
    L.new(rl.outputs["Image"], gl.inputs["Image"])
    L.new(gl.outputs["Image"], out.inputs[0])
    scene.compositing_node_group = ng


def camera(scene, x=0.35, y=-7.7, z=0.86, lens=50.0, aim=(0.35, 0.0, 1.02), focus=7.7, fstop=4.0):
    cd = bpy.data.cameras.new("cam")
    cd.lens, cd.sensor_width, cd.clip_start, cd.clip_end = lens, 36.0, 0.05, 20000
    cam = bpy.data.objects.new("cam", cd)
    scene.collection.objects.link(cam)
    cam.location = (x, y, z)
    cam.rotation_euler = (Vector(aim) - Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler()
    cd.dof.use_dof, cd.dof.focus_distance, cd.dof.aperture_fstop = True, focus, fstop
    scene.camera = cam
    bpy.context.view_layer.update()
    return cam


def setup(scene, res=(1280, 720), samples=32, cycles=False):
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = samples
    scene.eevee.use_raytracing = True
    scene.eevee.use_shadows = True
    if cycles:
        scene.render.engine = "CYCLES"
        p = bpy.context.preferences.addons["cycles"].preferences
        p.compute_device_type = "METAL"
        p.get_devices()
        for d in p.devices:
            d.use = True
        c = scene.cycles
        c.device, c.samples, c.use_denoising, c.denoiser = "GPU", samples, True, "OPENIMAGEDENOISE"
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 6, 3, 3
        c.sample_clamp_indirect = 6.0
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = -0.55
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.image_settings.file_format = "PNG"


class Place:
    """All of it, for a camera that stands still. t0, t1: the times that will be asked for."""
    def __init__(self, scene, cam, t0, t1, detail=1.0):
        import sea
        light(scene)
        k = lambda n: int(n * detail)
        self.sea = sea.Sea(cam, k(1500), k(900))
        self.sand = Sand(cam, k(1700), k(1000))
        self.spray = sea.Spray(self.sea.waves, t0, t1)
        camp(cam)
        islands(cam)
        bloom(scene)

    def set(self, t, steps=(), staff=()):
        self.sea.set(t)
        self.sand.set(steps, staff)
        self.spray.set(t)


if __name__ == "__main__":
    import time
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc, T = bpy.context.scene, time.time()
    cam_ = camera(sc)
    walk_ = [(-0.75 - 0.435 * i, 0.09 * (1 if i % 2 else -1) - 0.05, 0.0, "LR"[(i + 1) % 2], i) for i in range(8)]
    times = [float(v) for v in opt("--t", "3.0").split(",")]
    place = Place(sc, cam_, min(times), max(times), float(opt("--detail", "0.7")))
    print(f"BUILT {time.time() - T:.1f} s", flush=True)
    setup(sc, tuple(int(v) for v in opt("--res", "1280x720").split("x")), int(opt("--samples", "24")), "--pathtrace" in argv)
    for i, t_ in enumerate(times):
        T = time.time()
        place.set(t_, walk_)
        U = time.time()
        sc.render.filepath = opt("--out", "/tmp/shore.png").replace(".png", f"_{i}.png" if len(times) > 1 else ".png")
        bpy.ops.render.render(write_still=True)
        print(f"AT {t_}: set {U - T:.1f} s, rendered {time.time() - U:.1f} s, drops {place.spray.count}", flush=True)
