"""The same shore on a grey morning: a closed sky, no sun, a cold sea. For Episode 1, scenes 9 and 10.

    import grey
    grey.morning()                  # before shore.Place(...): the place is then built under this sky
    place = shore.Place(...); place.set(t)
    grey.cool()                     # after the first place.set(): takes the sunset out of the water

shore.py and sea.py are not changed: this puts another sky, sun and lamp in their place while the script runs.
"""
import bpy, math, os
import numpy as np
from mathutils import Vector
import shore, sea, sky

HORIZON, OVERHEAD, DARK = np.array((0.50, 0.545, 0.585)), np.array((0.300, 0.340, 0.390)), np.array((0.165, 0.192, 0.228))
BRIGHT = 83.2                           # where the cloud is thinnest: over the sea, a little to the right (degrees from +X)


def paint():
    """The underside of cloud from one edge to the other, in rolls that run along the horizon and crowd together there."""
    H, W = sky.H, sky.W
    az = (np.arange(W, dtype=np.float32) + 0.5) / W * 2 * math.pi
    el = np.radians(sky.LOW + (np.arange(H, dtype=np.float32) + 0.5) / H * (sky.HIGH - sky.LOW))
    AZ, EL = np.meshgrid(az, el)
    s, E = np.maximum(np.sin(EL), 0.012), np.degrees(EL)
    d = 1.3 / s                                                     # km to the cloud along this line of sight
    X, Y = d * np.cos(EL) * np.cos(AZ), d * np.cos(EL) * np.sin(AZ)
    foot = d * math.radians((sky.HIGH - sky.LOW) / H) * np.minimum(1.0 / s, 30) * 0.5
    n, m = sky.Noise(31), sky.Noise(44)
    warp = n.fbm(X / 5 + 3, Y / 5, 3) * 3.2
    big = n.fbm((X + warp) / 5.5, (Y + warp) / 2.6, 5, foot / 2.6)
    fine = m.fbm((X + warp) / 1.7, (Y - warp) / 0.9, 6, foot / 0.9, 0.55)
    k = sky.smooth(0.34, 0.70, 0.66 * big + 0.34 * fine)[..., None]
    turn = np.degrees(np.abs((AZ - math.radians(BRIGHT) + math.pi) % (2 * math.pi) - math.pi))
    thin = np.exp(-(turn / 48) ** 2) * np.exp(-((E - 7) / 11) ** 2)
    up = sky.smooth(-1, 30, E)[..., None]
    base = HORIZON * (1 - up) + OVERHEAD * up
    col = DARK * (1 - k) * (0.75 + 0.5 * (1 - up)) + base * k + base * 0.35 * (1 - k)
    col = col * (1 + 0.42 * thin[..., None] * (0.4 + 0.6 * k))
    haze = np.exp(-np.maximum(E, 0) / 2.6)[..., None]               # far off all of it melts into one pale band
    band = HORIZON * (0.86 + 0.34 * np.exp(-(turn / 60) ** 2))[..., None]
    return (col * (1 - haze) + band * haze).astype(np.float32)


def image():
    if "shore_sky" in bpy.data.images:
        return bpy.data.images["shore_sky"]
    path = os.path.join(shore.ROOT, "renders", "cache", "grey_sky.npy")
    if os.path.exists(path) and os.path.getmtime(path) > os.path.getmtime(os.path.abspath(__file__)):
        col = np.load(path)
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        col = paint().astype(np.float16)
        np.save(path, col)
    im = bpy.data.images.new("shore_sky", sky.W, sky.H, alpha=False, float_buffer=True)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(np.concatenate([col, np.ones((*col.shape[:2], 1), col.dtype)], -1).astype(np.float32).ravel())
    im.update()
    return im


def light(scene):
    ob = shore_light(scene)                                         # its world, with this sky in it
    ld = ob.data
    ld.energy, ld.color, ld.angle, ld.specular_factor = 1.15, (0.90, 0.95, 1.0), math.radians(70), 0.25
    ob.rotation_euler = Vector((-0.55, 0.75, 0.95)).to_track_quat("Z", "Y").to_euler()      # the brighter part of the sky, over the water
    return ob


shore_light = shore.light


def morning():
    shore.sky_image, shore.light = image, light
    sea.SUN = np.array((0.0, -0.6, -0.8))                           # below the world, behind us: no glitter


def cool():
    """Colours typed into the water and the froth for a sunset, turned to those of a grey day."""
    change = {(0.20, 0.19, 0.075): (0.050, 0.085, 0.080), (0.30, 0.200, 0.150): (0.095, 0.108, 0.120), (0.95, 0.88, 0.80): (0.84, 0.90, 0.92),
              (0.86, 0.84, 0.82): (0.82, 0.86, 0.88)}
    done = 0
    for n in bpy.data.objects["sea"].active_material.node_tree.nodes:
        if n.type == "COMBXYZ":
            now = tuple(i.default_value for i in n.inputs)
            for a, b in change.items():
                if max(abs(p - q) for p, q in zip(now, a)) < 1e-4:
                    for i, v in zip(n.inputs, b):
                        i.default_value = v
                    done += 1
    assert done == len(change), f"sea.py's colours have changed: {done} of {len(change)} found"
