"""Episode 1, scene 4, in the realistic look. The shots, their lengths and their common clock are in cut.py.
--shot step (1): in the pose of his painted figure, he takes light, and sets out; the camera draws back with him.
--shot walk (2): Chryses walks away along the edge of the loud sea.
--shot pray (3): seen from behind, he sets the staff in the sand and lifts his hands to the sun over the water.
--shot alone (5): the same man, after the ribbons (ribbon_shot.py): small on the wide shore, no wind.

    blender -b --factory-startup -P scripts/iliad/shore_shot.py -- [--shot step|walk|pray|alone] [--man file.blend] [--frame 66 | --frames 58:160]
        [--every 1] [--part 0/2] [--res 1280x720] [--samples 32] [--detail 1.0] [--matte] [--pathtrace] [--out still.png | folder]
The man comes ready baked from chryses_real.py (renders/cache/chryses_walk.blend, chryses_pray.blend); the place is shore.py and sea.py.
--part i/n renders every n-th of the frames, so that n Blenders can share them (on one machine one alone is as fast).
--matte: only the man, on nothing: iliad/test/shore.sh makes the painted figure of it.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cut, player, shore

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
T = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 24
SHOT = opt("--shot", "walk")
STEP, WALK, ALONE, MATTE = SHOT == "step", SHOT == "walk", SHOT == "alone", "--matte" in argv
ALONG = STEP or WALK                    # he is walking along the water
ACT, FIRST, LAST = cut.shot(SHOT)

him = player.Man(opt("--man", os.path.join(shore.ROOT, "renders", "cache", f"chryses_{ACT}.blend")))
hips, heads = him.d["hip"], him.d["head"]
hip_x = lambda f: float(hips[him.frames.index(f)][0])
# where he is in the shot: in the first his standing place, in the second the middle of his way, is at x = 0
MID = {"step": FIRST, "walk": (FIRST + LAST) // 2}.get(SHOT, FIRST)
WHERE = Vector((0.0, -0.05, 0.0)) if ALONG else Vector((0.0, -0.30, 0.0))
PLACE = WHERE - Vector((hip_x(MID), float(hips[him.frames.index(MID)][1]), 0)) if ALONG else WHERE.copy()
if STEP:                                # his painted head is at (1130, 240) of 1920 x 1080 when the vase stops, and 0.24 m are 200 there
    SPAN, FAR, HALF = 1.30, 6.3, 36.0 / 50 / 2
    skull = heads[him.frames.index(FIRST)] @ np.array((0, -0.007, 1.618, 1))
    near = SPAN * 50 / 20.25
    c0 = Vector((float(skull[0]) + PLACE.x - (1130 - 960) / 1080 * SPAN, WHERE.y - near, float(skull[2]) - (540 - 240) / 1080 * SPAN))
    c1 = Vector((hip_x(LAST) + PLACE.x + 0.55, WHERE.y - FAR, 0.98))
    # the place is made for a camera that takes in all that the moving one will see
    cam = shore.camera(sc, x=c1.x, y=c1.y, z=c1.z, lens=38, aim=(c1.x, 0.0, c1.z), focus=FAR, fstop=2.8)
elif WALK:
    cam = shore.camera(sc, x=-0.25, y=-8.3, z=0.86, lens=42, aim=(-0.25, 0.0, 1.06), focus=8.25, fstop=3.2)
elif ALONE:                             # to the right of the sun; on the left the way he has come, and the ships it leads from
    cam = shore.camera(sc, x=-2.7, y=-10.6, z=2.35, lens=35, aim=(-2.3, -0.3, 1.55), focus=10.7, fstop=5.6)
else:                                   # the sun stands between his head and his right hand
    cam = shore.camera(sc, x=-0.42, y=-6.0, z=1.02, lens=50, aim=(0.14, -0.3, 0.97), focus=5.7, fstop=3.2)

if "--frames" in argv:
    a, b = (int(v) for v in opt("--frames", "").split(":"))
    frames = list(range(a, b + 1, int(opt("--every", "1"))))
else:
    frames = [int(opt("--frame", str(MID)))]
at_time = lambda f: cut.sea(SHOT, f)
span = at_time(FIRST), at_time(LAST)    # the spray of every part and test must be the same spray
i, n = (int(v) for v in opt("--part", "0/1").split("/"))
frames = frames[i::n]

# ---------------------------------------------------------------- the trail he leaves

rng = np.random.default_rng(4)
steps = []                              # (frame it lands, heel x, y, heading, side), in the shot's own metres
for f, x, y, s, h in him.d["steps"]:
    side = "L" if s > 0 else "R"
    if not steps or steps[-1][4] != side:
        steps.append((f, x + PLACE.x, y + PLACE.y, h, side))
first = steps[0]
line = {s[4]: s[2] for s in reversed(steps)}
for k in range(1, 18):                  # and before that, back along the water the way he came
    side = first[4] if k % 2 == 0 else ("R" if first[4] == "L" else "L")
    y = line.get(side, PLACE.y) if ALONG else first[2] + (0.0 if side == first[4] else 0.17)
    steps.insert(0, (first[0] - 18.7 * k, first[1] - 0.435 * k + rng.normal(0, 0.02), y + rng.normal(0, 0.012) + 0.0012 * k * k, rng.normal(0, 0.05) + (0.13 if side == "L" else -0.13), side))
tips = him.d["tips"]
marks = []                              # (frame, x, y): wherever the staff's foot has stood
for f, p in zip(him.frames, tips):
    if p[2] < 0.002 and (not marks or abs(p[0] + PLACE.x - marks[-1][1]) > 0.3):
        marks.append((f, p[0] + PLACE.x, p[1] + PLACE.y))
f0, x0, y0 = marks[0]
for k in range(1, 9):
    marks.append((f0 - 37.4 * k, x0 - 0.87 * k + rng.normal(0, 0.04), y0 + rng.normal(0, 0.02)))


def trail(f):
    down = [s for s in steps if s[0] + 2.5 <= f]        # (the foot is flat by then, and hides its print)
    # (seen from far off they must stay longer, or nobody sees where he came from)
    return [(*s[1:], (len(down) - 1 - i) * (0.3 if ALONE else 1)) for i, s in enumerate(down)], [m[1:] for m in marks if m[0] <= f + 1]


# ---------------------------------------------------------------- the place, and the light on him

place = shore.Place(sc, cam, *span, float(opt("--detail", "1.0")))
G = place.sand
under = (np.abs(G.x) < (4.0 if ALONG else 2.6)) & (np.abs(G.y - WHERE.y) < 0.25)
fit = np.polyfit(G.x[under], G.z[under], 3)         # the beach along his path


def lamp(name, at, watts, size, color):
    """A soft light on him alone: it leaves no glint on the wet sand."""
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color, ld.specular_factor = watts, size, color, 0.25
    ob = bpy.data.objects.new(name, ld)
    sc.collection.objects.link(ob)
    ob.rotation_euler = Vector(at).to_track_quat("Z", "Y").to_euler()
    group = bpy.data.collections.get("man") or bpy.data.collections.new("man")
    for o in him.objs:
        if o.name not in group.objects:
            group.objects.link(o)
    ob.light_linking.receiver_collection = group
    return ob, Vector(at)


# the sun again, a little further round, so that it catches his edges as it would through all that glowing air,
# and the pale sky over the land behind us
if ALONG:
    lamps = [lamp("edge", (3.6, 2.0, 0.9), 900, 0.6, (1.0, 0.55, 0.25)), lamp("edge_back", (-2.4, 3.2, 1.8), 260, 1.0, (1.0, 0.60, 0.38)),
             lamp("fill", (2.2, -4.5, 1.8), 62, 3.5, (1.0, 0.86, 0.82))]
else:
    lamps = [lamp("edge", (2.6, 2.4, 0.9), 620, 0.6, (1.0, 0.55, 0.25)), lamp("edge_back", (-2.8, 1.9, 1.6), 300, 1.0, (1.0, 0.60, 0.38)),
             lamp("fill", (-2.0, -4.5, 2.2), 75, 3.5, (1.0, 0.86, 0.82))]
shore.setup(sc, tuple(int(v) for v in opt("--res", "1280x720").split("x")), int(opt("--samples", "32")), "--pathtrace" in argv)
if MATTE:
    sc.render.film_transparent = True
    sc.compositing_node_group = None
    sc.render.image_settings.color_mode = "RGBA"
print(f"BUILT {time.time() - T:.1f} s", flush=True)

out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "shore", f"still_{SHOT}.png"))
os.makedirs(out if "--frames" in argv else os.path.dirname(out), exist_ok=True)
near = cam.location.copy(), cam.data.dof.focus_distance
for f in frames:
    T = time.time()
    hx = hip_x(f) + PLACE.x
    if STEP:                            # we draw back as he goes, until there is all of him and the shore
        k = float(shore.sstep(FIRST + 44, LAST - 4, f))
        cam.data.lens = 50
        cam.location = c0.lerp(c1, k)
        cam.rotation_euler = (math.pi / 2, 0, 0)
        cam.data.dof.focus_distance = WHERE.y - cam.location.y
    if SHOT == "pray":                  # while he prays we come a little nearer, too slowly to notice
        k = float(shore.sstep(150, 480, f))
        cam.location = near[0].lerp(Vector((-0.38, -5.40, 1.04)), k)
        cam.rotation_euler = (Vector((0.14, -0.3, 0.97)).lerp(Vector((0.13, -0.3, 0.94)), k) - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.dof.focus_distance = near[1] - 0.60 * k
    him.pose(f, PLACE + Vector((0, 0, float(np.polyval(fit, hx)) - 0.010)))
    if not MATTE:
        place.set(at_time(f), *trail(f))
    else:
        for o in sc.objects:
            o.hide_render = o.type != "LIGHT" and o not in him.objs
    for ob, d in lamps:
        ob.location = Vector((hx + 0.1, WHERE.y, 1.15)) + d
    U = time.time()
    sc.render.filepath = os.path.join(out, f"{f:04d}.png") if "--frames" in argv else out
    bpy.ops.render.render(write_still=True)
    print(f"FRAME {f}: set {U - T:.1f} s, rendered {time.time() - U:.1f} s", flush=True)
