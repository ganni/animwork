"""Render one character: full body front and three-quarter, and a portrait.
    blender -b --factory-startup -P scripts/cast/solo.py -- andromache [--samples N]
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, cast
importlib.reload(lib)
importlib.reload(cast)
from lib import *

argv = sys.argv[sys.argv.index("--") + 1:]
who = argv[0]
samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 48
scene = reset()
ch = getattr(cast, "make_" + who)(0.0)

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = lin("#5a524b")
world.node_tree.nodes["Background"].inputs[1].default_value = 0.4
scene.world = world
floor = blob("floor", (0, 0.6, -1.0), (8, 8, 1.0), principled("floor", "#8d8379", rough=0.9), 3, subsurf=0)
for name, loc, power, size, col in (("key", (-2.2, -2.8, 3.2), 520, 2.0, (1, 0.9, 0.78)),
                                    ("fill", (2.8, -2.4, 1.3), 140, 3.0, (0.75, 0.82, 1)),
                                    ("rim", (1.2, 2.8, 2.6), 420, 1.5, (1, 0.93, 0.85))):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color = power, size, col
    ob = link(bpy.data.objects.new(name, ld))
    ob.location = loc
    ob.rotation_euler = (Vector((0, 0, 1)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
cd = bpy.data.cameras.new("cam")
cam = link(bpy.data.objects.new("cam", cd))
scene.camera = cam
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = samples
scene.eevee.use_raytracing = True
scene.view_settings.view_transform = "AgX"
scene.render.resolution_x, scene.render.resolution_y = 720, 1080
out = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "renders", "cast")
rig = ch["rig"]
hc, R = ch["head_c"], ch["F"].R
top = hc + 1.3 * R
shots = []
for ang in (0, 35, 120):
    a = math.radians(ang)
    shots.append((f"{who}_body_{ang:03d}", 50, (math.sin(a) * -3.6, -math.cos(a) * 3.6, top * 0.55), (0, 0, top * 0.5)))
for ang in (0, 30, 75):
    a = math.radians(ang)
    d = 1.45
    shots.append((f"{who}_face_{ang:03d}", 85, (math.sin(a) * -d, -math.cos(a) * d, hc - 0.1 * R), (0, 0, hc - 0.25 * R)))
for name, lens, loc, aim in shots:
    cd.lens = lens
    cam.location = loc
    cam.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)
