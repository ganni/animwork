"""Episode 1, scene 9, "Briseis": the real scene from any of its cameras (shots, places and times: briseis_cut.py).

    scripts/iliad/gpu.sh blender -b --factory-startup -P scripts/iliad/briseis_shot.py -- --shot 3 [--t 15.0] [--samples 40] [--detail 0.6]
        [--res 960x540] [--thatch 1] [--look hera=84,bris=150] [--out still.png]
One still for now: shot --shot at second --t of the scene (its middle, if not given). --look: another baked frame for somebody.
The place is yard_still.py's (iliad/ACHILLES_HUT.md), but built once for every camera. The people are baked by briseis.py and
men.py into renders/cache/<who>_<stand|walk|sit>.blend; Achilles is achilles_move.py's, unchanged.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles_move, briseis              # (first: they set up the sculpting kit)
import briseis_cut as cut
import shore, sea, grey, hut, hall, yard

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
START = time.time()
say = lambda s: print(f"{s} {time.time() - START:.1f} s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

name, first, last, camera = cut.shots()[int(opt("--shot", "1")) - 1]
t = float(opt("--t", str(cut.time((first + last) // 2))))
detail = float(opt("--detail", "0.6"))
want = dict(p.split("=") for p in opt("--look", "").split(",") if p)
YAW, X0, Y0, FWD, RIGHT = yard.YAW, yard.X0, yard.Y0, yard.FWD, yard.RIGHT
high = lambda x, y: float(shore.sand_height(np.array([x]), np.array([y]))[0])


def on(f, r, z=0.0):
    p = Vector((X0, Y0, 0)) + FWD * f + RIGHT * r
    p.z = high(p.x, p.y) + z
    return p


# ---------------------------------------------------------------- the camera, the morning, the sea
c = cut.CAMERAS[camera]
cam = shore.camera(sc, *on(*c["at"]), c["lens"], on(*c["aim"]), c["focus"], c["fstop"])
grey.morning()
shore.light(sc)
shore.screen_grid = hut.fan
water = sea.Sea(cam, int(1500 * detail), int(900 * detail))
water.set(t)
grey.cool()
true = shore.polar
shore.polar = lambda c_, az, d: true(c_, az - 39, d)                     # the rest of the ships: seen through the gate
shore.camp(cam)
shore.polar = true
shore.bloom(sc)
ld = bpy.data.lights.new("bright_cloud", "SUN")                          # the cloud is thinner over the sea
ld.energy, ld.color, ld.angle = float(opt("--cloud", "4.2")), (0.97, 0.985, 1.0), math.radians(28)
lamp = bpy.data.objects.new("bright_cloud", ld)
sc.collection.objects.link(lamp)
lamp.rotation_euler = (FWD * 1.2 - RIGHT * 0.65 + Vector((0, 0, 1.05))).to_track_quat("Z", "Y").to_euler()
say("PLACE")

# ---------------------------------------------------------------- the hall, the yard, the ship
near = on(7.0, 6.3)
X = (FWD * 0.82 + RIGHT * 0.572).normalized()
M = Matrix.Translation((near.x, near.y, near.z + 0.06)) @ Matrix((X, Vector((0, 0, 1)).cross(X), Vector((0, 0, 1)))).transposed().to_4x4()
hall.Hall(M, thick=float(opt("--thatch", "1.0")))
step, HIM = M @ Vector((-0.6, 3.5, 0)), on(*cut.HIM)
G0, G1 = on(*cut.GATE[0]), on(*cut.GATE[1])
mid = (G0 + G1) / 2
G = yard.Ground(cam, M, int(2100 * detail), int(1500 * detail))
ground = G.at
say("GROUND")
d = (G1 - G0).xy.normalized()
hall.gate(G0.xy, G1.xy, ground)
hall.sill(G0.xy + d * 0.12, G1.xy - d * 0.12, yard.slope)
corner = M @ Vector((0.4, hall.WIDE + 0.15, 0))
yard.fence([tuple(G1.xy + d * 0.22), tuple(corner.xy)], yard.slope, 12, 1.62)
yard.fence([tuple(G0.xy - d * 0.22), tuple(on(13.6, -5.2).xy), tuple(on(13.2, -8.5).xy)], yard.slope, 5, 1.52)
yard.household(M, ground)
yard.scatter(G, cam)
s = on(16.6, -13.9)
hall.black_ship(s.x, s.y, s.z, math.radians(60))
hut.wrack(G, X0 - 75, X0 - 18)
hut.litter(G, [(*(M @ Vector((-0.5, 6.0, 0))).xy, 1.5), (*on(6.2, -3.4).xy, 1.6), (*on(12.2, -2.9).xy, 1.3), (*on(12.0, 0.4).xy, 1.0)], 420)      # (it gathers where nobody walks)
hut.grass(G, [(*on(12.7, -2.9).xy, 0.8), (*on(12.8, -4.2).xy, 0.9), (*on(12.4, 0.45).xy, 0.7), (*on(12.6, -6.4).xy, 0.8)])
say("AROUND")


if camera == "porch":                                                    # the bright sand of the yard, on those who come out to it
    ad = bpy.data.lights.new("yard_light", "AREA")
    ad.shape, ad.size, ad.energy, ad.color = "DISK", 1.8, float(opt("--yard", "55")), (0.95, 0.97, 1.0)
    al = bpy.data.objects.new("yard_light", ad)
    sc.collection.objects.link(al)
    al.location = M @ Vector((-2.4, 4.9, 1.9))
    al.rotation_euler = (al.location - M @ Vector((-0.2, 3.5, 1.0))).to_track_quat("Z", "Y").to_euler()


# ---------------------------------------------------------------- the people
def baked(who):
    """(file, frame) for this moment."""
    k = cut.baked(who, round(t * cut.FPS) + 1)
    if k:
        return k[0], int(want.get(who, k[1]))
    v = cut.where(who, t)[3]
    if who == "bris":
        return "briseis_walk", int(want.get(who, min(200, max(60, round(112 + (t - cut.LOOK) * cut.FPS)))))      # (her head turns from frame 112)
    act = "sit" if cut.sits(who, t) else "walk" if v > 0.15 else "stand"
    return f"{who}_{act}", int(want.get(who, 120 if act == "sit" else 101 if (who, act) == ("herb", "walk") else 84))      # (the two don't walk in step)


def stand(who, q, k):
    """Puts one of them, at baked frame k, where he is at time t."""
    f, r, turn, v = cut.where(who, t)
    hip, p = Vector(q.d["hip"][q.frames.index(k)].tolist()) * q.size, on(f, r)
    exact = cut.baked(who, round(t * cut.FPS) + 1)
    if exact:                                                            # walking for many frames: his hips sway over a straight line
        hip.y = 0.0
    if "level" in q.d:                                                   # (made for this ground: every foot is at its height already)
        z = float(q.d["level"])
    elif exact:                                                          # the ground under him is taken smooth, or he would tremble
        a = np.arange(24) * 2.4
        z = float(G.heights(p.x + 0.09 * np.sqrt(a) * np.cos(a), p.y + 0.09 * np.sqrt(a) * np.sin(a)).mean()) - 0.006
    else:
        z = ground(p.x, p.y)
    q.pose(k, Matrix.Translation((p.x, p.y, z)) @ Matrix.Rotation(math.pi / 2 - YAW - math.radians(turn), 4, "Z") @ Matrix.Translation((-hip.x, -hip.y, 0)))
    if q.dressed() > 0.01:
        sys.exit(f"STOPPED: {who} stands {q.dressed():.2f} m outside the clothes. No picture made.")


people = {}
for who in cut.PATHS:
    f, r, turn, v = cut.where(who, t)
    x, far = cut.across(camera, f, r)
    if not cut.seen(who, t) or abs(x) > 1.0 + 0.8 / max(far, 0.1) * c["lens"] / 18:
        continue
    file, k = baked(who)
    q = people[who] = briseis.Woman(os.path.join(shore.ROOT, "renders", "cache", file + ".blend"))
    stand(who, q, k)
    print(f"   {who}: {file} {k}, {f:.2f} ahead, {r:.2f} right, {v:.2f} m/s, {far:.1f} m from the camera", flush=True)
if camera in ("yard", "over", "hands"):
    him = achilles_move.Achilles()
    him.grey_day(cycles=True)
    him.place(Matrix.Translation((HIM.x, HIM.y, ground(HIM.x, HIM.y) - 0.015)) @ Matrix.Rotation(math.pi - YAW + math.radians(cut.FACING), 4, "Z"))
    him.pose(t=t)
for who, q in people.items():
    if q.webbed() > 6:
        print(f"SKIN: {who} has a web of it, {q.webbed():.0f} cm long", flush=True)
say("PEOPLE, all inside their clothes")
if camera == "porch" and {"bris", "patr"} <= set(people):                # his hand and her arm
    bone = lambda q, b, k: q.rig.matrix_world @ q.rig.pose.bones[b].head.lerp(q.rig.pose.bones[b].tail, k)
    turned = Matrix.Rotation(-(math.pi / 2 - YAW - math.radians(cut.where("patr", t)[2])), 3, "Z")
    v = turned @ (bone(people["bris"], "L_upperarm", 0.5) - bone(people["patr"], "L_hand", 1.0))
    print(f"HAND: from his palm to the middle of her upper arm {v.x * 100:+.0f} cm ahead, {v.y * 100:+.0f} to his left, {v.z * 100:+.0f} up", flush=True)

shore.setup(sc, tuple(int(v) for v in opt("--res", "960x540").split("x")), int(opt("--samples", "40")), True)
sc.cycles.use_light_tree = False
sc.view_settings.exposure = 0.55 +c.get("open", 0.0)
out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "briseis", "stills", name + ".png"))
os.makedirs(os.path.dirname(out), exist_ok=True)
if "--frames" in argv:                                                   # a run of frames of the scene's clock: --out is their folder; pictures that exist are kept
    a, b = (int(v) for v in opt("--frames", "").split(":"))
    for who, q in people.items():                                        # only where everyone in the picture has his own steps, in one file
        files = {(cut.baked(who, n) or ("none",))[0] for n in range(a, b + 1)}
        assert files == {baked(who)[0]}, f"{who} has no steps yet for all of these frames: {files}"
    assert first <= a and b <= last and not {"yard", "over", "hands"} & {camera}, "one shot at a time, and Achilles doesn't move here yet"
    out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "briseis", "frames", name))
    os.makedirs(out, exist_ok=True)
    sc.render.use_persistent_data = True
    for n in range(a, b + 1):
        sc.render.filepath = os.path.join(out, f"{n:05d}.png")
        if os.path.exists(sc.render.filepath):
            continue
        t = cut.time(n)
        water.set(t)
        for who, q in people.items():
            stand(who, q, baked(who)[1])
        bpy.ops.render.render(write_still=True)
        say(f"FRAME {n} at {t:.3f}")
    say("RENDERED all")
    sys.exit(0)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
say(f"RENDERED {name} at {t:.2f}")
