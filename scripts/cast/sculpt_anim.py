"""Shot 10 animated with the redesigned Andromache (andromache_redesign.blend) in place of the old one.

Builds the set and cast as anim.py does, swaps her in, and runs the shot's own animation. Her face is driven
from the same calls the old one was (anim.act): the named expression becomes her shape keys, eased from frame to
frame, with blinks; her eyes turn to what she looks at, and her upper lids follow them down.
    blender -b --factory-startup -P scripts/cast/sculpt_anim.py -- [--bust file.blend] [--res 1920x1080]
        [--samples 32] [--range 1,168] [--step 1] [--out redesign/shot10] [--save file.blend]
"""
import bpy, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import anim, lib, cast, shots, face
import look as surface
import set as stage
import sculpt as S
import sculpt_shot as SS

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(k, d):
    return argv[argv.index(k) + 1] if k in argv else d


SHOT = 10
scene = lib.reset()
stage.build_set(fog=0.002)
c = cast.build_cast(xs=(0, 0, 0, 0))
surface.enrich_materials(list(bpy.data.objects))
shots.upd()
shots.stash_props(c)
shots.stash_faces(c)
a = c["andromache"]
new = SS.install(a["rig"], opt("--bust", os.path.join(anim.ROOT, "andromache_redesign.blend")))
bust = new["andx_bust"]
a["cloth"] = []                      # her old chiton is hidden; the new veil and dress ride on the rig
a["cheek_at"] = lambda: SS.face_point(a["rig"], -6.4, -1.8, -9.0)    # where his hand meets her face in the caress
stage.setup_render(scene, int(opt("--samples", "32")), tuple(int(v) for v in opt("--res", "1920x1080").split("x")))
scene.render.fps = anim.FPS
scene.render.image_settings.file_format = "PNG"
cd = bpy.data.cameras.new("cam")
cd.clip_start, cd.clip_end = 0.03, 9000
cam = lib.link(bpy.data.objects.new("cam", cd))
scene.camera = cam

# ---- her face, driven by the shot's act() calls
state = {}
EASE = 0.22                          # how much of the way to the new expression each frame goes


def drive(f, name, k, at, seed, over):
    e = dict(face.EXPR[name])
    up, lo, tilt = e.pop("lids", (0.0, 0.0, 0.0))
    want = dict(S.NEUTRAL)
    want["smile"] = (e.get("smile", 0.0) * 0.7 - e.get("frown", 0.0) * 0.8) * k
    want["brow_in"] = min(1.0, (e.get("brow_sad", 0.0) * 0.8 + e.get("brow_angry", 0.0) * 0.2) * k)
    want["brow_up"] = (e.get("brow_up", 0.0) + 0.2 * e.get("brow_sad", 0.0)) * k
    want["part"] = min(0.16,0.15 * e.get("smile", 0.0) * k + 0.9 * e.get("jaw", 0.0) * k + 0.02)
    want["up"] = 1.0 - 0.8 * up * k
    want["lo"] = 1.0 - 0.7 * lo * k
    want["droop"] = max(0.0, -tilt / 16.0 * 0.22 * k)
    pitch = 0.0
    if at is not None:
        pitch = SS.aim_eyes(a["rig"], new, at)
    want["up"] -= 0.35 * min(1.0, max(0.0, pitch / 22.0))        # the lids follow the eyes down
    cur = state.setdefault("E", dict(want))
    for key, v in want.items():
        cur[key] += (v - cur[key]) * EASE
    E = dict(cur, close=anim.blink(f, seed))
    S.set_face(bust, E)
    for kb in bust.data.shape_keys.key_blocks[1:]:
        kb.keyframe_insert("value", frame=f)
    for s in "LR":
        new["andx_eye" + s].keyframe_insert("rotation_euler", frame=f)


_act = anim.act


def cup(f):
    """In the caress, turn Hector's palm to her face (reach() sets where the wrist goes, not the hand's roll)."""
    from mathutils import Matrix, Vector
    rig = c["hector"]["rig"]
    pb = rig.pose.bones["L_hand"]
    M = rig.matrix_world @ pb.matrix
    wrist = M.translation
    face = SS.face_point(a["rig"], 0, -4.0, -3.0)
    if (wrist - face).length > 0.22:
        return
    axis = M.to_3x3() @ Vector((0, 1, 0))
    palm = M.to_3x3() @ Vector(PALM)
    want = face - wrist
    want -= axis * want.dot(axis)
    palm -= axis * palm.dot(axis)
    ang = palm.angle(want, 0.0)
    if palm.cross(want).dot(axis) < 0:
        ang = -ang
    R = Matrix.Rotation(ang, 4, (rig.matrix_world.inverted().to_3x3() @ axis).normalized())
    h = pb.matrix.translation.copy()
    pb.matrix = Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ pb.matrix
    shots.upd()
    if "--debug" in argv and f % 6 == 0:
        print("HAND", f, "wrist to cheek", round((wrist - a["cheek_at"]()).length, 3), "turned", round(math.degrees(ang)),
              flush=True)


PALM = tuple(float(v) for v in opt("--palm", "-1,0,0").split(","))


def act(ch, f, name="neutral", k=1.0, at=None, seed=0, **over):
    _act(ch, f, name, k, at, seed, **over)
    if ch is a:
        drive(f, name, k, at, seed, over)
    if ch is c["hector"]:
        cup(f)


anim.act = act
t = time.time()
stage.set_time((SHOT - 1) / 11)
n = anim.animate(SHOT, c, cam)
print(f"ANIMATED {n} frames in {time.time() - t:.0f} s", flush=True)
t = time.time()
anim.add_cloth(c, n)
for f in range(1, n + 1):
    scene.frame_set(f)
print(f"CLOTH {time.time() - t:.0f} s", flush=True)
if "--save" in argv:
    bpy.ops.wm.save_as_mainfile(filepath=opt("--save", ""))
if "--no-render" not in argv:
    out = os.path.join(anim.ROOT, "renders", opt("--out", "redesign/shot10"))
    os.makedirs(out, exist_ok=True)
    scene.render.filepath = os.path.join(out, "")
    scene.frame_start, scene.frame_end = (int(v) for v in opt("--range", f"1,{n}").split(","))
    scene.frame_step = int(opt("--step", "1"))
    t = time.time()
    bpy.ops.render.render(animation=True)
    print(f"RENDERED in {time.time() - t:.0f} s", flush=True)
