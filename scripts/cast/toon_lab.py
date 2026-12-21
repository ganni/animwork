"""Test frames from the film's own shots, for judging look changes before re-rendering anything.

Builds the set and cast as anim.py does, animates each named shot, runs its cloth up to the frame, and renders
that one frame. Never saves anim.blend.
    blender -b --factory-startup -P scripts/cast/toon_lab.py -- --frames 10:155,5:0.5 [--tag base] [--toon]
        [--res 1280x720] [--samples 32]
A frame number below 1 is a fraction of the shot. --toon applies toon.py's changes.
Writes renders/toon/<tag>/sXX_FFFF.png.
"""
import bpy, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
import anim, lib, cast, shots
import look as surface
import set as stage

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(k, d):
    return argv[argv.index(k) + 1] if k in argv else d


want = [(int(s), float(f)) for s, f in (p.split(":") for p in opt("--frames", "10:155").split(","))]
tag = opt("--tag", "base")
scene = lib.reset()
stage.build_set(fog=0.002)
if "--toon" in argv:
    import toon
    importlib.reload(toon)
    toon.install(cast)
c = cast.build_cast(xs=(0, 0, 0, 0))
surface.enrich_materials(list(bpy.data.objects))
shots.upd()
shots.stash_props(c)
shots.stash_faces(c)
stage.setup_render(scene, int(opt("--samples", "32")), tuple(int(v) for v in opt("--res", "1280x720").split("x")))
if "--toon" in argv:
    toon.apply(c, scene)
scene.render.fps = anim.FPS
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new("cam")
cd.clip_start, cd.clip_end = 0.03, 9000
cam = lib.link(bpy.data.objects.new("cam", cd))
scene.camera = cam
out = os.path.join(anim.ROOT, "renders", "toon", tag)
os.makedirs(out, exist_ok=True)
for shot, fr in want:
    t = time.time()
    stage.set_time((shot - 1) / 11)
    n = anim.animate(shot, c, cam)
    f = int(fr) if fr >= 1 else max(1, round(fr * n))
    anim.add_cloth(c, n)
    for k in range(1, f + 1):
        scene.frame_set(k)
    if "--toon" in argv:
        toon.per_frame(c, scene)
    scene.render.filepath = os.path.join(out, f"s{shot:02d}_{f:04d}.png")
    t2 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"FRAME {shot}:{f} of {n}  set up {t2 - t:.0f} s, render {time.time() - t2:.1f} s", flush=True)
