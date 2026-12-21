"""Blocking stills for the 12 storyboard shots: set, cast posed from mocap plus hand poses, a camera and a
light rig per shot.
    blender -b --factory-startup -P scripts/cast/shots.py -- [--only 3,4] [--samples N] [--res 1280x720]

Character space (rig local): forward -Y, the character's left +X, up +Z. rot is the rig's Z rotation in
degrees: 0 faces -Y (toward the city), 180 faces +Y (the gate), 90 faces +X, -90 faces -X.
"""
import bpy, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, cast, mocap, set as stage
for m in (lib, cast, mocap, stage):
    importlib.reload(m)
from lib import *
from mathutils import Matrix, Vector, Quaternion, Euler

ROOT = stage.ROOT
MC = os.path.join(ROOT, "mocap")
RK = os.path.join(MC, "rokoko")
CLIP = {
    "walk": os.path.join(MC, "hector_walk.fbx"),
    "run": os.path.join(MC, "andromache_run.fbx"),
    "cradle": os.path.join(RK, "Rokoko Studio Legacy Mocap (older)", "Misc", "CradlingBaby_HUMANIK_769.fbx"),
    "laugh": os.path.join(RK, "Rokoko Studio (Mocap)", "RokokoTVContest_MocapAssets", "ClassicTV_Shots", "Mixamo",
                          "Laughs_mixamo.fbx"),
    "idle": os.path.join(RK, "Rokoko Studio (Mocap)", "IdlesMocapPack_noFACE", "Regular_Light_mixamo.fbx"),
}


def find_clip(name):
    for d, _, files in os.walk(RK):
        if name in files:
            return os.path.join(d, name)
    raise FileNotFoundError(name)


CLIP["watch"] = find_clip("Idle_WatchingSomething_HUMANIK_769.fbx")
CLIP["talk"] = find_clip("Idle_Conversation_HUMANIK_769.fbx")
CLIP["lookback"] = find_clip("LookBehind_LetsGo_HUMANIK_769.fbx")

# where the meeting happens, a few steps inside the gate
H_SPOT, A_SPOT, N_SPOT = (0.5, 2.6), (-0.45, 1.95), (-0.85, 3.25)


def step_z(k):
    return k * stage.WALL_H / stage.STAIR["n"]


def step_x(k):
    return stage.STAIR["x0"] - (k + 0.5) * stage.STAIR["run"]


# ---------------------------------------------------------------- posing

def upd():
    bpy.context.view_layer.update()


def reset_pose(ch):
    rig = ch["rig"]
    rig.animation_data_clear()
    rig.parent = None
    for pb in rig.pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.matrix_basis = Matrix.Identity(4)


def pose_clip(ch, clip, t):
    """Hold the pose of `clip` at t seconds."""
    rig = ch["rig"]
    mocap.apply(rig, CLIP[clip], 1, 1, seg=(t, t + 0.5), loop=False)
    bpy.context.scene.frame_set(1)
    rig.animation_data_clear()
    upd()


def wpos(ch, bone, tail=False):
    pb = ch["rig"].pose.bones[bone]
    return ch["rig"].matrix_world @ (pb.tail if tail else pb.head)


def to_arm(ch, v_world, point=True):
    mw = ch["rig"].matrix_world
    return mw.inverted() @ v_world if point else mw.to_3x3().inverted() @ v_world


def rotate(ch, bone, axis, deg):
    """Rotate a bone about its head by deg around an axis given in character space."""
    pb = ch["rig"].pose.bones[bone]
    M = pb.matrix.copy()
    h = M.translation.copy()
    pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg), 4, Vector(axis)) @ Matrix.Translation(-h) @ M
    upd()


def aim(ch, bone, d_arm):
    """Swing a bone so it points along d_arm (armature space), keeping its head."""
    pb = ch["rig"].pose.bones[bone]
    cur = (pb.tail - pb.head).normalized()
    R = cur.rotation_difference(Vector(d_arm).normalized()).to_matrix().to_4x4()
    M = pb.matrix.copy()
    h = M.translation.copy()
    pb.matrix = Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ M
    upd()


