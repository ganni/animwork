"""The film with the sculpted cast (sculpt.py, sculpt_hector.py, sculpt_baby.py), staged and acted in acting.py.

Builds the set and the old cast, puts the sculpted ones on their rigs, animates one shot and renders it.
    blender -b --factory-startup -P scripts/cast/real.py -- --shot 10 [--frames 60,170 | --range 1,216]
        [--res 960x540] [--samples 32] [--out real/shot10] [--no-cloth] [--no-life] [--pathtrace] [--save file.blend]
--frames poses and renders only those frames, without cloth: quick stills.
"""
import bpy, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim, cast, lib, shots
import look as surface
import set as stage
import sculpt_shot as SS
import acting
import city, life, sky

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SETTLE = 40                          # frames the cloth hangs in the first pose before the shot starts


def opt(k, d):
    return argv[argv.index(k) + 1] if k in argv else d


T0 = time.time()
shot_no = int(opt("--shot", "10"))
stills = [int(v) for v in opt("--frames", "").split(",") if v]
scene = lib.reset()
stage.build_set(fog=0.002)
stage.set_time((shot_no - 1) / 11)
if "--old-set" not in argv:
    sun = stage.sun_dir((shot_no - 1) / 11)
    sky.hang(tuple(sun), stage.ROOT)
    city.build(sun)
c = cast.build_cast(xs=(0, 0, 0, 0))
surface.enrich_materials(list(bpy.data.objects))
shots.upd()
shots.stash_props(c)
shots.stash_faces(c)
root = anim.ROOT
faces = getattr(acting.SHOTS[shot_no], "faces", {})         # (some shots need them laughing)
c["andromache"]["new"] = SS.install(c["andromache"]["rig"],
                                    os.path.join(root, opt("--her", faces.get("andromache", "andromache_sculpt.blend"))))
c["andromache"]["cloth"] = []
c["hector"]["new"] = SS.install_hector(c, os.path.join(root, faces.get("hector", "hector_sculpt_v2.blend")))
c["astyanax"]["new"] = SS.install_baby(c, os.path.join(root, "astyanax_sculpt_v2.blend"))
for m in bpy.data.materials:                     # the open sky in a wet eye turned brown irises blue
    if m.name[:5] in SS.JOINS and "eye" in m.name:
        b = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
        b.inputs["Coat Weight"].default_value, b.inputs["Specular IOR Level"].default_value = 0.14, 0.12
        for n in m.node_tree.nodes:              # and its white is never white: it sits in the shade of the lids
            if n.type == "VALTORGB":
                for el in n.color_ramp.elements:
                    if el.position > 0.47:
                        el.color = (*(v * k for v, k in zip(el.color[:3], (0.62, 0.5, 0.42))), 1)
print(f"CAST {time.time() - T0:.0f} s", flush=True)

res = tuple(int(v) for v in opt("--res", "960x540").split("x"))
samples = int(opt("--samples", "32"))
(stage.setup_cycles if "--pathtrace" in argv else stage.setup_render)(scene, samples, res)
if "--old-set" not in argv:
    city.bloom(scene)
scene.render.fps = anim.FPS
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new("cam")
cd.clip_start, cd.clip_end = 0.03, 9000
cam = lib.link(bpy.data.objects.new("cam", cd))
scene.camera = cam

shot =acting.SHOTS[shot_no]()
anim.clear_anim(c, cam)
shot.setup(c)
# posing needs the bones, not half a million skin points moved after every one of them
heavy = [m for o in bpy.data.objects if o.name[:5] in SS.JOINS or "_hand" in o.name for m in o.modifiers]
for m in heavy:
    m.show_viewport = False
cm, st = anim.Cam(cam, follow=1.0 if stills else 0.15), {}
for f in ([1] + [s for s in stills if s > 1] if stills else range(1, shot.n + 1)):
    scene.frame_set(f)
    shots.restore_props(c["hector"])
    anim.default_hands(c, f, False)
    shot.frame(c, f, (f - 1) / (shot.n - 1), cm, st)
    anim.key_all(c, cam, f)
    if f == 1:
        shots.light_rig(cam.location, cm.aim, 1.0)
        shot.lights()
print(f"ANIMATED {time.time() - T0:.0f} s", flush=True)

if "--no-life" not in argv and "--old-set" not in argv:
    scene.frame_set(1)
    life.build(shot_no, shot.n, sun, acting.SPOT, 1 - SETTLE)
    print(f"ALIVE {time.time() - T0:.0f} s", flush=True)
if not stills and "--no-cloth" not in argv:
    # the poses hold still before frame 1, so the cloth can fall and come to rest before it is seen
    scene.frame_set(1 - SETTLE)
    for k, ch in c.items():
        if ch["rig"].matrix_world.translation.z < -20:
            continue
        for g, pin, colliders in ch.get("cloth", []):
            # the bake sees what the viewport sees: cloth and bodies must be posed again, or it falls on the rest pose
            for m in [m for o in [g] + list(colliders) for m in o.modifiers if m.type in ("ARMATURE", "CORRECTIVE_SMOOTH")]:
                m.show_viewport = True
            lib.live_cloth(g, pin, colliders, 1 - SETTLE, shot.n, **ch.get("cloth_kw", {}))
    # baked, not just played: a render starts its own copy of the cloth, which unbaked swings for the first frames
    scene.frame_start, scene.frame_end = 1 - SETTLE, shot.n
    bpy.ops.ptcache.bake_all(bake=True)
    for g in [o for o in scene.objects if any(m.type == "CLOTH" for m in o.modifiers)]:
        lib.calm_cloth(g, shot.n, os.path.join(root, "renders", "real", "cloth", f"shot{shot_no:02d}_{g.name}.pc2"),
                       getattr(shot, "cut", None), sigma=2.5 if g.name == "astx_gown" else 1.5)
    print(f"CLOTH {time.time() - T0:.0f} s", flush=True)
if "--save" in argv:
    for im in bpy.data.images:                  # the painted sky lives in memory only: unpacked, it is saved blank
        if im.source == "GENERATED" and im.is_dirty:
            im.pack()
    bpy.ops.wm.save_as_mainfile(filepath=opt("--save", ""))

out = os.path.join(root, "renders", opt("--out", f"real/shot{shot_no:02d}"))
os.makedirs(out, exist_ok=True)
if stills:
    for f in stills:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(out, f"still_{f:04d}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print(f"STILL {f} {time.time() - t:.1f} s", flush=True)
elif "--no-render" not in argv:
    scene.render.filepath = os.path.join(out, "")
    scene.frame_start, scene.frame_end = (int(v) for v in opt("--range", f"1,{shot.n}").split(","))
    t = time.time()
    bpy.ops.render.render(animation=True)
    print(f"RENDERED in {time.time() - t:.0f} s", flush=True)
