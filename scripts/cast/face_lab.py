"""Face lab: each character's head, front and three-quarter, in the film's materials and light, for
judging face work quickly.
    blender -b --factory-startup -P scripts/cast/face_lab.py -- [--who hector,andromache] [--expr smile] [--tag v2]
Writes renders/cast/facelab/<tag>_<who>.png (front and three-quarter side by side).
"""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, face, hand, cast, shots
import look as surface
for m in (lib, face, hand, cast, shots, surface):
    importlib.reload(m)
from lib import reset, link, lin
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
who = argv[argv.index("--who") + 1].split(",") if "--who" in argv else ["hector", "andromache", "nurse", "astyanax"]
expr = argv[argv.index("--expr") + 1] if "--expr" in argv else "neutral"
tag = argv[argv.index("--tag") + 1] if "--tag" in argv else "lab"

scene = reset()
c = cast.build_cast(xs=(-3, -1, 1, 3))
surface.enrich_materials(list(bpy.data.objects))
shots.upd()
shots.stash_props(c)
shots.stash_faces(c)
for ob in c["hector"]["helmet"]:
    ob.hide_render = True
# dusk: a warm low sun from one side, cool sky from above
world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = lin("#3b4a6b")
world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
scene.world = world
sun_d = bpy.data.lights.new("sun", "SUN")
sun_d.energy, sun_d.color, sun_d.angle = 4.0, (1.0, 0.72, 0.45), 0.03
sun = link(bpy.data.objects.new("sun", sun_d))
sun.rotation_euler = Vector((0.8, -0.5, 0.35)).to_track_quat("Z", "Y").to_euler()
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 32
scene.eevee.use_raytracing = True
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.resolution_x, scene.render.resolution_y = 720, 720
cd = bpy.data.cameras.new("cam")
cd.lens = 85
cam = link(bpy.data.objects.new("cam", cd))
scene.camera = cam
out = os.path.join(cast.ROOT, "renders", "cast", "facelab")
os.makedirs(out, exist_ok=True)
for name in who:
    ch = c[name]
    hc = shots.head_c(ch)
    R = ch["F"].R
    shots.expr(ch, expr)
    files = []
    for view, d in (("front", Vector((0, -1, 0.05))), ("tq", Vector((-0.62, -0.8, 0.08)))):
        cam.location = hc + d.normalized() * 1.05 * (R / 0.14)
        cam.rotation_euler = (hc - cam.location).to_track_quat("-Z", "Y").to_euler()
        shots.light_rig(cam.location, hc, 0.25 * (R / 0.14) ** 2)
        shots.gaze(ch, cam.location)
        f = os.path.join(out, f"_{tag}_{name}_{view}.png")
        scene.render.filepath = f
        bpy.ops.render.render(write_still=True)
        files.append(f)
    print("FACE", name, *files, flush=True)
