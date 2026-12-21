"""Render test heads: blender -b -P scripts/cast/head_test.py"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib
importlib.reload(lib)
from lib import *

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
reset()
scene = bpy.context.scene

F = Face(R=0.12, skin="#e8b090", iris="#5a3d22")
parts = build_head("and_", F, {"skin": skin_mat("and_skin", "#e8b090")})
for s in "LR":
    set_lids(parts, s, 0.0, 0.0)


def studio():
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.055, 0.06, 1)
    scene.world = world
    for name, loc, power, size, col in (("key", (-0.9, -1.1, 0.9), 120, 0.8, (1, 0.92, 0.84)),
                                        ("fill", (1.1, -0.9, 0.2), 35, 1.2, (0.85, 0.9, 1)),
                                        ("rim", (0.6, 1.0, 0.8), 90, 0.5, (1, 0.95, 0.9))):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = power, size, col
        ob = link(bpy.data.objects.new(name, ld))
        ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()


studio()
cd = bpy.data.cameras.new("cam")
cd.lens = 85
cam = link(bpy.data.objects.new("cam", cd))
scene.camera = cam
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 32
scene.view_settings.view_transform = "AgX"
scene.render.resolution_x = scene.render.resolution_y = 800
out = os.path.join(ROOT, "renders", "cast")
os.makedirs(out, exist_ok=True)
for name, ang in (("front", 0), ("threeq", 35), ("side", 90)):
    a = math.radians(ang)
    d = 1.15
    cam.location = (math.sin(a) * d * -1, -math.cos(a) * d, 0.03)
    cam.rotation_euler = (Vector((0, 0, 0)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out, f"head_{name}.png")
    bpy.ops.render.render(write_still=True)
