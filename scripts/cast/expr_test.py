"""Expression sheet: each character's face in each named expression, as a grid of close-ups.
    blender -b --factory-startup -P scripts/cast/expr_test.py -- [--who hector,andromache] [--expr smile,cry]
Writes renders/cast/expr/<who>_<expr>.png
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, cast, shots, face
for m in (lib, face, cast, shots):
    importlib.reload(m)
from lib import *
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
who = argv[argv.index("--who") + 1].split(",") if "--who" in argv else ["hector", "andromache", "nurse", "astyanax"]
names = argv[argv.index("--expr") + 1].split(",") if "--expr" in argv else \
    ["neutral", "smile", "laugh", "plead", "cry", "fear", "tender", "grave"]

scene = reset()
c = cast.build_cast(xs=(-3, -1, 1, 3))
shots.upd()
shots.stash_props(c)
shots.stash_faces(c)
for ob in c["hector"]["helmet"]:
    ob.hide_render = True
world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = lin("#6d6259")
world.node_tree.nodes["Background"].inputs[1].default_value = 0.5
scene.world = world
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 24
scene.view_settings.view_transform = "AgX"
scene.render.resolution_x, scene.render.resolution_y = 640, 640
cd = bpy.data.cameras.new("cam")
cd.lens = 85
cam = link(bpy.data.objects.new("cam", cd))
scene.camera = cam
out = os.path.join(cast.ROOT, "renders", "cast", "expr")
os.makedirs(out, exist_ok=True)
for name in who:
    ch = c[name]
    hc = shots.head_c(ch)
    R = ch["F"].R
    cam.location = hc + Vector((-0.35, -1.0, 0.05)) * (R / 0.14) * 1.15
    cam.rotation_euler = (hc - cam.location).to_track_quat("-Z", "Y").to_euler()
    shots.light_rig(cam.location, hc, 0.25 * (R / 0.14) ** 2)
    for e in names:
        shots.expr(ch, e)
        shots.gaze(ch, cam.location)
        scene.render.filepath = os.path.join(out, f"{name}_{e}.png")
        bpy.ops.render.render(write_still=True)
    print("DONE", name, flush=True)
