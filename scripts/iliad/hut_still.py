"""One picture: the hut on a grey morning, and Achilles sitting by its door, from behind (Episode 1, scene 9; the second gate, a lit still).

    blender -b --factory-startup -P scripts/iliad/hut_still.py -- [--res 960x540] [--samples 64] [--eevee] [--nobody] [--detail 0.7] [--out still.png]
The camera looks along the beach, the sea on the right behind the hut, the ships far off on the left. He comes ready made from
achilles.py, only as a stand-in for his place and size; the two heralds are grey shapes.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles_move, briseis              # (first: they set up the sculpting kit)
import shore, sea, grey, hut

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
START = time.time()
say = lambda s: print(f"{s} {time.time() - START:.1f} s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------------------------------------------------------------- where everything is
YAW = math.radians(float(opt("--yaw", "-50")))                          # to the left of straight out to sea
EYE = Vector((60.0, -30.0, 0.0))
EYE.z = float(shore.sand_height(np.array([EYE.x]), np.array([EYE.y]))[0]) + float(opt("--eye", "1.25"))
FWD, RIGHT = Vector((math.sin(YAW), math.cos(YAW), 0)), Vector((math.cos(YAW), -math.sin(YAW), 0))
on = lambda f, r, z=0.0: Vector((EYE.x, EYE.y, 0)) + FWD * f + RIGHT * r + Vector((0, 0, z))          # f metres ahead, r to the right

aim = EYE + FWD * 10 + Vector((0, 0, float(opt("--tilt", "-0.10"))))
cam = shore.camera(sc, *EYE, float(opt("--lens", "35")), aim, float(opt("--focus", "4.2")), float(opt("--fstop", "4.0")))

grey.morning()
shore.light(sc)
shore.screen_grid = hut.fan
detail = float(opt("--detail", "0.7"))
water = sea.Sea(cam, int(1500 * detail), int(900 * detail))
water.set(float(opt("--t", "3.0")))
grey.cool()
true = shore.polar
shore.polar = lambda c, az, d: true(c, az - 53, d)                      # the spit with the ships, where this camera looks
shore.camp(cam)
shore.polar = true
shore.bloom(sc)
ld = bpy.data.lights.new("bright_cloud", "SUN")                         # the cloud is thinner over the sea, on the left: a wide soft light from there
ld.energy, ld.color, ld.angle = float(opt("--cloud", "1.3")), (0.93, 0.97, 1.0), math.radians(50)
lamp = bpy.data.objects.new("bright_cloud", ld)
sc.collection.objects.link(lamp)
lamp.rotation_euler = (FWD * 0.55 - RIGHT * 0.95 + Vector((0, 0, 0.75))).to_track_quat("Z", "Y").to_euler()
say("PLACE")

near_end, far_end = on(1.75, 2.95), on(8.80, 0.98)                     # the front wall, from beside the camera to its far corner
ax = (near_end - far_end).normalized()
ay = Vector((0, 0, 1)).cross(ax)
floor = float(shore.sand_height(np.array([far_end.x]), np.array([far_end.y]))[0]) + 0.02
M = Matrix.Translation((far_end.x, far_end.y, floor)) @ Matrix((ax, ay, Vector((0, 0, 1)))).transposed().to_4x4()
H = hut.Hut(M, thick=float(opt("--thatch", "1.0")))
say("HUT")

door = M @ Vector(((hut.DOOR[0] + hut.DOOR[1]) / 2, -0.9, 0))
HIM = on(*[float(v) for v in opt("--him", "4.9,0.05").split(",")])
MEN = [on(10.6, -2.15), on(11.2, -1.20)]
away = [on(12, -0.5), on(20, -4.5), on(34, -13), on(60, -30)]
G = hut.Ground(cam, [(door.x, door.y, 2.0, 1.0), (HIM.x, HIM.y, 1.3, 0.8), (*on(5.5, 0.0).xy, 1.8, 0.8), (*MEN[0].xy, 1.2, 0.6)],
               [[tuple(door.xy), tuple(on(8.5, -0.4).xy), *[tuple(p.xy) for p in away]], [tuple(HIM.xy), tuple(on(1.0, -1.6).xy)]],
               int(2100 * detail), int(1500 * detail))
say("GROUND")
corner = M @ Vector((-0.30, 0.10, 0))
hut.stakes([tuple(corner.xy), tuple(on(13.2, -0.10).xy)])                # it ends at the gate, where the two men came in
hut.wrack(G, EYE.x - 75, EYE.x - 18)
hut.litter(G, [(door.x, door.y, 1.8), (*on(4.6, 1.0).xy, 1.6), (*on(3.4, -1.2).xy, 1.8), (*on(7, -1.5).xy, 2.5)], 900)
hut.grass(G, [(*(M @ Vector((-0.55, -0.10, 0))).xy, 0.9), (*(M @ Vector((-0.2, -0.45, 0))).xy, 0.6), (*on(5.2, -3.35).xy, 0.9), (*on(5.6, -3.0).xy, 0.6),
              (*on(9.0, -5.6).xy, 1.1), (*on(9.8, -5.0).xy, 0.8), (*on(16, -9.5).xy, 1.2), (*on(17, -8.6).xy, 0.9)])
say("AROUND")


def shape(p, tall, turn=0.0):
    """A grey figure, only to show where someone will stand."""
    V, F = hut.lathe([(0.0, 0.0), (0.24, 0.0), (0.21, 0.5), (0.19, 0.95), (0.23, 1.38), (0.19, 1.50), (0.06, 1.55), (0.055, 1.60), (0.10, 1.68), (0.105, 1.76), (0.07, 1.86), (0.0, 1.89)], 24)
    h = hut.Heap()
    h.add(V * (1, 0.62, 1), F, np.zeros((len(V), 4)))
    return h.mesh("stand_in", bpy.data.materials.get("cloth") or hut.plain("cloth", (0.20, 0.17, 0.14)), Matrix.Translation((p.x, p.y, G.at(p.x, p.y))) @ Matrix.Rotation(turn - YAW, 4, "Z") @ Matrix.Scale(tall / 1.89, 4))


if "--nobody" not in argv:
    for p in MEN:
        shape(p, 1.72)
    him = achilles_move.Achilles()
    him.grey_day(cycles="--eevee" not in argv)
    facing = math.pi - YAW + math.radians(float(opt("--facing", "-8")))    # (he is made looking along -Y)
    him.place(Matrix.Translation((HIM.x, HIM.y, G.at(HIM.x, HIM.y) - 0.015)) @ Matrix.Rotation(facing, 4, "Z"))
    him.pose(t=float(opt("--t", "3.0")))
if "--her" in argv:                                                      # Briseis at that frame of her walk, on her way from the door to the two men
    her, f = briseis.Woman(os.path.join(shore.ROOT, "renders", "cache", "briseis_walk.blend")), int(opt("--her", "150"))
    p, to = on(*[float(v) for v in opt("--at", "8.4,-0.62").split(",")]), (MEN[0] + MEN[1]) / 2
    hip = Vector(her.d["hip"][her.frames.index(f)].tolist()) * briseis.SIZE
    her.pose(f, Matrix.Translation((p.x, p.y, G.at(p.x, p.y))) @ Matrix.Rotation(math.atan2(to.y - p.y, to.x - p.x), 4, "Z") @ Matrix.Translation((-hip.x, -hip.y, 0)))
say("PEOPLE")

shore.setup(sc, tuple(int(v) for v in opt("--res", "960x540").split("x")), int(opt("--samples", "64")), "--eevee" not in argv)
sc.view_settings.exposure = float(opt("--exposure", "0.55"))
out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "hut", "still.png"))
os.makedirs(os.path.dirname(out), exist_ok=True)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
say("RENDERED")
