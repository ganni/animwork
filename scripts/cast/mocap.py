"""Retarget Mixamo FBX clips onto the cast rigs.

The source pose is copied bone by bone in world space: each target bone takes its source bone's
rotation away from rest, after its rest direction is aligned to the source's (T-pose vs A-pose).
The hips travel is scaled by the ratio of hip heights.
"""
import bpy, math
from mathutils import Matrix, Vector, Quaternion

MAP = {"pelvis": "Hips", "spine": "Spine1", "chest": "Spine2", "neck": "Neck", "head": "Head"}
for s, side in (("L", "Left"), ("R", "Right")):
    MAP.update({f"{s}_clav": f"{side}Shoulder", f"{s}_upperarm": f"{side}Arm", f"{s}_forearm": f"{side}ForeArm",
                f"{s}_hand": f"{side}Hand", f"{s}_thigh": f"{side}UpLeg", f"{s}_shin": f"{side}Leg",
                f"{s}_foot": f"{side}Foot"})

# the joint each source bone points at, so rest directions come from joint positions rather than
# from bone axes (HumanIK exports leave every bone's axis pointing up)
CHILD = {"Hips": "Spine", "Spine1": "Spine2", "Spine2": "Neck", "Neck": "Head", "Head": "HeadTop_End"}
for side in ("Left", "Right"):
    CHILD.update({f"{side}Shoulder": f"{side}Arm", f"{side}Arm": f"{side}ForeArm", f"{side}ForeArm": f"{side}Hand",
                  f"{side}Hand": f"{side}HandMiddle1", f"{side}UpLeg": f"{side}Leg", f"{side}Leg": f"{side}Foot",
                  f"{side}Foot": f"{side}ToeBase"})

_cache = {}


def load(path, seg=None):
    """Import a clip once and sample its frames: {bone: [(world_matrix), ...]}, rest, fps.
    seg=(t0, t1) in seconds keeps only that part of a long take."""
    key = (path, seg)
    if key in _cache:
        return _cache[key]
    scene = bpy.context.scene
    keep_fps, keep_base = scene.render.fps, scene.render.fps_base
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    src_fps = scene.render.fps / scene.render.fps_base      # the importer sets the scene to the file's rate
    scene.render.fps, scene.render.fps_base = keep_fps, keep_base
    new = [o for o in bpy.data.objects if o not in before]
    arm = next(o for o in new if o.type == "ARMATURE")
    act = arm.animation_data.action
    f0, f1 = (int(round(x)) for x in act.frame_range)
    # Mixamo names bones "mixamorig:Hips", HumanIK exports use other prefixes: detect from the hips
    hips = next(b.name for b in arm.data.bones if b.name.endswith("Hips"))
    pre = hips[:-len("Hips")]
    names = {k: pre + v for k, v in MAP.items()}
    rest = {k: arm.matrix_world @ arm.data.bones[v].matrix_local for k, v in names.items()}
    rest_dir = {}
    mw = arm.matrix_world
    for k, v in MAP.items():
        b = arm.data.bones[pre + v]
        c = arm.data.bones.get(pre + CHILD.get(v, ""))
        if c is None and v.endswith("Hand"):
            c = arm.data.bones.get(pre + v.replace("Hand", "ForeArm"))
            d = (mw @ b.head_local) - (mw @ c.head_local) if c else None
        elif c is not None:
            d = (mw @ c.head_local) - (mw @ b.head_local)
        else:
            d = None
        rest_dir[k] = d.normalized() if d is not None and d.length > 1e-6 else Vector((0, 0, 1))
    frames = []
    old = scene.frame_current
    if seg:
        f0, f1 = max(f0, f0 + int(seg[0] * src_fps)), min(f1, f0 + int(seg[1] * src_fps))
    # sample at no more than 30 per second: enough for the film, and quick for 100 fps takes
    step = max(1, int(round(src_fps / 30)))
    for f in range(f0, f1 + 1, step):
        scene.frame_set(f)
        frames.append({k: arm.matrix_world @ arm.pose.bones[v].matrix for k, v in names.items()})
    scene.frame_set(old)
    acts = {o.animation_data.action for o in new if o.animation_data and o.animation_data.action}
    for o in new:
        bpy.data.objects.remove(o, do_unlink=True)
    for a in acts:
        bpy.data.actions.remove(a)
    clip = {"frames": frames, "rest": rest, "rest_dir": rest_dir, "fps": src_fps / step}
    _cache[key] = clip
    return clip