def reach(ch, side, target_world, pole_world=(0, 0, -1), hand_dir=None):
    """Two-bone IK: put the side's wrist at target_world, the elbow bending toward pole_world."""
    rig = ch["rig"]
    up, lo = rig.pose.bones[f"{side}_upperarm"], rig.pose.bones[f"{side}_forearm"]
    S = up.head.copy()
    T = to_arm(ch, Vector(target_world))
    a, b = up.length, lo.length
    d = T - S
    dist = min(d.length, (a + b) * 0.995)
    dn = d.normalized()
    P = to_arm(ch, Vector(pole_world), point=False)
    perp = (P - dn * P.dot(dn))
    perp = perp.normalized() if perp.length > 1e-6 else Vector((0, 0, -1))
    cos_a = clamp((a * a + dist * dist - b * b) / (2 * a * dist), -1, 1)
    E = S + dn * a * cos_a + perp * a * math.sqrt(1 - cos_a * cos_a)
    aim(ch, f"{side}_upperarm", E - S)
    aim(ch, f"{side}_forearm", (S + dn * dist) - E)
    if hand_dir is not None:
        aim(ch, f"{side}_hand", to_arm(ch, Vector(hand_dir), point=False))
    else:
        aim(ch, f"{side}_hand", (S + dn * dist) - E)


def place(ch, xy, rot, ground=0.0):
    """Stand the posed character with its feet's midpoint at xy and its lower foot on `ground`."""
    rig = ch["rig"]
    rig.location = (0, 0, 0)
    rig.rotation_euler = (0, 0, math.radians(rot))
    upd()
    # a clip may turn the body; correct so the chest faces `rot` as asked
    pb = rig.pose.bones["chest"]
    f = rig.matrix_world.to_3x3() @ pb.matrix.to_3x3() @ pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, -1, 0))
    want = Vector((math.sin(math.radians(rot)), -math.cos(math.radians(rot))))
    err = math.atan2(f.x * want.y - f.y * want.x, f.x * want.x + f.y * want.y) if f.xy.length > 1e-4 else 0.0
    rig.rotation_euler.z -= err
    upd()
    fl, fr = wpos(ch, "L_foot"), wpos(ch, "R_foot")
    rest = rig.data.bones["L_foot"].head_local.z
    mid = (fl + fr) / 2
    rig.location = (xy[0] - mid.x, xy[1] - mid.y, ground + rest - min(fl.z, fr.z))
    upd()


def look(ch, target_world, amount=1.0):
    """Turn neck and head toward a point (shared 40/60), as far as `amount`."""
    for bone, share in (("neck", 0.4), ("head", 0.6)):
        pb = ch["rig"].pose.bones["head"]
        h = wpos(ch, "head")
        fwd = (ch["rig"].matrix_world.to_3x3() @ (pb.matrix.to_3x3() @ Vector((0, 0, -1)))).normalized()
        # the head bone points up; its face looks along the character's -Y, carried by the bone matrix
        face = (ch["rig"].matrix_world.to_3x3() @ pb.matrix.to_3x3() @ pb.bone.matrix_local.to_3x3().inverted()
                @ Vector((0, -1, 0))).normalized()
        want = (Vector(target_world) - h).normalized()
        q = face.rotation_difference(want)
        ang = q.angle * share * amount
        axis = to_arm(ch, q.axis, point=False)
        rotate(ch, bone, axis, math.degrees(ang))


LID_REST = {"up": (-27.0, 0.0), "lo": (48.0, 0.0)}


def stash_faces(cast_):
    """Remember each lid's local transform as built (after it was bone-attached), so blinks can be applied
    relative to it (set_lids would overwrite the attachment's base rotation), and gather every part that
    carries expression shape keys."""
    for ch in cast_.values():
        ch["face_rest"] = {k: ob.matrix_basis.copy() for k, ob in ch["head"].items()
                           if hasattr(ob, "matrix_basis") and (k.startswith("lid") or k.startswith("eye"))}
        ch["face_keyed"] = [ob for ob in bpy.data.objects if ob.parent == ch["rig"] and ob.type == "MESH"
                            and ob.data.shape_keys]


