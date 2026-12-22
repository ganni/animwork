"""Episode 1, scene 4, shot 4, in the realistic look: close on the ribbons of the staff. They stir; then the wind drops.

    blender -b --factory-startup -P scripts/iliad/ribbon_shot.py -- --bake            # how they move, into renders/cache/ribbons.npz
    blender -b --factory-startup -P scripts/iliad/ribbon_shot.py -- [--frame 540 | --frames 528:647] [--every 1] [--part 0/2]
        [--res 1920x1080] [--samples 32] [--detail 0.6] [--out still.png | folder]
Frames go on from shot 3 (shore_shot.py --shot pray): the staff stands where he set it, and the sea is the same sea.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import chryses_real as C
import cut
import ribbon_sim as R
import shore
from sculpt import sstep

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
CACHE = opt("--cache", os.path.join(shore.ROOT, "renders", "cache", "ribbons.npz"))
_, FIRST, LAST = cut.shot("ribbons")                # the wind they are in is chryses_real.breeze: it stirs, fails, and is gone
FOOT = Vector((0.60, -0.02, -0.11))                # where the staff stands in the shot's world (as shot 3 leaves it)
N, K = 88, 5                                       # points along a ribbon and across it, as drawn
THREADS = 30                                       # loose at its end


def staff_matrix():
    lean = Vector((0.055, 0.035, 1)).normalized()
    return Matrix.Translation(FOOT) @ Vector((0, 0, 1)).rotation_difference(lean).to_matrix().to_4x4()


def bake():
    M = np.array(staff_matrix())
    out = {}
    for s, X in enumerate(R.pair(lambda f: M, tuple(C.WIND), lambda f: C.breeze(f, "pray"), range(FIRST, LAST + 1))):
        v = np.linalg.norm(np.diff(X[:, :, -1].mean(1), axis=0), axis=1) * 24
        print(f"RIBBON {s}: tip, m/s, each second", [round(float(v[i:i + 24].mean()), 3) for i in range(0, len(v), 24)], flush=True)
        # finer, and slightly hollow across, as woven stuff is
        q = np.linspace(0, R.N - 1, N)
        i = np.clip(q.astype(int), 0, R.N - 2)
        u = (q - i)[None, None, :, None]
        a, b, c, d = (X[:, :, np.clip(i + k, 0, R.N - 1)] for k in (-1, 0, 1, 2))
        Y = b + 0.5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a)))
        w = np.linspace(0, 1, K)[None, None, :, None]
        Z = Y[:, 0][:, :, None] * (1 - w) + Y[:, 1][:, :, None] * w
        n = np.cross(np.gradient(Y.mean(1), axis=1), Y[:, 1] - Y[:, 0])
        n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
        # (outward is away from the staff, as it hangs at the end)
        away = Y[-1].mean(0) - M[:3, 3]
        away -= np.outer(away @ M[:3, 2], M[:3, 2])
        n *= np.sign((n[-1, 10:-10] * away[10:-10]).sum())
        Z += n[:, :, None] * 0.0016 * (1 - (2 * w - 1) ** 2)
        # long tied and long in the weather, it keeps a little of its waves, and its end curls
        r = np.linspace(0, R.LENGTHS[s], N)
        on = sstep(0.02, 0.09, r)
        keep = on * 0.0022 * (1 - np.cos(2 * math.pi * r / (0.088 - 0.012 * s) + 1.3 * s)) + 0.012 * np.clip((r - r[-1] + 0.06) / 0.06, 0, 1) ** 2
        skew = on * 0.0028 * np.sin(2 * math.pi * r / 0.137 + 2 * s)
        Z += n[:, :, None] * (keep[None, :, None, None] + skew[None, :, None, None] * (2 * w - 1))
        out[f"r{s}"] = Z.reshape(len(Z), -1, 3).astype(np.float32)
        # the end is not hemmed: its threads hang out
        rng = np.random.default_rng(40 + s)
        q = np.linspace(0.01, 0.99, THREADS)
        j = np.minimum((q * (K - 1)).astype(int), K - 2)
        u = (q * (K - 1) - j)[None, :, None]
        root = Z[:, -1, j] * (1 - u) + Z[:, -1, j + 1] * u
        unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
        t = unit(Z[:, -1] - Z[:, -5]).mean(1)[:, None]
        across = unit(Z[:, -1, -1] - Z[:, -1, 0])[:, None]
        go = unit(t + across * rng.normal(0, 0.16, (1, THREADS, 1)) + n[:, -1][:, None] * rng.normal(0, 0.16, (1, THREADS, 1)))
        ln = rng.uniform(0.006, 0.017, (1, THREADS, 1))
        F = []
        for v in (0.0, 0.5, 1.0):
            p = root + go * ln * v + np.array((0, 0, -0.35)) * ln * v * v
            F += [p - across * 0.0005, p + across * 0.0005]
        out[f"f{s}"] = np.stack(F, 2).reshape(len(Z), -1, 3).astype(np.float32)
    np.savez(CACHE, frames=np.arange(FIRST, LAST + 1), **out)


def mesh(name, V, F, mat):
    me = bpy.data.meshes.new(name)
    me.from_pydata(np.asarray(V).tolist(), [], F)
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def ribbon_mesh(name, P, mat):
    o = mesh(name, P, [(i * K + j, i * K + j + 1, (i + 1) * K + j + 1, (i + 1) * K + j) for i in range(N - 1) for j in range(K - 1)], mat)
    uv = o.data.attributes.new("cuv", "FLOAT_VECTOR", "POINT")
    uv.data.foreach_set("vector", np.array([(R.WIDTH * 100 * j / (K - 1), 60 + 40 * i / N, 0) for i in range(N) for j in range(K)], np.float32).ravel())
    so = o.modifiers.new("solidify", "SOLIDIFY")
    so.thickness, so.offset = 0.0006, 0.0
    ss = o.modifiers.new("ss", "SUBSURF")
    ss.levels = ss.render_levels = 2
    return o


def knot(mat):
    """The two of them wound round and tied off: a band round the staff, and a small hard knot downwind."""
    n, k = 60, 7
    V = []
    for i in range(n):
        a = 2 * math.pi * i / n
        for j in range(k):
            v = j / (k - 1) - 0.5
            r = 0.0168 + 0.0022 * math.cos(v * math.pi) + 0.0007 * math.sin(3 * a + 9 * v)
            V.append((r * math.cos(a), r * math.sin(a), R.TIE + v * 0.026 + 0.0015 * math.sin(2 * a)))
    band = mesh("band", V, [(i * k + j, (i + 1) % n * k + j, (i + 1) % n * k + j + 1, i * k + j + 1) for i in range(n) for j in range(k - 1)], mat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=1)
    b = bpy.context.object
    X = np.array([v.co for v in b.data.vertices])
    X = X * (1 + 0.10 * np.sin(5 * X[:, [2]] + 3 * X[:, [1]]) + 0.06 * np.sin(9 * X[:, [0]]))
    a = math.radians(225)
    X = X * (0.0080, 0.0125, 0.0135) + np.array((0.0190 * math.cos(a), 0.0190 * math.sin(a), R.TIE))
    b.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
    b.data.polygons.foreach_set("use_smooth", np.ones(len(b.data.polygons), bool))
    b.data.materials.append(mat)
    return [band, b]


def shot():
    T = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = 24
    d = np.load(CACHE)
    moves = {k: d[k] for k in ("r0", "r1", "f0", "f1")}
    known = [int(f) for f in d["frames"]]
    M = staff_matrix()
    objs = C.staff(near=True)
    red = bpy.data.objects["chrx_ribbon0"].data.materials[0]
    for o in list(objs):
        if "ribbon" in o.name:
            objs.remove(o)
            bpy.data.objects.remove(o)
    objs += knot(red)
    bpy.context.view_layer.update()
    for o in objs:
        o.matrix_world = M @ o.matrix_world
    rib = [ribbon_mesh(f"ribbon{s}", d[f"r{s}"][0], red) for s in range(2)]
    threads = [mesh(f"threads{s}", d[f"f{s}"][0], [(6 * i + a, 6 * i + a + 1, 6 * i + a + 3, 6 * i + a + 2) for i in range(THREADS) for a in (0, 2)], red)
               for s in range(2)]
    at = M @ Vector((0, 0, R.TIE))
    # low, looking up a little, so that they fly across the sun
    eye, aim = Vector((0.16, -2.42, 1.34)), Vector((0.535, at.y, 1.515))
    cam = shore.camera(sc, x=eye.x, y=eye.y, z=eye.z, lens=85, aim=aim, focus=(at - eye).length, fstop=2.0)
    if "--frames" in argv:
        a, b = (int(v) for v in opt("--frames", "").split(":"))
        frames = list(range(a, b + 1, int(opt("--every", "1"))))
    else:
        frames = [int(opt("--frame", "540"))]
    i, n = (int(v) for v in opt("--part", "0/1").split("/"))
    frames = frames[i::n]
    at_time = lambda f: cut.sea("ribbons", f)
    place = shore.Place(sc, cam, at_time(FIRST), at_time(LAST), float(opt("--detail", "0.6")))
    group = bpy.data.collections.new("staff")
    for o in objs + rib + threads:
        group.objects.link(o)
    # (the sun behind them comes through the cloth; the light from the land behind us is weak and wide)
    for name, off, watts, size, color in (("through", (-0.35, 1.9, 0.05), 190, 0.5, (1.0, 0.62, 0.34)), ("edge", (1.3, 1.5, 0.5), 70, 0.4, (1.0, 0.55, 0.25)),
                                          ("fill", (-1.2, -2.6, 1.0), 34, 2.0, (1.0, 0.86, 0.82))):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = watts, size, color
        ob = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(ob)
        ob.location = at + Vector(off)
        ob.rotation_euler = Vector(off).to_track_quat("Z", "Y").to_euler()
        ob.light_linking.receiver_collection = group
    shore.setup(sc, tuple(int(v) for v in opt("--res", "1280x720").split("x")), int(opt("--samples", "32")), "--pathtrace" in argv)
    print(f"BUILT {time.time() - T:.1f} s", flush=True)
    out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "shore", "still_ribbons.png"))
    os.makedirs(out if "--frames" in argv else os.path.dirname(out), exist_ok=True)
    for f in frames:
        T = time.time()
        for k, o in [(f"r{s}", o) for s, o in enumerate(rib)] + [(f"f{s}", o) for s, o in enumerate(threads)]:
            o.data.vertices.foreach_set("co", moves[k][known.index(f)].ravel())
            o.data.update()
        k = float(sstep(C.STILL - 20, LAST + 40, f))      # when all is still we go, very slowly, nearer
        cam.location = eye + (aim - eye) * 0.10 * k
        cam.data.dof.focus_distance = (at - cam.location).length
        place.set(at_time(f))
        U = time.time()
        sc.render.filepath = os.path.join(out, f"{f:04d}.png") if "--frames" in argv else out
        bpy.ops.render.render(write_still=True)
        print(f"FRAME {f}: set {U - T:.1f} s, rendered {time.time() - U:.1f} s", flush=True)


bake() if "--bake" in argv else shot()
