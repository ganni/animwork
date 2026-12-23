"""Portraits of the redesigned Andromache, in a dusk light like the film's.
    blender -b --factory-startup -P scripts/cast/sculpt_lab.py -- [--tag v1] [--views front,tq,side] [--expr tender]
        [--clay] [--parts skin,hair,cloth] [--h 0.14] [--save file.blend] [--who andromache|hector|baby]
Writes renders/redesign/<tag>_<view>.png.
"""
import bpy, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Vector
import sculpt

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(k, d):
    return argv[argv.index(k) + 1] if k in argv else d


ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tag, views = opt("--tag", "lab"), opt("--views", "front,tq,side").split(",")
parts = opt("--parts", "skin").split(",")
E = sculpt.TENDER if opt("--expr", "tender") == "tender" else sculpt.NEUTRAL
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
t = time.time()
who = opt("--who", "andromache")
if who == "andromache":
    if "--first-face" not in argv:
        import sculpt_andromache
    if "--laugh" in argv:               # the same face, laughing: a model of its own, for the shots that need it
        import sculpt_laugh
        sculpt_laugh.open_up(float(opt("--laugh", "1")))
    skin = sculpt.bust(E, h=float(opt("--h", "0.14")))
    sculpt.eyes(gaze=(-60, -200, 25))
else:
    import importlib
    who = importlib.import_module("sculpt_" + who)
    if "--laugh" in argv:
        import sculpt_laugh
        sculpt_laugh.open_up(float(opt("--laugh", "1")))
    skin = who.build(parts, draft="--draft" in argv)
    parts = []
if "--laugh" in argv:
    sculpt_laugh.teeth()
print("SCULPT", len(skin.data.vertices), "verts", round(time.time() - t, 1), "s", flush=True)
if "hair" in parts or "cloth" in parts:
    import sculpt_dress
    if "hair" in parts:
        # brows, lashes and tears are grown on the neutral face and then ride on it as the keys move it
        if "--first-face" in argv:
            sculpt_dress.hair(E)
            sculpt_dress.brows_lashes(skin, sculpt.NEUTRAL)
        else:
            sculpt_andromache.dress_face(skin, sculpt.NEUTRAL)
        sculpt_dress.ride(skin, list(bpy.data.objects))
    if "--cloth-from" in argv:          # reuse the simulated cloth of an earlier build
        with bpy.data.libraries.load(opt("--cloth-from", ""), link=False) as (src, dst):
            keep = ("andx_veil",) if "--new-chiton" in argv else ("andx_veil", "andx_chiton", "andx_pin")
            dst.objects = [n for n in src.objects if n.startswith(keep)]
        for o in dst.objects:
            scene.collection.objects.link(o)
        if "--new-chiton" in argv:
            sculpt_dress.chiton(E)
    elif "cloth" in parts:
        sculpt_dress.cloth(E)
    print("DRESSED", round(time.time() - t, 1), "s", flush=True)
if skin.data.shape_keys:
    sculpt.set_face(skin, E)
if "--save" in argv:
    bpy.ops.wm.save_as_mainfile(filepath=opt("--save", ""))

if "--clay" in argv:
    m = bpy.data.materials.new("clay")
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (0.45, 0.42, 0.4, 1)
    b.inputs["Roughness"].default_value = 0.6
    skin.data.materials[0] = m

w = bpy.data.worlds.new("w")
w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value, bg.inputs[1].default_value = (0.1, 0.15, 0.3, 1), 0.7
scene.world = w
tgt = Vector((0, -0.04, sculpt.EYE_Z - 0.035))


def light(name, loc, power, size, col):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color = power, size, col
    ob = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(ob)
    ob.location = tgt + Vector(loc)
    ob.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()


light("key", (-1.1, -1.0, 0.75), 26, 0.5, (1.0, 0.78, 0.56))
light("rim", (1.0, 1.1, 0.7), 40, 0.4, (1.0, 0.66, 0.38))
light("fill", (1.3, -1.3, 0.1), 7, 1.5, (0.6, 0.72, 1.0))
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = int(opt("--samples", "24"))
scene.eevee.use_raytracing = True
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.resolution_x, scene.render.resolution_y = 640, 760
cd = bpy.data.cameras.new("cam")
cd.lens = 85
cam = bpy.data.objects.new("cam", cd)
scene.collection.objects.link(cam)
scene.camera = cam
V = {"front": (0, -1, 0.02), "tq": (-0.66, -0.76, 0.04), "side": (-1, -0.04, 0.02), "back": (-0.5, 0.85, 0.2),
     "torso": (-0.4, -0.92, 0.05), "torsoback": (-0.6, 0.8, 0.1), "whole": (-0.5, -0.86, 0.1),
     "wholeside": (-1, 0, 0.1), "eye": (-0.35, -0.94, 0.02), "mouth": (-0.4, -0.9, 0.0), "bust": (-0.55, -0.83, 0.05)}
out = os.path.join(ROOT, "renders", "redesign")
os.makedirs(out, exist_ok=True)
for v in views:
    d, dist, at = Vector(V[v]).normalized(), 0.92, tgt.copy()
    if v == "eye":
        dist, at = 0.42, Vector((-0.01, -0.09, sculpt.EYE_Z))
    if v == "mouth":
        dist, at = 0.42, Vector((0, -0.1, sculpt.EYE_Z - 0.065))
    if v == "bust":
        dist, at = 1.75, tgt + Vector((0, 0.03, -0.13))
    if v.startswith("torso"):
        dist, at = 2.6, tgt + Vector((0, 0.03, -0.38))
    if v.startswith("whole"):               # the baby, head to foot
        dist, at = 2.2, Vector((0, 0, sculpt.EYE_Z * 0.6))
    cam.location = at + d * dist
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out, f"{tag}_{v}.png")
    bpy.ops.render.render(write_still=True)
if "--faces" in argv:           # an expression sheet: each key, and the film's two moods, close on the face
    N = sculpt.NEUTRAL
    sheet = [("neutral", {}), ("blink", dict(close=1.0)), ("half", dict(close=0.5)), ("down", dict(up=0.55)),
             ("wide", dict(up=1.22, brow_up=1.0)), ("smile", dict(smile=1.0, lo=0.7)), ("plead", dict(smile=-0.5, brow_in=1.0, part=0.2, droop=0.25)),
             ("tender", sculpt.TENDER), ("part", dict(part=0.5))]
    d = Vector((-0.3, -0.95, 0.03)).normalized()
    at = Vector((0, -0.08, sculpt.EYE_Z - 0.03))
    cam.location = at + d * 0.55
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    scene.render.resolution_x, scene.render.resolution_y = 420, 500
    for name, e in sheet:
        sculpt.set_face(skin, dict(N, **e))
        scene.render.filepath = os.path.join(out, f"{tag}_face_{name}.png")
        bpy.ops.render.render(write_still=True)
print("DONE", round(time.time() - t, 1), "s", flush=True)
