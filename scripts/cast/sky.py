"""The evening sky over Troy, painted in numpy: a low sun, a gradient that turns round it, high streaks and a broken
deck of cloud lit from underneath. Saved once per sun height as a picture wrapped round the horizon (azimuth by
elevation, -2 to 43 degrees); above that the shader carries on with the plain gradient.

horizon(angle) is also the colour of the dusty air in front of far things (city.py), so land melts into sky.
"""
import bpy, math, os
import numpy as np

W, H, LOW, HIGH = 8192, 1024, -2.0, 43.0
# colour of the sky at the horizon by angle from the sun (degrees), scene-linear
TABLE = ((0, (1.55, 0.62, 0.14)), (6, (1.15, 0.43, 0.10)), (16, (0.74, 0.265, 0.082)), (32, (0.46, 0.175, 0.085)),
         (60, (0.29, 0.135, 0.105)), (110, (0.18, 0.115, 0.14)), (180, (0.15, 0.11, 0.165)))


def horizon(a):
    x = [t[0] for t in TABLE]
    return np.stack([np.interp(a, x, [t[1][i] for t in TABLE]) for i in range(3)], -1)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Noise:
    def __init__(self, seed):
        self.t = np.random.default_rng(seed).random((256, 256), np.float32)

    def __call__(self, x, y):
        ix, iy = np.floor(x), np.floor(y)
        fx, fy = (x - ix).astype(np.float32), (y - iy).astype(np.float32)
        i, j = ix.astype(np.int32) & 255, iy.astype(np.int32) & 255
        i1, j1 = (i + 1) & 255, (j + 1) & 255
        fx, fy = fx ** 3 * (fx * (fx * 6 - 15) + 10), fy ** 3 * (fy * (fy * 6 - 15) + 10)
        t = self.t
        return (t[i, j] * (1 - fx) + t[i1, j] * fx) * (1 - fy) + (t[i, j1] * (1 - fx) + t[i1, j1] * fx) * fy

    def fbm(self, x, y, octaves, foot=None, gain=0.5):
        """foot: size of a pixel in these units; finer octaves than that fade to their mean instead of shimmering."""
        out, a, s, tot = 0.0, 1.0, 1.0, 0.0
        for k in range(octaves):
            n = self(x * s + 17.3 * k, y * s - 9.1 * k)
            if foot is not None:
                n = 0.5 + (n - 0.5) * np.clip(1.4 - 2.0 * foot * s, 0, 1)
            out, tot = out + a * n, tot + a
            a, s = a * gain, s * 2.03
        return out / tot


