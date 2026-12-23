"""One picture of Episode 1, scene 9: Achilles by the porch of his hall, big and near, his back to us; the two heralds at the
gate of the yard, against the sea; his black ship on the left (the design: iliad/ACHILLES_HUT.md).

    blender -b --factory-startup -P scripts/iliad/yard_still.py -- [--res 960x540] [--samples 64] [--detail 0.7] [--thatch 1] [--her FRAME --at f,r] [--shapes] [--out still.png]
--shapes: grey figures in place of the heralds. Places are given as metres ahead of the camera and to the right of it.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles_move, briseis              # (first: they set up the sculpting kit)
import shore, sea, grey, hut, hall

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
two = lambda k, d: tuple(float(v) for v in opt(k, d).split(","))
START = time.time()
say = lambda s: print(f"{s} {time.time() - START:.1f} s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

YAW = math.radians(-50)
EYE = Vector((60.0, -30.0, 0.0))
high = lambda x, y: float(shore.sand_height(np.array([x]), np.array([y]))[0])
EYE.z = high(EYE.x, EYE.y) + float(opt("--eye", "0.98"))
FWD, RIGHT = Vector((math.sin(YAW), math.cos(YAW), 0)), Vector((math.cos(YAW), -math.sin(YAW), 0))
on = lambda f, r, z=0.0: Vector((EYE.x, EYE.y, 0)) + FWD * f + RIGHT * r + Vector((0, 0, z))
HIM = on(*two("--him", "3.15,-0.86"))
MEN = [on(12.2, -1.30), on(12.5, -0.10)]
GATE = on(13.0, -2.05), on(13.0, 0.75)
cam = shore.camera(sc, *EYE, 35.0, EYE + FWD * 10 + Vector((0, 0, float(opt("--tilt", "-0.28")))), float(opt("--focus", "3.6")), 5.6)

grey.morning()
shore.light(sc)
shore.screen_grid = hut.fan
detail, t = float(opt("--detail", "0.7")), float(opt("--t", "3.0"))
sea.Sea(cam, int(1500 * detail), int(900 * detail)).set(t)
grey.cool()
true = shore.polar
shore.polar = lambda c, az, d: true(c, az - 39, d)                      # the rest of the ships: seen through the gate
shore.camp(cam)
shore.polar = true
shore.bloom(sc)
# the cloud is thinner over the sea: what looks inland, and what is under the eaves, is darker
ld = bpy.data.lights.new("bright_cloud", "SUN")
ld.energy, ld.color, ld.angle = float(opt("--cloud", "2.0")), (0.95, 0.98, 1.0), math.radians(35)
lamp = bpy.data.objects.new("bright_cloud", ld)
sc.collection.objects.link(lamp)
lamp.rotation_euler = (FWD * 1.2 - RIGHT * 0.65 + Vector((0, 0, 0.75))).to_track_quat("Z", "Y").to_euler()
say("PLACE")

near = on(7.0, 6.3)
X = (FWD * 0.82 + RIGHT * 0.572).normalized()
M = Matrix.Translation((near.x, near.y, high(near.x, near.y) + 0.06)) @ Matrix((X, Vector((0, 0, 1)).cross(X), Vector((0, 0, 1)))).transposed().to_4x4()
hall.Hall(M, thick=float(opt("--thatch", "1.0")))
say("HALL")
door, step = M @ Vector((hall.PORCH, 3.5, 0)), M @ Vector((-0.6, 3.5, 0))
mid = (GATE[0] + GATE[1]) / 2
G = hut.Ground(cam, [(step.x, step.y, 2.6, 1.0), (HIM.x, HIM.y, 1.5, 0.8), (*on(7.0, 0.5).xy, 3.2, 0.8), (*mid.xy, 1.8, 1.0)],
               [[tuple(step.xy), tuple(mid.xy), tuple(on(20, -3.5).xy), tuple(on(34, -9).xy)], [tuple(HIM.xy), tuple(step.xy)]], int(2100 * detail), int(1500 * detail))
say("GROUND")
hall.gate(GATE[0].xy, GATE[1].xy, G.at)
corner = M @ Vector((0.4, hall.WIDE + 0.15, 0))
hut.stakes([tuple(GATE[1].xy + (GATE[1] - GATE[0]).xy.normalized() * 0.22), tuple(corner.xy)], height=1.62)
hut.stakes([tuple(GATE[0].xy - (GATE[1] - GATE[0]).xy.normalized() * 0.22), tuple(on(13.6, -5.2).xy), tuple(on(13.2, -8.5).xy)], np.random.default_rng(5), height=1.50)
s = on(*two("--ship", "16.6,-13.9"))                                     # (her bow to the sea, and clear of the gate)
hall.black_ship(s.x, s.y, high(s.x, s.y), math.radians(float(opt("--shipturn", "60"))))
hut.wrack(G, EYE.x - 75, EYE.x - 18)
hut.litter(G, [(step.x, step.y, 2.2), (*on(4.6, 0.8).xy, 1.8), (*on(3.4, -1.8).xy, 1.8)], 700)
hut.grass(G, [(*on(12.7, -2.9).xy, 0.8), (*on(12.8, -4.2).xy, 0.9), (*on(12.4, 1.15).xy, 0.7), (*on(5.0, -2.75).xy, 0.8)])
say("AROUND")


def shape(p, tall):
    V, F = hut.lathe([(0.0, 0.0), (0.24, 0.0), (0.21, 0.5), (0.19, 0.95), (0.23, 1.38), (0.19, 1.50), (0.06, 1.55), (0.055, 1.60), (0.10, 1.68), (0.105, 1.76), (0.07, 1.86), (0.0, 1.89)], 24)
    h = hut.Heap()
    h.add(V * (1, 0.62, 1), F, np.zeros((len(V), 4)))
    h.mesh("stand_in", bpy.data.materials.get("cloth") or hut.plain("cloth", (0.10, 0.085, 0.075)), Matrix.Translation((p.x, p.y, G.at(p.x, p.y))) @ Matrix.Rotation(-YAW, 4, "Z") @ Matrix.Scale(tall / 1.89, 4))


def stand(who, f, p, to):
    """A baked figure at its frame f, standing on p and looking toward `to`."""
    q = briseis.Woman(os.path.join(shore.ROOT, "renders", "cache", who + ".blend"))
    hip = Vector(q.d["hip"][q.frames.index(f)].tolist()) * q.size
    q.pose(f, Matrix.Translation((p.x, p.y, G.at(p.x, p.y))) @ Matrix.Rotation(math.atan2(to.y - p.y, to.x - p.x), 4, "Z") @ Matrix.Translation((-hip.x, -hip.y, 0)))


if "--shapes" in argv:
    for p in MEN:
        shape(p, 1.72)
else:
    stand("hera_stand", 84, MEN[0], HIM)
    stand("herb_stand", 84, MEN[1], on(4.0, 3.0))                        # (the younger can't look at him)
him = achilles_move.Achilles()
him.grey_day(cycles=True)
him.place(Matrix.Translation((HIM.x, HIM.y, G.at(HIM.x, HIM.y) - 0.015)) @ Matrix.Rotation(math.pi - YAW + math.radians(float(opt("--facing", "-32"))), 4, "Z"))
him.pose(t=t)
if "--her" in argv:
    stand("briseis_walk", int(opt("--her", "152")), on(*two("--at", "9.6,0.55")), mid)
say("PEOPLE")

shore.setup(sc, tuple(int(v) for v in opt("--res", "960x540").split("x")), int(opt("--samples", "64")), True)
sc.cycles.use_light_tree = False                                         # (a third faster with so few lamps, and the same picture)
sc.view_settings.exposure =float(opt("--exposure", "0.45"))
out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "hut", "yard.png"))
os.makedirs(os.path.dirname(out), exist_ok=True)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
say("RENDERED")
