"""Episode 1, scene 9: the grey version (the first gate). Plain shapes in the real yard, to judge the shots and the timing.

    scripts/iliad/gpu.sh blender -b --factory-startup -P scripts/iliad/briseis_grey.py -- [--shot 1,4] [--every 2] [--res 640x360] [--mid] [--out folder]
--mid: only the middle frame of each shot; --at 36.8,39.4: only those seconds. Shots, places and times are in briseis_cut.py; frames are the scene's own (1 = its first).
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles_move                       # (first: it sets up the sculpting kit)
import briseis_cut as cut
import shore, hut, hall

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
T0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

YAW, X0, Y0 = math.radians(-50), 60.0, -30.0                              # (the same place as in yard_still.py)
FWD, RIGHT = Vector((math.sin(YAW), math.cos(YAW), 0)), Vector((math.cos(YAW), -math.sin(YAW), 0))
high = lambda x, y: float(shore.sand_height(np.array([x]), np.array([y]))[0])


def on(f, r, z=0.0):
    p = Vector((X0, Y0, 0)) + FWD * f + RIGHT * r
    p.z = high(p.x, p.y) + z
    return p


def paint(o, c):
    o.color = (*c, 1)
    return o


def camera(name):
    c = cut.CAMERAS[name]
    cam = shore.camera(sc, *on(*c["at"]), c["lens"], on(*c["aim"]), c["focus"], c["fstop"])
    cam.data.dof.use_dof = False
    return cam


# ---------------------------------------------------------------- the yard, plain
near = on(7.0, 6.3)
X = (FWD * 0.82 + RIGHT * 0.572).normalized()
M = Matrix.Translation((near.x, near.y, near.z + 0.06)) @ Matrix((X, Vector((0, 0, 1)).cross(X), Vector((0, 0, 1)))).transposed().to_4x4()
H = hall.Hall(M, thick=0.25)
for o in H.objects:
    paint(o, {"beams": (0.42, 0.41, 0.39), "clay": (0.62, 0.56, 0.48), "inside": (0.05, 0.05, 0.05), "thatch": (0.50, 0.46, 0.36)}.get(o.name.split(".")[0], (0.5, 0.45, 0.4)))
G0, G1 = on(*cut.GATE[0]), on(*cut.GATE[1])
paint(hall.gate(G0.xy, G1.xy, high), (0.40, 0.38, 0.36))
d = (G1 - G0).xy.normalized()
corner = M @ Vector((0.4, hall.WIDE + 0.15, 0))
for pts, h, seed in (([tuple(G1.xy + d * 0.22), tuple(corner.xy)], 1.62, 12), ([tuple(G0.xy - d * 0.22), tuple(on(13.6, -5.2).xy), tuple(on(13.2, -8.5).xy)], 1.50, 5)):
    paint(hut.stakes(pts, np.random.default_rng(seed), height=h), (0.46, 0.43, 0.40))
s = on(16.6, -13.9)
paint(hall.black_ship(s.x, s.y, s.z, math.radians(60)), (0.10, 0.10, 0.10))
sill = hut.Heap()                                                        # the line in the gate: a log let into the sand
hut.tube(sill, G0 + Vector((0, 0, 0.0)), G1 + Vector((0, 0, 0.0)), 0.085, 0.08, np.random.default_rng(1), around=16, step=0.08, rough=0.02)
paint(sill.mesh("sill", hut.plain("sill", (0.2, 0.18, 0.16))), (0.36, 0.33, 0.30))
xs, ys = np.meshgrid(np.linspace(-90, 130, 260), np.linspace(-75, 0.6, 200), indexing="ij")
P = np.stack([xs, ys, shore.sand_height(xs.ravel(), ys.ravel()).reshape(xs.shape) - 0.01], -1).reshape(-1, 3)
i, j = np.meshgrid(np.arange(259), np.arange(199), indexing="ij")
paint(shore.obj("sand", P, np.stack([i * 200 + j, (i + 1) * 200 + j, (i + 1) * 200 + j + 1, i * 200 + j + 1], -1).reshape(-1, 4), None), (0.70, 0.64, 0.55))
paint(shore.obj("sea", [(-3000, 0, -0.03), (3000, 0, -0.03), (3000, 6000, -0.03), (-3000, 6000, -0.03)], [(0, 1, 2, 3)], None), (0.40, 0.50, 0.56))

# ---------------------------------------------------------------- the people
V, F = hut.lathe([(0.0, 0.0), (0.23, 0.02), (0.20, 0.5), (0.18, 0.95), (0.22, 1.38), (0.18, 1.50), (0.06, 1.55), (0.055, 1.60), (0.10, 1.68), (0.105, 1.76), (0.07, 1.86), (0.0, 1.89)], 24)


def figure(name, tall, color, staff=False):
    h = hut.Heap()
    h.add(V * np.array((0.62, 1, 1)) * tall / 1.89, F, np.zeros((len(V), 4)))
    if staff:
        hut.tube(h, (0.30, -0.26, 0), (0.30, -0.26, 1.55), 0.016, 0.02, np.random.default_rng(2), around=8, step=0.3, rough=0)
    for k in (-1, 1):                                                    # two feet, that go forward in turn
        W, E = hut.lathe([(0, 0), (1, 0.0), (0.8, 0.8), (0, 1)], 12)
        h.add(W * (0.13, 0.05, 0.07) + (0.12, 0.09 * k, 0), E, np.zeros((len(W), 4)))
    nose, E = hut.lathe([(0, -0.02), (0.02, 0), (0.0, 0.05)], 8)          # so that we see which way the head looks
    head = hut.Heap()
    head.add(np.stack([nose[:, 2] + 0.095, nose[:, 0], nose[:, 1]], 1) * (1, 1, 1.4), E, np.zeros((len(nose), 4)))
    o, n = h.mesh(name, None), head.mesh(name + "_nose", None)
    n.parent, n.location = o, (0, 0, 1.70 * tall / 1.89)
    return paint(o, color), paint(n, (0.85, 0.65, 0.5))


PEOPLE = {"hera": figure("hera", 1.70, (0.24, 0.18, 0.15), True), "herb": figure("herb", 1.62, (0.16, 0.20, 0.27), True),
          "bris": figure("bris", 1.60, (0.90, 0.86, 0.78)), "patr": figure("patr", 1.75, (0.62, 0.43, 0.16))}
him = achilles_move.Achilles()
at = on(*cut.HIM)
him.place(Matrix.Translation(at - Vector((0, 0, 0.015))) @ Matrix.Rotation(math.pi - YAW + math.radians(cut.FACING), 4, "Z"))
him.pose(t=3.0)
for n, o in him.by.items():
    paint(o, {"hair": (0.80, 0.62, 0.30), "cloak": (0.60, 0.08, 0.06), "tunic": (0.78, 0.76, 0.68)}.get(n, (0.80, 0.60, 0.48)))


def set_people(t):
    for who, (o, nose) in PEOPLE.items():
        f, r, turn, v = cut.where(who, t)
        o.hide_render = nose.hide_render = not cut.seen(who, t)
        back = cut.look(t) if who == "bris" else 0
        p = on(f, r, 0.018 * abs(math.sin(t * 5.2)) * min(v, 1))
        low = Matrix.Diagonal((1.5, 1.15, 0.5, 1)) if cut.sits(who, t) else Matrix.Identity(4)
        o.matrix_world = Matrix.Translation(p) @ Matrix.Rotation(math.pi / 2 - YAW - math.radians(turn + 22 * back), 4, "Z") @ low      # (her shoulders go a little with her head)
        nose.rotation_euler = (0, 0, math.radians(-90 * back))


# ---------------------------------------------------------------- render
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading
sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sh.shadow_intensity = "STUDIO", "OBJECT", True, True, 0.35
sh.background_type, sh.background_color = "VIEWPORT", (0.78, 0.81, 0.84)
sc.display.light_direction = (0.35, 0.55, 0.75)
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x, sc.render.resolution_y = (int(v) for v in opt("--res", "640x360").split("x"))
sc.render.image_settings.file_format = "PNG"
out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "briseis", "grey"))
os.makedirs(out, exist_ok=True)
want = [int(v) for v in opt("--shot", "1,2,3,4,5,6,7,8,9").split(",")]
print(f"BUILT {time.time() - T0:.1f} s", flush=True)
done = 0
for k, (name, a, b, c) in enumerate(cut.shots(), 1):
    if k not in want:
        continue
    camera(c)
    sc.camera.data.clip_end = 5000
    some = [round(float(v) * cut.FPS) + 1 for v in opt("--at", "").split(",") if v]
    for f in ([f for f in some if a <= f <= b] if some else [(a + b) // 2] if "--mid" in argv else [f for f in range(a, b + 1) if (f - 1) % int(opt("--every", "2")) == 0]):
        set_people(cut.time(f))
        sc.render.filepath = os.path.join(out, f"{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        done += 1
print(f"DONE {done} frames, {time.time() - T0:.1f} s", flush=True)