def paint(sun):
    """sun: unit vector toward it. Returns (H, W, 3), row 0 lowest."""
    az = (np.arange(W, dtype=np.float32) + 0.5) / W * 2 * math.pi
    el = np.radians(LOW + (np.arange(H, dtype=np.float32) + 0.5) / H * (HIGH - LOW))
    AZ, EL = np.meshgrid(az, el)
    ce, se = np.cos(EL), np.sin(EL)
    dx, dy = ce * np.cos(AZ), ce * np.sin(AZ)
    ang = np.degrees(np.arccos(np.clip(dx * sun[0] + dy * sun[1] + se * sun[2], -1, 1))).astype(np.float32)
    saz = math.atan2(sun[1], sun[0])
    turn = np.degrees(np.abs((AZ - saz + math.pi) % (2 * math.pi) - math.pi))
    E = np.degrees(EL)
    # clear air: warm at the horizon, rose, then slate blue
    hz = horizon(np.maximum(ang, turn * 0.75))
    near = np.exp(-(turn / 55) ** 2)[..., None]
    mid = np.array((0.235, 0.125, 0.135)) * (0.65 + 0.75 * near) + np.array((0.07, 0.02, 0)) * near
    high = np.array((0.072, 0.082, 0.165)) * (0.8 + 0.4 * near)
    top = np.array((0.028, 0.048, 0.12))
    k1, k2, k3 = (smooth(a, b, E)[..., None] for a, b in ((0.0, 9), (6, 18), (18, 44)))
    col = hz * (1 - k1) + mid * k1
    col = col * (1 - k2) + high * k2
    col = col * (1 - k3) + top * k3
    halo = np.exp(-ang / 3.6)[..., None] * np.array((1.3, 0.56, 0.15)) + np.exp(-ang / 13.0)[..., None] * np.array((0.32, 0.115, 0.028))
    col = col + halo
    # clouds: layers of still air at a height, met by each line of sight (the earth curves away, so they end)
    R = 6371.0

    def layer(h):
        s = np.maximum(se, -0.01)
        d = np.sqrt((R * s) ** 2 + 2 * R * h + h * h) - R * s
        return d * dx, d * dy, d * math.radians((HIGH - LOW) / H) * np.minimum(h * 1.2 / np.maximum(d * np.maximum(s, 0.02), h), 1) + d * 0.0002, d
    sx, sy = sun[0] / math.hypot(sun[0], sun[1]), sun[1] / math.hypot(sun[0], sun[1])
    side = (-sy, sx)
    lit_c = horizon(np.maximum(ang * 0.6, 3)) * 1.1 + np.array((0.34, 0.10, 0.045)) + 0.9 * np.exp(-ang / 8.0)[..., None] * np.array((1.0, 0.42, 0.11))
    shade_c = np.array((0.105, 0.066, 0.092)) * (0.7 + 0.6 * near) + 0.16 * hz

    # high streaks, combed along the wind
    X, Y, foot, d = layer(9.0)
    a, b = X * side[0] + Y * side[1], X * sx + Y * sy
    n = Noise(5)
    warp = n.fbm(a / 26, b / 26, 3) * 9
    c = n.fbm((a * 0.45 + b * 0.5 + warp) / 17, (b - a * 0.35 + warp) / 3.6, 6, foot / 3.6, 0.55)
    c = smooth(0.50, 0.78, c) * smooth(0.36, 0.60, n.fbm(a / 60 + 7, b / 60, 3)) * smooth(0.6, 5, E)
    c = (0.72 * c)[..., None]
    col = col * (1 - c) + (lit_c * 0.95 + 0.05) * c

    # the broken deck: puffs in rows, thick parts dark, edges toward the sun burning
    X, Y, foot, d = layer(2.6)
    a, b = (X * side[0] + Y * side[1]) / 2.3, (X * sx + Y * sy) / 2.5
    n = Noise(11)
    wa, wb = n.fbm(a / 3 + 5, b / 3, 3) * 1.6, n.fbm(a / 3, b / 3 + 9, 3) * 1.6
    cover = n.fbm(a / 5.5 + 3, b / 5.5 + 1, 3)

    def dens(da, db, oc):
        f = n.fbm(a + wa + da, b + wb + db, oc, foot / 2.5, 0.53)
        return np.clip((f + 0.75 * (cover - 0.5) - 0.585) / 0.17, 0, 1)
    D = dens(0, 0, 7)
    # light comes in from the sun's side, low: what stands sunward shades this piece
    T = sum(dens(0, s, 4) * w for s, w in ((0.13, 0.5), (0.32, 0.6), (0.65, 0.5)))
    lit = np.exp(-2.3 * T) * (0.4 + 0.6 * np.exp(-1.4 * D)) + 0.06
    alpha = (1 - np.exp(-3.6 * D)) * smooth(0.4, 3.0, E) * smooth(43, 30, E)
    silver = np.exp(-ang / 11.0) * np.exp(-3.0 * D)
    cc = shade_c * (1 - lit[..., None]) + lit_c * 1.25 * lit[..., None] + silver[..., None] * np.array((1.6, 0.85, 0.35))
    # far cloud sinks into the haze of the horizon
    far = (1 - np.exp(-d / 95.0))[..., None] * 0.75
    cc = cc * (1 - far) + (hz + halo * 0.6) * far
    col = col * (1 - alpha[..., None]) + cc * alpha[..., None]

    # the sun itself, veiled by whatever cloud is over it
    veil = (1 - 0.8 * alpha) * (1 - 0.3 * c[..., 0])
    disc = smooth(0.42, 0.30, ang) * veil
    col = col + disc[..., None] * np.array((60, 34, 13)) + (np.exp(-ang / 1.1) * veil)[..., None] * np.array((3.2, 1.8, 0.7))
    return col.astype(np.float32)


def image(sun, root):
    """The painted sky for this sun as a Blender image; painted once and kept in renders/cache."""
    el = math.degrees(math.asin(sun[2]))
    src = os.path.getmtime(os.path.abspath(__file__))
    # kept as plain numbers: saved as a picture, Blender encoded it for a screen and it came back pale
    path = os.path.join(root, "renders", "cache", f"sky_{el:.1f}.npy")
    if os.path.exists(path) and os.path.getmtime(path) > src:
        col = np.load(path)
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        col = paint(sun)
        np.save(path, col)
    im = bpy.data.images.new("skypaint", W, H, alpha=False, float_buffer=True)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(np.concatenate([col, np.ones((H, W, 1), np.float32)], -1).ravel())
    im.update()
    return im


def hang(sun, root, strength=1.0):
    """Put the painted sky in the world for the camera; what it lends to shadows stays the set's own cool light."""
    nt = bpy.context.scene.world.node_tree
    N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])

    def m(op, a, b=0.0, c=0.0):
        n = N.new("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((a, b, c)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L.new(v, n.inputs[i])
        return n.outputs[0]
    u = m("FRACT", m("DIVIDE", m("ARCTAN2", sep.outputs[1], sep.outputs[0]), 2 * math.pi))
    v = m("DIVIDE", m("SUBTRACT", m("DEGREES", m("ARCSINE", sep.outputs[2])), LOW), HIGH - LOW)
    cb = N.new("ShaderNodeCombineXYZ")
    L.new(u, cb.inputs[0])
    L.new(m("MINIMUM", m("MAXIMUM", v, 0.002), 0.998), cb.inputs[1])
    tx = N.new("ShaderNodeTexImage")
    tx.image, tx.extension, tx.interpolation = image(sun, root), "EXTEND", "Linear"
    L.new(cb.outputs[0], tx.inputs[0])
    sc = N.new("ShaderNodeVectorMath")
    sc.operation = "SCALE"
    sc.inputs[3].default_value = strength / N["Background"].inputs["Strength"].default_value
    L.new(tx.outputs[0], sc.inputs[0])
    L.new(sc.outputs[0], N["sky_light"].inputs[7])
