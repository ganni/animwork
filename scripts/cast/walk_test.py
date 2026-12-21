"""Retarget the walk onto a character and render a short side-view clip.
    blender -b --factory-startup -P scripts/cast/walk_test.py -- andromache mocap/hector_walk.fbx
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, cast, mocap
for m in (lib, cast, mocap):
    importlib.reload(m)
from lib import *

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
argv = sys.argv[sys.argv.index("--") + 1:]
who, clip = argv[0], os.path.join(ROOT, argv[1])
scene = reset()
ch = getattr(cast, "make_" + who)(0.0)
rig = ch["rig"]
rig.location.y = 1.2
N = 48
speed = float(argv[argv.index("--speed") + 1]) if "--speed" in argv else 1.0
tag = argv[argv.index("--tag") + 1] if "--tag" in argv else "walk"
seg = tuple(float(v) for v in argv[argv.index("--seg") + 1].split(",")) if "--seg" in argv else None
mocap.apply(rig, clip, 1, N, speed=speed, seg=seg, loop=seg is None)

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = lin("#5a524b")
world.node_tree.nodes["Background"].inputs[1].default_value = 0.4
scene.world = world
blob("floor", (0, 0.6, -1.0), (8, 8, 1.0), principled("floor", "#8d8379", rough=0.9), 3, subsurf=0)
for name, loc, power, size in (("key", (-3.0, -1.5, 3.2), 700, 2.0), ("fill", (3.0, -2.0, 1.5), 200, 3.0),
                               ("rim", (1.0, 3.0, 2.6), 400, 1.5)):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size = power, size
    ob = link(bpy.data.objects.new(name, ld))
    ob.location = loc
    ob.rotation_euler = (Vector((0, 0, 1)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
cd = bpy.data.cameras.new("cam")
cd.lens = 35
cam = link(bpy.data.objects.new("cam", cd))
scene.camera = cam
# the camera tracks the hips from the side, smoothed
track = []
for f in range(1, N + 1):
    scene.frame_set(f)
    track.append((rig.matrix_world @ rig.pose.bones["pelvis"].head).y)
for f in range(1, N + 1):
    lo, hi = max(0, f - 7), min(N, f + 6)
    y = sum(track[lo:hi]) / (hi - lo)
    if seg:          # acting clips: a three-quarter front view
        cam.location = (-2.6, y - 3.6, 1.35)
        cam.rotation_euler = (Vector((0, y, 1.05)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    else:
        cam.location = (-5.2, y - 0.5, 1.0)
        cam.rotation_euler = (Vector((0, y - 0.5, 0.85)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
scene.frame_set(1)
# live cloth last, so the camera pass above does not have to step the simulation
for garment_ob, pin, colliders in ch.get("cloth", []):
    live_cloth(garment_ob, pin, colliders, 1, N)
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 16
scene.view_settings.view_transform = "AgX"
scene.render.resolution_x, scene.render.resolution_y = 960, 540
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, N
out = os.path.join(ROOT, "renders", "cast", tag, who + "_")
os.makedirs(os.path.dirname(out), exist_ok=True)
scene.render.filepath = out
bpy.ops.render.render(animation=True)
