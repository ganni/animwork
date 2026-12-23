"""Hector's helmet, made on his own skull (sculpt_hector.py, same units): a shell of beaten bronze a finger clear of his
hair, arched over the brows with a short nose guard, cheek pieces that leave his mouth free, a notch at the ear, a
flared neck, every edge rolled; and along the top a crest of dyed horsehair that ends in a long tail. The helmet that
frightened the boy.

    blender -b --factory-startup -P scripts/cast/sculpt_helmet.py -- [--save hector_helmet.blend] [--on hector_laugh.blend]
--on: portraits with it on his head, in renders/redesign/helm_<view>.png.
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import sculpt as S
import sculpt_dress as D
import sculpt_hector as SH
from sculpt import ellipsoid, smin, sstep

MID, RAD = (0, 1.1, 3.4), (8.7, 10.6, 9.6)      # the dome
FIN = 1.0                                       # how far the crest's holder stands off it
HEM = [(-12, -8.6), (-8.6, -9.4), (-6.2, -11.2), (-3.4, -10.6), (-1.2, -8.2), (0.5, -4.8), (2.0, -4.5), (3.6, -7.3), (6, -9.2), (14, -10)]


def smax(a, b, k):
    return -smin(-a, -b, k)


def field(P):
    Q = P.astype(np.float32).copy()
    Q[:, 0] = np.abs(Q[:, 0])
    x, y, z = Q.T
    b = smin(ellipsoid(Q, MID, RAD), ellipsoid(Q, (0, 0.3, -4.5), (8.5, 10.3, 11.0)), 3.0)
    b = b - 1.7 * sstep(-3.5, -9.5, z) * sstep(2.5, 7.0, y)                           # the neck flares out
    b = b + 0.7 * sstep(-6.0, -11.0, z) * sstep(0.0, -3.0, y)                         # and the cheek pieces close in
    # what is cut away: the face, and everything under the hem
    top = 2.35 + 1.15 * np.exp(-((x - 3.1) / 1.8) ** 2)
    side = np.interp(z, [-14, -10.5, -7.5, -4.5, -1.5, 1, 4], [5.4, 4.9, 4.6, 5.0, 5.7, 5.9, 5.5])
    face = smax(z - top, (x - side) * 0.9, 1.2)
    nose = np.maximum(x - (0.5 + 0.22 * sstep(0.5, -1.7, z)), -1.75 - z)
    face = np.maximum(smax(face, -nose, 0.4), y + 1.5)
    ys, zs = np.array(HEM, float).T
    gone = smin(face, (z - np.interp(y, ys, zs)) * 0.8, 0.6)
    d = np.abs(b) - 0.21                                                             # (thinner, the mesh mixes up its two sides)
    # brows hammered up from inside, following the edge above the eyes
    lift = np.exp(-((gone - 1.0) / 0.3) ** 2) * sstep(1.0, 2.2, z) * sstep(-3.0, -5.5, y) * sstep(0.2, 1.0, x)
    d = d - 0.17 * lift
    d = d - 0.14 * np.exp(-(x / 0.45) ** 2) * sstep(1.5, 4.0, z)                      # and a ridge along the middle
    d = np.maximum(d, -gone)
    d = smin(d, np.sqrt(b * b + gone * gone) - 0.27, 0.12)                            # rolled edges
    fin = np.maximum(np.maximum(x - 0.42, b - FIN), np.maximum(-b, 7.2 - z + 0.9 * np.maximum(y, 0) * 0.9))
    return smin(d, fin, 0.3).astype(np.float32)


def shell(h=0.15):
    P, F = S.nets(field, (-10.5, -13, -12.5), (10.5, 15, 15.5), h)
    P = S.relax(field, P, F, h, 2)
    g = S.grad(field, P)
    n = (g / np.maximum(np.linalg.norm(g, axis=1), 1e-6)[:, None]).astype(np.float32)
    hollow = np.clip((0.55 - field(P + n * 0.55)) / 0.25, 0, 1)
    inside = np.einsum("ij,ij->i", n, P - np.array(MID)) < 0
    col = S.srgb("#bd8c49") * (1 - hollow[:, None]) + S.srgb("#4a2f17") * hollow[:, None]
    col[inside] = S.srgb("#2a190d")                                                   # the leather lining
    rough = 0.2 * hollow
    rough[inside] = 0.4
    m = SH.bronze_material()
    m.name = "hecx_helmbronze"
    return S.mesh("hecx_helmet", P, F, m, {"skin": np.concatenate([col, rough[:, None]], 1)})


def crest(count=11000, seed=3):
    """Horsehair set upright in the holder, trimmed to an arch, and falling in a tail behind."""
    rng = np.random.default_rng(seed)
    u = rng.random(count)
    a = np.radians(64 + 96 * u)                                                       # from above the brow to the back
    ry, rz = RAD[1] + FIN - 0.3, RAD[2] + FIN - 0.3
    root = np.stack([rng.uniform(-0.38, 0.38, count), MID[1] - ry * np.cos(a), MID[2] + rz * np.sin(a)], 1)
    n = np.stack([root[:, 0] * 0.16, -np.cos(a) / ry, np.sin(a) / rz], 1)
    n[:, 1:] /= np.linalg.norm(n[:, 1:], axis=1)[:, None]
    lock = np.floor(u * 70) + 70 * (root[:, 0] > 0)                                   # tufts: each leans its own way
    lean = rng.normal(0, 1, (140, 2))[lock.astype(int)]
    tail = sstep(0.55, 1.0, u)
    L = np.interp(u, [0, 0.12, 0.45, 0.62, 0.8, 1], [5.5, 8.0, 9.8, 11.5, 21, 40]) * (1 + 0.035 * lean[:, 0]) * rng.uniform(0.93, 1.03, count)
    K = 14
    Q = np.zeros((count, K, 3))
    Q[:, 0] = p = root
    for j in range(1, K):
        v = j / (K - 1)
        d = n + np.stack([0.05 * lean[:, 1], 0.26 * v + 0 * u, -0.05 * v + 0 * u], 1)  # stiff hair, blown back a little
        fall = tail * sstep(0.02, 0.42, v)
        d = d * (1 - fall)[:, None] + np.stack([0.06 * lean[:, 1] * v, 0.16 - 0.1 * v + 0 * u, -1 + 0 * u], 1) * fall[:, None]
        d = d + rng.normal(0, 0.05, (count, 3))
        d /= np.linalg.norm(d, axis=1)[:, None]
        p = p + d * (L / (K - 1))[:, None]
        Q[:, j] = p
    m = D.hair_material("hecx_horsehair", "#3d0306", "#a5151b", 0.6, 0.12)
    return D.curves("hecx_plume", Q, 0.00042, m, taper=0.5)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    ob = shell(float(opt("--h", "0.15")))
    crest()
    print("HELMET", len(ob.data.vertices), "verts", flush=True)
    if "--save" in argv:
        bpy.ops.wm.save_as_mainfile(filepath=opt("--save", ""))
    if "--on" in argv:
        from mathutils import Vector
        with bpy.data.libraries.load(opt("--on", ""), link=False) as (src, dst):
            dst.objects = [q for q in src.objects if q.startswith("hecx_") and "hair" not in q]
        for o in dst.objects:
            s.collection.objects.link(o)
        w = bpy.data.worlds.new("w")
        w.use_nodes = True
        bg = next(q for q in w.node_tree.nodes if q.type == "BACKGROUND")
        bg.inputs[0].default_value, bg.inputs[1].default_value = (0.42, 0.33, 0.28, 1), 0.6
        s.world = w
        at = Vector((0, -0.02, S.EYE_Z + 0.03))
        for loc, e, size, col in (((1.2, -1.2, 0.8), 26, 0.7, (1, 0.83, 0.68)), ((-1.1, 1.0, 0.6), 40, 0.5, (1, 0.66, 0.38)),
                                  ((-1.4, -1.0, 0.1), 6, 1.5, (0.7, 0.78, 1))):
            ld = bpy.data.lights.new("l", "AREA")
            ld.energy, ld.size, ld.color = e, size, col
            o = bpy.data.objects.new("l", ld)
            s.collection.objects.link(o)
            o.location, o.rotation_euler = at + Vector(loc), (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        s.render.engine, s.eevee.taa_render_samples, s.eevee.use_raytracing = "BLENDER_EEVEE", 16, True
        s.view_settings.view_transform, s.view_settings.look = "AgX", "AgX - Medium High Contrast"
        s.render.resolution_x, s.render.resolution_y = 520, 640
        cd = bpy.data.cameras.new("c")
        cd.lens = 70
        cam = bpy.data.objects.new("c", cd)
        s.collection.objects.link(cam)
        s.camera = cam
        for v, d in dict(front=(0.05, -1, 0.02), tq=(0.66, -0.75, 0.05), side=(1, -0.03, 0.02)).items():
            d = Vector(d).normalized()
            cam.location, cam.rotation_euler = at + d * 1.25, (-d).to_track_quat("-Z", "Y").to_euler()
            s.render.filepath = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                             "renders", "redesign", f"helm_{v}.png")
            bpy.ops.render.render(write_still=True)
    print("DONE", flush=True)