def expr(ch, name="neutral", k=1.0, **over):
    """Apply a named expression (face.EXPR) at strength k; keyword values override single keys."""
    import face as fc
    e = dict(fc.EXPR[name])
    up, lo, tilt = e.pop("lids", (0.0, 0.0, 0.0))
    vals = {key: v * k for key, v in e.items()}
    vals.update(over)
    face(ch, up * k, lo * k, tilt * k)
    fc.set_expr(ch["face_keyed"], **vals)


def gaze(ch, target_world, limit=28.0):
    """Turn both eyeballs toward a point, within limit degrees of straight ahead."""
    parts, rest = ch["head"], ch["face_rest"]
    for s in "LR":
        eye = parts["eye" + s]
        eye.matrix_basis = rest["eye" + s]
        upd()
        mw = eye.matrix_world
        c = mw.translation.copy()
        fwd = (mw.to_3x3() @ Vector((0, -1, 0))).normalized()
        want = (Vector(target_world) - c).normalized()
        q = fwd.rotation_difference(want)
        ang = min(q.angle, math.radians(limit))
        R = Matrix.Rotation(ang, 4, q.axis)
        eye.matrix_world = Matrix.Translation(c) @ R @ Matrix.Translation(-c) @ mw
    upd()


def face(ch, up=0.0, lo=0.0, tilt=0.0):
    """Lids only: 0 open .. 1 closed, tilt in degrees (negative droops the outer corners)."""
    parts, rest = ch["head"], ch["face_rest"]
    for k, M in rest.items():
        if k.startswith("lid"):
            parts[k].matrix_basis = M
    for s, sx in (("L", 1), ("R", -1)):
        for lid, ang in (("up", -27 + 88 * up), ("lo", 48 - 52 * lo)):
            r0 = LID_REST[lid]
            t = -tilt * sx * (1.0 if lid == "up" else 0.5)
            E0 = Euler((math.radians(r0[0]), math.radians(r0[1]), 0)).to_matrix().to_4x4()
            E1 = Euler((math.radians(ang), math.radians(t), 0)).to_matrix().to_4x4()
            parts[f"lid{s}{lid}"].matrix_basis = rest[f"lid{s}{lid}"] @ E0.inverted() @ E1
    upd()


def baby_curl(ch):
    """Astyanax held: hips and knees bent, arms drawn in."""
    for s, sx in (("L", 1), ("R", -1)):
        rotate(ch, f"{s}_thigh", (1, 0, 0), -75)
        rotate(ch, f"{s}_thigh", (0, 0, 1), sx * 12)
        rotate(ch, f"{s}_shin", (1, 0, 0), 70)
        rotate(ch, f"{s}_upperarm", (1, 0, 0), -45)
        rotate(ch, f"{s}_forearm", (1, 0, 0), -70)


def put_baby(baby, pelvis_world, up_dir, facing):
    """Place the baby's rig so its pelvis is at pelvis_world, its spine along up_dir, its front to facing."""
    rig = baby["rig"]
    z = Vector(up_dir).normalized()
    f = Vector(facing)
    f = (f - z * f.dot(z)).normalized()
    y = -f
    x = y.cross(z)
    R = Matrix((x, y, z)).transposed().to_4x4()
    p0 = rig.data.bones["pelvis"].head_local
    rig.matrix_world = Matrix.Translation(Vector(pelvis_world) - R.to_3x3() @ p0) @ R
    upd()