def sample(clip, t):
    """Source pose at source-frame time t (float), linear blend between frames, looping with travel."""
    fr = clip["frames"]
    n = len(fr) - 1
    cycle, u = divmod(t, n)
    i = int(u)
    f = u - i
    a, b = fr[i], fr[min(i + 1, n)]
    travel = fr[n]["pelvis"].translation - fr[0]["pelvis"].translation
    travel.z = 0
    out = {}
    for k in a:
        qa, qb = a[k].to_quaternion(), b[k].to_quaternion()
        q = qa.slerp(qb, f)
        p = a[k].translation.lerp(b[k].translation, f) + travel * cycle
        out[k] = Matrix.Translation(p) @ q.to_matrix().to_4x4()
    return out


def apply(rig, path, start, length, speed=1.0, fps=24.0, loop=True, blend_in=0, keep_root=True,
          only=None, root_offset=None, seg=None):
    """Key `length` frames of the clip onto rig from film frame `start`.
    only: restrict to these target bones (e.g. legs only, with hand-keyed arms layered on).
    seg: (t0, t1) seconds of a long take to use."""
    clip = load(path, seg)
    rest_t = {b.name: b.matrix_local.copy() for b in rig.data.bones}
    rw = rig.matrix_world.copy()
    rwi = rw.inverted()
    src_rest = clip["rest"]
    # direction alignment per bone: rotate the target's rest so it points like the source's rest
    align = {}
    for k in MAP:
        if k not in rest_t:
            continue
        dt = (rw.to_3x3() @ rest_t[k].to_3x3().col[1]).normalized()
        ds = clip["rest_dir"][k]
        align[k] = dt.rotation_difference(ds)
    src_h = src_rest["pelvis"].translation.z
    tgt_h = (rw @ rest_t["pelvis"].translation).z - rw.translation.z
    k_scale = tgt_h / src_h
    first = sample(clip, 0.0)["pelvis"].translation.copy()
    order = [b.name for b in rig.data.bones]          # parents come before children
    n_src = len(clip["frames"]) - 1
    for i in range(length):
        t = i * clip["fps"] / fps * speed
        if not loop:
            t = min(t, n_src)
        src = sample(clip, t)
        pose = {}
        for name in order:
            bone = rig.data.bones[name]
            pb = rig.pose.bones[name]
            if name not in align or (only and name not in only):
                continue
            rs0 = src_rest[name].to_quaternion()
            rs = src[name].to_quaternion()
            rt0 = (rw @ rest_t[name]).to_quaternion()
            world_q = rs @ rs0.inverted() @ align[name] @ rt0
            arm_q = rwi.to_quaternion() @ world_q
            if bone.parent and bone.parent.name in pose:
                P = pose[bone.parent.name]
            elif bone.parent:
                P = rig.pose.bones[bone.parent.name].matrix.copy()
            else:
                P = Matrix.Identity(4)
            base = (P @ rest_t[bone.parent.name].inverted() @ rest_t[name]) if bone.parent else rest_t[name]
            rot_basis = base.to_quaternion().inverted() @ arm_q
            loc = Vector((0, 0, 0))
            if not bone.parent and keep_root:
                d = (src["pelvis"].translation - first) * k_scale
                d.z = src["pelvis"].translation.z * k_scale - tgt_h
                if root_offset:
                    d += Vector(root_offset)
                loc = base.to_3x3().inverted() @ (rwi.to_3x3() @ d)
            basis = Matrix.Translation(loc) @ rot_basis.to_matrix().to_4x4()
            pose[name] = base @ basis
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = rot_basis
            pb.keyframe_insert("rotation_quaternion", frame=start + i)
            if not bone.parent:
                pb.location = loc
                pb.keyframe_insert("location", frame=start + i)
    return length