def forward(ch):
    return (ch["rig"].matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized()


def left(ch):
    return (ch["rig"].matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()


def head_c(ch):
    return wpos(ch, "head") + (ch["rig"].matrix_world.to_3x3() @ (ch["rig"].pose.bones["head"].matrix.to_3x3()
                                                                  @ Vector((0, 0.45 * ch["F"].R, 0))))


def cradle_pose(holder, head_side="L"):
    """Where a baby lies in the holder's arms: (pelvis, spine direction, facing), in world space."""
    other = "R" if head_side == "L" else "L"
    hand = wpos(holder, f"{other}_hand", tail=True)
    elbow = wpos(holder, f"{head_side}_forearm")
    axis = elbow - hand
    pelvis = hand + axis * 0.25 + Vector((0, 0, 0.07))
    return pelvis, axis + Vector((0, 0, 0.25)), Vector((0, 0, 1)) + forward(holder) * 0.6


def cradle(holder, baby, head_side="L"):
    """Baby lying in the holder's arms: bottom in one hand, head in the crook of the other elbow."""
    put_baby(baby, *cradle_pose(holder, head_side))


# ---------------------------------------------------------------- props

def stash_props(cast_):
    h = cast_["hector"]
    h["helmet_rest"] = {ob.name: ob.matrix_basis.copy() for ob in h["helmet"]}
    h["prop_rest"] = {ob.name: (ob.parent, ob.parent_type, ob.parent_bone, ob.matrix_basis.copy(), ob.matrix_parent_inverse.copy())
                      for ob in (h["shield"], h["spear"])}


def restore_props(h):
    for ob in h["helmet"]:
        ob.matrix_basis = h["helmet_rest"][ob.name]
    for ob in (h["shield"], h["spear"]):
        p, pt, pbn, mb, mpi = h["prop_rest"][ob.name]
        ob.parent, ob.parent_type, ob.parent_bone = p, pt, pbn
        ob.matrix_parent_inverse = mpi
        ob.matrix_basis = mb
    upd()


def move_helmet(h, to_world):
    """Shift the helmet (bone-parented to the head) so its centre lands at to_world."""
    upd()
    c = head_c(h)
    T = Matrix.Translation(Vector(to_world) - c)
    for ob in h["helmet"]:
        ob.matrix_world = T @ ob.matrix_world
    upd()


def set_aside(h):
    """Shield and spear leant against the tower by the gate."""
    sh, sp = h["shield"], h["spear"]
    for ob in (sh, sp):
        mw = ob.matrix_world.copy()
        ob.parent = None
        ob.matrix_world = mw
    tx0, _, ty = stage.TOWER
    sh.matrix_world = Matrix.Translation((tx0 - 0.25, ty - 0.8, 0.45)) @ Matrix.Rotation(math.radians(80), 4, "Y") \
        @ Matrix.Rotation(math.radians(-10), 4, "X")
    sp.matrix_world = Matrix.Translation((tx0 - 0.08, ty - 1.4, 1.3)) @ Matrix.Rotation(math.radians(-14), 4, "X")
    upd()


# ---------------------------------------------------------------- shots

def shot_01(c):
    """Wide: the gate at dusk; Hector strides across the court toward it. Andromache on the wall walk."""
    h, a = c["hector"], c["andromache"]
    pose_clip(h, "walk", 0.35); place(h, (-0.6, -3.2), 170)
    pose_clip(a, "idle", 2.0); place(a, (step_x(31), 5.25), 90, ground=step_z(32))
    look(a, wpos(h, "head"))
    return dict(cam=((-7.2, -10.5, 2.4), (0.3, 3.0, 3.6)), lens=24, subject=wpos(h, "head"), key=0.6)


def shot_02(c):
    """Andromache runs down the stairs; the nurse follows with the baby."""
    a, n, b = c["andromache"], c["nurse"], c["astyanax"]
    pose_clip(a, "run", 0.25); place(a, (step_x(9), 5.2), 92, ground=step_z(9))
    pose_clip(n, "cradle", 5.0); place(n, (step_x(16), 5.25), 80, ground=step_z(16))
    baby_curl(b); cradle(n, b)
    expr(a, "fear", 0.6)
    ah = head_c(a)
    return dict(cam=((-1.2, 1.2, 1.9), ah + Vector((-0.6, 0, -0.5))), lens=36, subject=ah, key=1.0)


def meeting(c, hector="idle", ht=3.0, andro="talk", at=4.0, nurse="cradle", nt=5.0, hrot=-95):
    h, a, n, b = c["hector"], c["andromache"], c["nurse"], c["astyanax"]
    pose_clip(h, hector, ht); place(h, H_SPOT, hrot)
    pose_clip(a, andro, at); place(a, A_SPOT, 80)
    pose_clip(n, nurse, nt); place(n, N_SPOT, 65)
    baby_curl(b); cradle(n, b)
    return h, a, n, b


def shot_03(c):
    """Hector smiles down at his son in the nurse's arms (over the nurse's shoulder)."""
    h, a, n, b = meeting(c)
    look(h, head_c(b), 0.9)
    expr(h, "smile")
    gaze(h, head_c(b))
    gaze(b, head_c(h))
    hh, bh = head_c(h), head_c(b)
    away = (bh - hh); away.z = 0; away.normalize()
    side = Vector((-away.y, away.x, 0))
    if side.y < 0:
        side = -side
    cam = bh + away * 1.0 + side * 0.65 + Vector((0, 0, 0.3))
    return dict(cam=(cam, hh * 0.5 + bh * 0.5), lens=34, subject=hh, key=1.0)


def shot_04(c):
    """Close-up: Andromache pleads with him to stay."""
    h, a, n, b = meeting(c)
    look(a, head_c(h))
    expr(a, "plead")
    gaze(a, head_c(h))
    ah = head_c(a)
    return dict(cam=((0.75, 1.55, 1.5), ah), lens=65, subject=ah, key=1.2)


def shot_05(c):
    """Hector turns to the gate: beyond it the plain, the smoke and the fires of the Greek camp."""
    h, a, n, b = meeting(c, hector="watch", ht=6.0, hrot=175)
    return dict(cam=((1.45, 0.9, 1.85), (-0.1, 14.0, 1.6)), lens=32, subject=head_c(h), key=0.7, dof=head_c(h))


def shot_06(c):
    """The baby, frightened by the nodding crest, cries and turns into the nurse's breast."""
    h, a, n, b = meeting(c)
    look(h, head_c(b), 0.9)
    rotate(b, "head", (0, 0, 1), 25)
    expr(b, "cry")
    expr(h, "smile", 0.5)
    bh = head_c(b)
    cam = bh + (head_c(h) - bh).normalized() * 0.75 + Vector((0, 0, 0.05))
    return dict(cam=(cam, bh), lens=50, subject=bh, key=1.0)


def shot_07(c):
    """Both parents laugh."""
    h, a, n, b = meeting(c, hector="laugh", ht=2.6, andro="laugh", at=3.2)
    set_aside(h)
    expr(h, "laugh")
    expr(a, "laugh", 0.85)
    gaze(h, head_c(a)); gaze(a, head_c(h))
    mid = (head_c(h) + head_c(a)) / 2
    return dict(cam=((-0.75, 0.85, 1.65), mid), lens=36, subject=mid, key=1.0)


def shot_08(c):
    """Hector bends and sets the helmet down on the paving. Low and close on the helmet."""
    h, a, n, b = meeting(c)
    set_aside(h)
    rotate(h, "spine", (1, 0, 0), 28)
    rotate(h, "chest", (1, 0, 0), 22)
    rotate(h, "neck", (1, 0, 0), 10)
    for s in "LR":
        rotate(h, f"{s}_thigh", (1, 0, 0), -18)
        rotate(h, f"{s}_shin", (1, 0, 0), 30)
    place(h, H_SPOT, -95)
    spot = Vector((H_SPOT[0], H_SPOT[1], 0)) + forward(h) * 0.5 + Vector((0, 0, 0.19))
    move_helmet(h, spot)
    lf = left(h)
    reach(h, "L", spot + lf * 0.16 + Vector((0, 0, 0.06)), pole_world=lf + Vector((0, 0, -0.2)))
    reach(h, "R", spot - lf * 0.16 + Vector((0, 0, 0.06)), pole_world=-lf + Vector((0, 0, -0.2)))
    expr(h, "beam", 0.7)
    gaze(h, spot)
    cam = spot + forward(h) * 1.4 - lf * 1.2 + Vector((0, 0, 0.12))
    return dict(cam=(cam, spot + Vector((0, 0, 0.45))), lens=32, subject=spot, key=1.0)


def shot_09(c):
    """He kisses his son and lifts him high, praying to Zeus. Low angle, the dusk sky behind."""
    h, a, n, b = meeting(c, hrot=180)
    move_helmet(h, Vector((H_SPOT[0] - 0.35, H_SPOT[1] - 0.5, 0.2)))
    set_aside(h)
    hc = head_c(h)
    fwd, lf = forward(h), left(h)
    top = hc + fwd * 0.2 + Vector((0, 0, 0.36))
    reach(h, "L", top + lf * 0.1, pole_world=lf + fwd * 0.3)
    reach(h, "R", top - lf * 0.1, pole_world=-lf + fwd * 0.3)
    hands = (wpos(h, "L_hand", tail=True) + wpos(h, "R_hand", tail=True)) / 2
    baby_curl(b)
    rotate(b, "L_upperarm", (0, 1, 0), 60); rotate(b, "R_upperarm", (0, 1, 0), -60)
    put_baby(b, hands + Vector((0, 0, 0.03)), Vector((0, 0, 1)), fwd)
    expr(b, "laugh", 0.8)
    look(h, head_c(b))
    expr(h, "beam")
    gaze(h, head_c(b)); gaze(b, head_c(h))
    return dict(cam=((0.95, 4.6, 0.5), (hands + hc) / 2), lens=26, subject=hands, key=1.0)


def shot_10(c):
    """He gives the boy back to his mother; smiling through tears, she takes him; he strokes her cheek."""
    h, a, n, b = meeting(c, andro="cradle", at=5.0, nurse="idle", nt=4.0)
    place(h, (A_SPOT[0] + 0.62, A_SPOT[1] + 0.25), -100)
    move_helmet(h, Vector((H_SPOT[0] - 0.35, H_SPOT[1] - 0.5, 0.2)))
    set_aside(h)
    baby_curl(b); cradle(a, b)
    ac = head_c(a)
    toward = (head_c(h) - ac).normalized()
    # her cheek on his side: the hand rests against it, fingers up
    cheek = ac + toward * (a["F"].R * 0.95) + Vector((0, 0, -0.04))
    reach(h, "R", cheek + toward * 0.05, pole_world=Vector((0, 0, -1)) - left(h) * 0.5,
          hand_dir=Vector((0, 0, 1)) - toward * 0.4)
    look(a, head_c(h)); look(h, ac)
    expr(a, "tender")
    expr(h, "tender", 0.8)
    gaze(a, head_c(h)); gaze(h, ac)
    mid = (head_c(h) + ac) / 2
    return dict(cam=((0.05, 0.55, 1.55), mid), lens=38, subject=mid, key=1.0)


def shot_11(c):
    """Hector sets the helmet back on his head."""
    h, a, n, b = meeting(c, hrot=-80)
    set_aside(h)
    hc = head_c(h)
    move_helmet(h, hc + Vector((0, 0, 0.13)))
    lf = left(h)
    reach(h, "L", hc + lf * 0.19 + Vector((0, 0, 0.1)), pole_world=lf + Vector((0, 0, -0.5)))
    reach(h, "R", hc - lf * 0.19 + Vector((0, 0, 0.1)), pole_world=-lf + Vector((0, 0, -0.5)))
    expr(h, "grave")
    return dict(cam=((-0.55, 2.8, 1.45), hc), lens=35, subject=hc, key=1.0)


def shot_12(c):
    """She walks away toward the town, turning again and again to look back. Hector by the gate."""
    h, a, n, b = c["hector"], c["andromache"], c["nurse"], c["astyanax"]
    pose_clip(h, "watch", 4.0); place(h, (0.3, 4.3), 0)
    pose_clip(a, "walk", 0.2); place(a, (-0.9, -4.8), 5)
    rotate(a, "chest", (0, 0, 1), -25)
    look(a, head_c(h))
    expr(a, "plead", 0.8)
    gaze(a, head_c(h))
    pose_clip(n, "cradle", 5.0); place(n, (-1.6, -7.2), 10)
    baby_curl(b); cradle(n, b)
    return dict(cam=((1.25, 6.35, 1.8), (-0.9, -4.8, 1.25)), lens=42, subject=head_c(a), key=0.8, dof=head_c(a))


SHOTS = [shot_01, shot_02, shot_03, shot_04, shot_05, shot_06, shot_07, shot_08, shot_09, shot_10, shot_11, shot_12]


# ---------------------------------------------------------------- lights and camera

def light_rig(cam_loc, subject, k=1.0):
    """Shot lights that agree with the sun: a soft warm key from the sun's side (the sun itself does most of
    the work), a hot rim from behind on the same side, a small cool fill on the shadow side near the camera."""
    for ob in [o for o in bpy.data.objects if o.name.startswith("shot_")]:
        bpy.data.objects.remove(ob)
    cam_loc, subject = Vector(cam_loc), Vector(subject)
    v = subject - cam_loc
    v.z = 0
    v.normalize()
    sd = bpy.data.objects["sun"].matrix_world.to_quaternion() @ Vector((0, 0, 1))
    sunh = Vector((sd.x, sd.y, 0)).normalized()
    side = Vector((-v.y, v.x, 0))
    if side.dot(sunh) < 0:            # the key and rim come from the sun's side of the frame
        side = -side
    spec = (("key", subject + sunh * 1.6 - v * 0.6 + Vector((0, 0, 0.9)), 330 * k, 1.6, (1.0, 0.74, 0.5)),
            ("rim", subject + v * 2.2 + side * 1.0 + Vector((0, 0, 1.4)), 700 * k, 1.0, (1.0, 0.7, 0.42)),
            ("fill", cam_loc + Vector((0, 0, 0.6)) - side * 0.9, 45 * k, 3.0, (0.72, 0.78, 1.0)),
            # specular only, from just above the lens: the catchlight in the eyes and a glint on bronze
            ("eye", cam_loc + Vector((0, 0, 0.25)), 60 * k, 0.25, (1.0, 0.95, 0.88)))
    for name, loc, power, size, col in spec:
        ld = bpy.data.lights.new("shot_" + name, "AREA")
        ld.energy, ld.size, ld.color = power, size, col
        ld.volume_factor = 0.0           # character lights should not glow in the court's haze
        if name == "eye":
            ld.diffuse_factor = 0.0
        if name in ("key", "fill"):
            # the sun casts the real shadows; a big close key's own soft shadow (the head over the neck)
            # came out as crawling grain in Eevee and greyed the skin
            ld.use_shadow = False
        ob = link(bpy.data.objects.new("shot_" + name, ld))
        ob.visible_volume_scatter = False        # the same, for Cycles
        ob.location = loc
        ob.rotation_euler = (subject - loc).to_track_quat("-Z", "Y").to_euler()


def frame(cam, spec):
    (loc, aim_at) = spec["cam"]
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(aim_at) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = spec["lens"]
    dof = spec.get("dof")
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(dof if dof is not None else spec["subject"]) - Vector(loc)).length
    cam.data.dof.aperture_fstop = 2.8 if spec["lens"] >= 45 else 5.6


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    only = [int(v) for v in argv[argv.index("--only") + 1].split(",")] if "--only" in argv else list(range(1, 13))
    samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 32
    res = tuple(int(v) for v in argv[argv.index("--res") + 1].split("x")) if "--res" in argv else (1280, 720)
    scene = reset()
    t = time.time()
    stage.build_set(fog=0.005)
    c = cast.build_cast(xs=(0, 0, 0, 0))
    stash_props(c)
    stash_faces(c)
    print("BUILT in", round(time.time() - t, 1), "s", flush=True)
    stage.setup_render(scene, samples, res)
    cd = bpy.data.cameras.new("cam")
    cd.clip_start, cd.clip_end = 0.03, 9000
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    out = os.path.join(ROOT, "renders", "shots")
    os.makedirs(out, exist_ok=True)
    for i in only:
        t = time.time()
        for ch in c.values():
            reset_pose(ch)
            ch["rig"].location = (0, 0, -50)          # off stage unless the shot places it
            expr(ch)
            for s in "LR":
                ch["head"]["eye" + s].matrix_basis = ch["face_rest"]["eye" + s]
        restore_props(c["hector"])
        upd()
        spec = SHOTS[i - 1](c)
        frame(cam, spec)
        light_rig(spec["cam"][0], spec["subject"], spec.get("key", 1.0))
        scene.render.filepath = os.path.join(out, f"shot_{i:02d}.png")
        bpy.ops.render.render(write_still=True)
        print(f"SHOT {i} {round(time.time() - t, 1)} s", flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "shots.blend"))


if __name__ == "__main__":
    main()
