"""Animate the 12 storyboard shots and render them.

Mocap clips drive the bodies; on top of them, per frame, go the hand-made layers (reaches, head turns, the
helmet and the baby moving between hands), the expressions with blinks, gaze and the camera. Every frame is
keyed, so the result is an ordinary animated scene.
    blender -b --factory-startup -P scripts/cast/anim.py -- [--only 1,2] [--preview] [--samples N] [--res WxH]
Frames go to renders/anim/shot_XX/####.png (renders/anim_preview/... with --preview).
"""
import bpy, math, os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, face, hand, cast, mocap, shots
import look as surface                          # (shots also exports a look() for head turns)
for m in (lib, face, hand, cast, mocap, shots, surface):
    importlib.reload(m)
import set as stage
from lib import smooth, clamp, link
from shots import (CLIP, H_SPOT, A_SPOT, N_SPOT, step_x, step_z, upd, wpos, rotate, reach, place, look, expr,
                   gaze, face as lids, baby_curl, put_baby, forward, left, head_c, cradle, cradle_pose, stash_props,
                   restore_props, move_helmet, set_aside, stash_faces, light_rig)
from mathutils import Vector, Matrix

FPS = 24
BABY_DROP = 0.09            # shot 10: how much lower she holds the boy in the close two-shot (m)
CRADLE_LEAN = 9.0           # shot 10: degrees her spine comes forward against the cradle clip's lean back
WALL_GLOW = 9000.0         # shot 10: watts of low sun on the house fronts behind them
ROOT = stage.ROOT
LEGS = ["pelvis", "L_thigh", "R_thigh", "L_shin", "R_shin", "L_foot", "R_foot"]
UPPER = ["spine", "chest", "neck", "head", "L_clav", "R_clav", "L_upperarm", "R_upperarm", "L_forearm",
         "R_forearm", "L_hand", "R_hand"]


def lerp(a, b, t):
    return a + (b - a) * t


def ramp(u, a, b):
    """0 before a, 1 after b, eased between."""
    return smooth((u - a) / max(b - a, 1e-6))


def bump(u, c, w):
    """A smooth hump centred at c, half-width w."""
    return smooth(1 - abs(u - c) / w)


# ---------------------------------------------------------------- setup helpers

def clip(ch, name, t0=0.0, n=96, speed=1.0, only=None, loop=False):
    seg = None if loop else (t0, t0 + n / FPS * speed + 1.0)
    mocap.apply(ch["rig"], CLIP[name], 1, n, speed=speed, seg=seg, loop=loop, only=only)


def stair_h(x):
    return clamp((stage.STAIR["x0"] - x) / stage.STAIR["run"], 0, stage.STAIR["n"]) * stage.WALL_H / stage.STAIR["n"]


def blink(f, seed):
    """0..1 lid closure: a blink every 2.5-4 s, 5 frames long."""
    rnd = random.Random(seed)
    t = rnd.randint(10, 40)
    while t < 2000:
        if abs(f - t) <= 2:
            return 1.0 - abs(f - t) / 3.0
        t += rnd.randint(60, 100)
    return 0.0


def act(ch, f, name="neutral", k=1.0, at=None, seed=0, **over):
    """Expression with blinks and gaze for frame f."""
    e = dict(face.EXPR[name])
    up, lo, tilt = e.pop("lids", (0.0, 0.0, 0.0))
    vals = {key: v * k for key, v in e.items()}
    vals.update(over)
    b = blink(f, seed)
    lids(ch, max(up * k, b), max(lo * k, b * 0.6), tilt * k)
    face.set_expr(ch["face_keyed"], **vals)
    if at is not None:
        gaze(ch, at)
    else:
        for s in "LR":
            ch["head"]["eye" + s].matrix_basis = ch["face_rest"]["eye" + s]
    upd()


def reset_bones(ch):
    for pb in ch["rig"].pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.matrix_basis = Matrix.Identity(4)
    upd()


# ---------------------------------------------------------------- keying

def key_all(c, cam, f):
    for ch in c.values():
        rig = ch["rig"]
        rig.keyframe_insert("location", frame=f)
        rig.keyframe_insert("rotation_quaternion" if rig.rotation_mode == "QUATERNION" else "rotation_euler", frame=f)
        for pb in rig.pose.bones:
            pb.keyframe_insert("rotation_quaternion", frame=f)
            if pb.parent is None:
                pb.keyframe_insert("location", frame=f)
        for ob in ch["face_keyed"]:
            for kb in ob.data.shape_keys.key_blocks[1:]:
                kb.keyframe_insert("value", frame=f)
        for k in ch["face_rest"]:
            ob = ch["head"][k]
            ob.keyframe_insert("location", frame=f)
            ob.keyframe_insert("rotation_euler", frame=f)
    h = c["hector"]
    for ob in h["helmet"] + [h["shield"], h["spear"]]:
        ob.keyframe_insert("location", frame=f)
        ob.keyframe_insert("rotation_euler", frame=f)
    # loose scalp strands would poke through the helmet: they show only once it is well off his head
    hs = bpy.data.objects.get("hecx_hair") or bpy.data.objects.get("hec_hairstrands")
    if hs:
        hm = h["helmet"][0]
        off = (hm.matrix_basis.translation - h["helmet_rest"][hm.name].translation).length
        hs.hide_render = off < 0.1
        hs.keyframe_insert("hide_render", frame=f)
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.keyframe_insert("lens", frame=f)
    cam.data.dof.keyframe_insert("focus_distance", frame=f)


def add_cloth(c, n):
    """Live cloth for the garments of everyone on stage, simulated as the shot's frames render in order."""
    bpy.context.scene.frame_set(1)
    for k, ch in c.items():
        # the boy is carried and handed about by hand-set placements the sim cannot follow; his tunic stays rigged
        if k == "astyanax" or ch["rig"].matrix_world.translation.z < -20:
            continue
        for g, pin, colliders in ch.get("cloth", []):
            lib.live_cloth(g, pin, colliders, 1, n)


def clear_anim(c, cam):
    for ob in bpy.data.objects:
        for m in [m for m in ob.modifiers if m.type == "CLOTH"]:
            ob.modifiers.remove(m)
        ob.animation_data_clear()
        if ob.type == "MESH" and ob.data.shape_keys:
            ob.data.shape_keys.animation_data_clear()
    cam.data.animation_data_clear()
    for ch in c.values():
        rig = ch["rig"]
        rig.parent = None
        rig.rotation_mode = "XYZ"
        rig.rotation_euler = (0, 0, 0)
        rig.location = (0, 0, -50)                   # off stage unless the shot places it
        reset_bones(ch)
        for k, M in ch["face_rest"].items():
            ch["head"][k].matrix_basis = M
    restore_props(c["hector"])


class Cam:
    """Camera placement with smoothing of the aim point across frames."""

    def __init__(self, cam, follow=0.15):
        self.cam, self.follow, self.aim = cam, follow, None

    def set(self, loc, aim, lens, focus=None, fstop=None):
        aim = Vector(aim)
        self.aim = aim if self.aim is None else self.aim.lerp(aim, self.follow)
        cam = self.cam
        cam.location = Vector(loc)
        cam.rotation_euler = (self.aim - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance = (Vector(focus if focus is not None else aim) - cam.location).length
        cam.data.dof.aperture_fstop = fstop or (2.8 if lens >= 45 else 5.6)


# ---------------------------------------------------------------- the shots
# each: setup(c) -> frames; frame(c, f, u, cam, st) does the per-frame layers and sets the camera.

def meeting_setup(c, n, hector=("idle", 3.0), andro=("talk", 4.0), nurse=("cradle", 5.0), hrot=-95, hspot=H_SPOT):
    h, a, nu, b = c["hector"], c["andromache"], c["nurse"], c["astyanax"]
    clip(h, hector[0], hector[1], n)
    clip(a, andro[0], andro[1], n)
    clip(nu, nurse[0], nurse[1], n)
    bpy.context.scene.frame_set(1)
    place(h, hspot, hrot); place(a, A_SPOT, 80); place(nu, N_SPOT, 65)
    b["rig"].rotation_mode = "QUATERNION"


def hold_baby(c, holder):
    b = c["astyanax"]
    reset_bones(b)
    baby_curl(b)
    cradle(c[holder], b)
    for s in "LR":
        hand.pose_hand(c[holder], s, 0.45, spread=0.3)
        hand.pose_hand(b, s, 0.4)


def default_hands(c, f, armed):
    """Relaxed hands with a little life in them; Hector's fist round the spear and grip on the shield strap."""
    for k, ch in c.items():
        for s in "LR":
            hand.pose_hand(ch, s, 0.3 + 0.04 * math.sin(f * 0.05 + len(k) + (s == "R")))
    if armed:
        hand.pose_hand(c["hector"], "R", 0.82)
        hand.pose_hand(c["hector"], "L", 0.65)


def body_facing(ch, bone="chest"):
    """Which way the body actually faces (horizontal), from the posed chest, not the rig's placement."""
    pb = ch["rig"].pose.bones[bone]
    d = ch["rig"].matrix_world.to_3x3() @ pb.matrix.to_3x3() @ pb.bone.matrix_local.to_3x3().inverted() \
        @ Vector((0, -1, 0))
    d.z = 0
    return d.normalized()


def mat_blend(A, B, t):
    """Blend two rigid placements: position along a line, rotation by slerp."""
    la, ra, _ = A.decompose()
    lb, rb, _ = B.decompose()
    return Matrix.Translation(la.lerp(lb, t)) @ ra.slerp(rb, t).to_matrix().to_4x4()


class S01:
    """Wide: dusk at the Scaean Gate. Hector strides across the court; high on the wall, Andromache sees him."""
    n = 120

    def setup(self, c):
        h, a = c["hector"], c["andromache"]
        clip(h, "walk", n=self.n, speed=0.95, loop=True)
        clip(a, "idle", 2.0, self.n)
        bpy.context.scene.frame_set(1)
        place(h, (-1.2, -7.0), 172)
        place(a, (-16.0, 5.3), 15, ground=stage.WALL_H)

    def frame(self, c, f, u, cam, st):
        h, a = c["hector"], c["andromache"]
        look(a, head_c(h), 0.6 + 0.3 * ramp(u, 0.4, 0.8))
        act(a, f, "fear", 0.5 * ramp(u, 0.5, 0.9), seed=2)
        act(h, f, "grave", 0.6, seed=1)
        cam.set(Vector((-7.2, -10.5, 2.4)).lerp(Vector((-6.5, -9.4, 2.25)), smooth(u)), (-0.2, 2.0, 3.3), 24)


class S02:
    """Andromache runs down the stairs from the wall; the nurse hurries after her with the boy."""
    n = 96

    def setup(self, c):
        a, nu = c["andromache"], c["nurse"]
        clip(a, "run", n=self.n, speed=0.5, loop=True)
        clip(nu, "walk", n=self.n, speed=0.75, only=LEGS, loop=True)
        clip(nu, "cradle", 5.0, self.n, only=UPPER)
        bpy.context.scene.frame_set(1)
        place(a, (step_x(29), 5.2), 92, ground=step_z(29))
        place(nu, (step_x(33) - 1.2, 5.25), 88, ground=stage.WALL_H)
        c["astyanax"]["rig"].rotation_mode = "QUATERNION"
        upd()
        self.base = {k: (c[k]["rig"].location.z, wpos(c[k], "pelvis").x, wpos(c[k], "pelvis").y)
                     for k in ("andromache", "nurse")}

    def frame(self, c, f, u, cam, st):
        a, nu = c["andromache"], c["nurse"]
        for k in ("andromache", "nurse"):
            ch = c[k]
            z0, x0, y0 = self.base[k]
            p = wpos(ch, "pelvis")
            ch["rig"].location.y += y0 - p.y          # keep to the lane: the clip drifts sideways into the wall
            ch["rig"].location.z = z0 + stair_h(p.x) - stair_h(x0)
        upd()
        hold_baby(c, "nurse")
        act(a, f, "fear", 0.7, seed=2)
        act(nu, f, "grave", 0.5, seed=3)
        ah = head_c(a)
        cam.set((-1.0 + 0.6 * u, 1.0, 1.9), ah + Vector((-0.5, 0, -0.45)), 34, focus=ah)


class S03:
    """Hector smiles down at his son in the nurse's arms."""
    n = 96

    def setup(self, c):
        meeting_setup(c, self.n)

    def frame(self, c, f, u, cam, st):
        h, a, nu, b = (c[k] for k in ("hector", "andromache", "nurse", "astyanax"))
        hold_baby(c, "nurse")
        look(h, head_c(b), 0.9 * ramp(u, 0.0, 0.35))
        act(h, f, "smile", ramp(u, 0.25, 0.6), at=head_c(b), seed=1)
        act(b, f, "neutral", at=head_c(h), seed=4)
        act(a, f, "plead", 0.4, at=head_c(h), seed=2)
        look(nu, head_c(b), 0.7)                         # she looks down at the boy, out of the eyeline
        act(nu, f, "smile", 0.5, at=head_c(b), seed=3)
        hh, bh = head_c(h), head_c(b)
        if st.get("geo") is None:                       # past the boy's head, beside the nurse's, up to Hector
            toward = hh - bh
            toward.z = 0
            toward.normalize()
            perp = Vector((-toward.y, toward.x, 0))
            if (head_c(nu) - bh).dot(perp) > 0:
                perp = -perp
            st["geo"] = (bh.copy(), toward, perp)
        b0, toward, perp = st["geo"]
        # wide enough to the side that the nurse's swaying head stays out of the line to Hector
        loc = b0 - toward * (0.95 - 0.12 * smooth(u)) + perp * 0.95 + Vector((0, 0, 0.02))
        cam.set(loc, hh * 0.7 + bh * 0.3, 40, focus=hh)


class S04:
    """Close-up: Andromache begs him to stay."""
    n = 132

    def setup(self, c):
        meeting_setup(c, self.n, andro=("talk", 6.0))

    def frame(self, c, f, u, cam, st):
        h, a = c["hector"], c["andromache"]
        hold_baby(c, "nurse")
        look(a, head_c(h))
        act(a, f, "plead", 0.75 + 0.25 * ramp(u, 0.2, 0.6), at=head_c(h), seed=2)
        act(h, f, "grave", 0.5, seed=1)
        ah = head_c(a)
        cam.set(Vector((0.75, 1.55, 1.5)).lerp(Vector((0.62, 1.68, 1.5)), smooth(u)), ah, 65)


class S05:
    """Hector turns to the gate: beyond it the plain, the smoke and the fires of the Greek camp."""
    n = 108

    def setup(self, c):
        meeting_setup(c, self.n, hector=("watch", 6.0), hrot=175)

    def frame(self, c, f, u, cam, st):
        h = c["hector"]
        hold_baby(c, "nurse")
        look(h, Vector((0.0, 40.0, 1.6)), ramp(u, 0.0, 0.4))
        act(h, f, "grave", 0.8, seed=1)
        # over his shoulder: his helmet on the left third, the gate and the plain beyond it (aimed down the
        # gate itself, he sat 30 degrees off centre, at the frame's edge)
        cam.set(Vector((1.45, 0.9, 1.85)).lerp(Vector((1.36, 1.18, 1.86)), smooth(u)), (-1.7, 14.0, 1.75), 32,
                focus=head_c(h))


class S06:
    """The boy, frightened by the nodding crest, cries and twists into the nurse's breast."""
    n = 96

    def setup(self, c):
        meeting_setup(c, self.n)

    def frame(self, c, f, u, cam, st):
        h, nu, b = c["hector"], c["nurse"], c["astyanax"]
        hold_baby(c, "nurse")
        turn = ramp(u, 0.4, 0.75)
        rotate(b, "head", (0, 0, 1), 28 * turn)
        rotate(b, "chest", (0, 0, 1), 12 * turn)
        rotate(h, "chest", (1, 0, 0), 10 * ramp(u, 0.0, 0.3))     # he bends over the boy, crest nodding
        rotate(h, "head", (1, 0, 0), 6 * math.sin(f * 0.25) * (1 - ramp(u, 0.45, 0.7)))
        look(h, head_c(b), 0.9)
        if u < 0.4:
            act(b, f, "fear", ramp(u, 0.05, 0.3), at=wpos(h, "head") + Vector((0, 0, 0.35)), seed=4)
        else:
            act(b, f, "cry", ramp(u, 0.4, 0.55), seed=4)
        for s in "LR":                                  # little fists as he cries
            hand.pose_hand(b, s, 0.4 + 0.45 * ramp(u, 0.4, 0.55))
        act(h, f, "smile", 0.6, at=head_c(b), seed=1)
        bh = head_c(b)
        crest = wpos(h, "head") + Vector((0, 0, 0.3))
        if st.get("loc") is None:                       # side two-shot: the crest looming over the boy
            d = head_c(h) - bh
            d.z = 0
            d.normalize()
            perp = Vector((-d.y, d.x, 0))
            if (head_c(nu) - bh).dot(perp) > 0:
                perp = -perp
            st["loc"] = bh + perp * 2.1 + d * 0.45 + Vector((0, 0, 0.0))
        cam.set(Vector(st["loc"]) + Vector((0, 0, 0.03 * smooth(u))), bh.lerp(head_c(h), 0.5) + Vector((0, 0, -0.04)),
                34, focus=bh)


class S07:
    """Both parents laugh."""
    n = 96

    def setup(self, c):
        # a step further apart than in the other meeting shots: the clip's laughing gesture reaches out a long way
        away = Vector((H_SPOT[0] - A_SPOT[0], H_SPOT[1] - A_SPOT[1])).normalized() * 0.28
        meeting_setup(c, self.n, hector=("laugh", 2.0), andro=("laugh", 2.6),
                      hspot=(H_SPOT[0] + away.x, H_SPOT[1] + away.y))

    def frame(self, c, f, u, cam, st):
        h, a = c["hector"], c["andromache"]
        set_aside(h)
        hold_baby(c, "nurse")
        k = ramp(u, 0.05, 0.3)
        act(h, f, "laugh", k, at=head_c(a), seed=1)
        act(a, f, "laugh", 0.85 * k, at=head_c(h), seed=2)
        act(c["astyanax"], f, "fear", 0.4, seed=4)
        mid = (head_c(h) + head_c(a)) / 2
        cam.set(Vector((-0.75, 0.85, 1.65)).lerp(Vector((-0.6, 1.0, 1.62)), smooth(u)), mid, 36)


class S08:
    """He takes the shining helmet from his head and lays it on the ground."""
    n = 120

    def setup(self, c):
        meeting_setup(c, self.n)

    def frame(self, c, f, u, cam, st):
        h = c["hector"]
        set_aside(h)
        hold_baby(c, "nurse")
        bend = ramp(u, 0.2, 0.55) - 0.6 * ramp(u, 0.75, 1.0)
        rotate(h, "spine", (1, 0, 0), 28 * bend)
        rotate(h, "chest", (1, 0, 0), 22 * bend)
        rotate(h, "neck", (1, 0, 0), 10 * bend)
        for s in "LR":
            rotate(h, f"{s}_thigh", (1, 0, 0), -18 * bend)
            rotate(h, f"{s}_shin", (1, 0, 0), 30 * bend)
        upd()
        fwd, lf = forward(h), left(h)
        spot = Vector((H_SPOT[0], H_SPOT[1], 0)) + fwd * 0.5 + Vector((0, 0, 0.19))
        hc = head_c(h)
        lift = ramp(u, 0.0, 0.18)                       # up off the head first
        down = ramp(u, 0.18, 0.58)                      # then down to the ground
        held = hc + Vector((0, 0, 0.16 * lift)) + fwd * 0.12 * lift
        pos = held.lerp(spot, down)
        if u > 0.0:
            move_helmet(h, pos)
        grip = 1.0 - ramp(u, 0.6, 0.75)
        if grip > 0.01:
            for s, sg in (("L", 1), ("R", -1)):
                rest = wpos(h, f"{s}_hand", tail=True)
                tgt = pos + lf * sg * 0.17 + Vector((0, 0, 0.05))
                reach(h, s, rest.lerp(tgt, grip * ramp(u, 0.0, 0.08)), pole_world=lf * sg + Vector((0, 0, -0.3)))
                hand.pose_hand(h, s, 0.3 + 0.3 * grip, spread=0.6 * grip)
        act(h, f, "beam", 0.7 * ramp(u, 0.45, 0.8), at=pos if u < 0.7 else head_c(c["astyanax"]), seed=1)
        if st.get("geo") is None:
            st["geo"] = (spot.copy(), fwd.copy(), lf.copy())
        sp, fw, lt = st["geo"]
        cam.set(sp + fw * 2.4 + lt * 0.9 + Vector((0, 0, 0.75)), sp + Vector((0, 0, 1.25 - 0.55 * down)) - fw * 0.3,
                30, focus=hc)


class S09:
    """He kisses his son, lifts him high and prays to Zeus. Low angle against the dusk sky."""
    n = 144

    def setup(self, c):
        meeting_setup(c, self.n, hrot=180)

    def frame(self, c, f, u, cam, st):
        h, b = c["hector"], c["astyanax"]
        set_aside(h)
        move_helmet(h, Vector((H_SPOT[0] - 0.35, H_SPOT[1] - 0.5, 0.2)))
        hc, fwd, lf = head_c(h), forward(h), left(h)
        kiss = bump(u, 0.12, 0.13)                       # he bows to kiss the crown of the boy's head
        rotate(h, "neck", (1, 0, 0), 9 * kiss)
        rotate(h, "head", (1, 0, 0), 17 * kiss)
        p = ramp(u, 0.27, 0.58)                          # then lifts him high
        low = hc + fwd * 0.2 + Vector((0, 0, -0.5))
        top = hc + fwd * 0.2 + Vector((0, 0, 0.36))
        tgt = low.lerp(top, p) + Vector((0, 0, 0.025 * math.sin(f * 0.35) * ramp(u, 0.6, 0.7)))
        reach(h, "L", tgt + lf * 0.1, pole_world=lf + fwd * 0.3)
        reach(h, "R", tgt - lf * 0.1, pole_world=-lf + fwd * 0.3)
        for s in "LR":
            hand.pose_hand(h, s, 0.55, spread=0.5)
        hands = (wpos(h, "L_hand", tail=True) + wpos(h, "R_hand", tail=True)) / 2
        reset_bones(b)
        baby_curl(b)
        spread = ramp(u, 0.5, 0.68)
        rotate(b, "L_upperarm", (0, 1, 0), 60 * spread)
        rotate(b, "R_upperarm", (0, 1, 0), -60 * spread)
        for s in "LR":
            hand.pose_hand(b, s, 0.4 - 0.3 * spread, spread=spread)
        put_baby(b, hands + Vector((0, 0, 0.03)), Vector((0, 0, 1)), fwd)
        look(h, head_c(b), ramp(u, 0.3, 0.55))
        act(b, f, "laugh", 0.8 * ramp(u, 0.55, 0.72), at=head_c(h) if u > 0.3 else None, seed=4)
        if u < 0.3:
            act(h, f, "tender", 0.9, seed=1)
            lids(h, 0.95 * ramp(kiss, 0.3, 0.7), 0.5 * ramp(kiss, 0.3, 0.7), -6)   # eyes closed for the kiss
        else:
            act(h, f, "beam", ramp(u, 0.35, 0.62), at=head_c(b), seed=1)
        cam.set((0.95, 4.6, 0.5), (hands + hc) / 2, 26, focus=hands)


class S10:
    """He gives the boy to his wife; smiling through her tears she takes him to her breast; he strokes her cheek."""
    n = 168

    def setup(self, c):
        meeting_setup(c, self.n, andro=("cradle", 5.0), nurse=("idle", 4.0), hrot=-100,
                      hspot=(A_SPOT[0] + 0.6, A_SPOT[1] + 0.26))      # room for the boy between them

    def lights(self):
        # the house fronts behind them were a flat navy wall: the low sun catches their upper storeys, so the
        # warm couple stands against warm light above and cool shadow below
        # (a soft-edged spot from high behind the camera: its lower edge is the line where the sun leaves the wall)
        ld = bpy.data.lights.new("shot_wallglow", "SPOT")
        ld.energy, ld.color = WALL_GLOW, (1.0, 0.52, 0.26)
        ld.spot_size, ld.spot_blend = math.radians(34), 0.5
        ld.volume_factor = 0.0
        ld.use_shadow = False
        ob = link(bpy.data.objects.new("shot_wallglow", ld))
        ob.location = Vector((-7.0, 2.0, 14.0))
        ob.rotation_euler = (Vector((-7.0, -12.0, 6.5)) - ob.location).to_track_quat("-Z", "Y").to_euler()
        ob.scale = (2.6, 1.0, 1.0)           # the cone stretched sideways: a band along the houses, not a round pool

    def frame(self, c, f, u, cam, st):
        h, a, b = c["hector"], c["andromache"], c["astyanax"]
        # the nurse has no part here, and from where the camera looks she only peeked in at the frame's edge
        c["nurse"]["rig"].location = (0, 0, -50)
        # the cradle clip carries a baby the real way, leaning back with the hips forward: on her that read as
        # pregnant, so bring her upper body forward over her hips (before her holds are worked out below)
        rotate(a, "spine", (1, 0, 0), CRADLE_LEAN)
        rotate(a, "chest", (1, 0, 0), CRADLE_LEAN * 0.5)
        set_aside(h)
        move_helmet(h, Vector((H_SPOT[0] - 0.35, H_SPOT[1] - 0.5, 0.2)))
        if st.get("h0") is None:
            st["h0"] = h["rig"].location.copy()
            d = Vector((a["rig"].location.x - h["rig"].location.x, a["rig"].location.y - h["rig"].location.y, 0))
            st["step"] = d.normalized() * 0.3
        h["rig"].location = st["h0"] + st["step"] * ramp(u, 0.46, 0.6)   # he steps in to her (feet are out of frame)
        upd()
        hc, fwd, lf = head_c(h), forward(h), left(h)
        # where she will hold him: her cradling arms as the clip has them, fixed once relative to her chest, so
        # her receiving reach (which moves those arms) cannot jolt him
        reset_bones(b)
        baby_curl(b)
        ch_m = a["rig"].matrix_world @ a["rig"].pose.bones["chest"].matrix
        if st.get("cradle") is None:
            cp, cu, cf = cradle_pose(a)
            inv = ch_m.inverted()
            st["cradle"] = (inv @ cp, inv.to_3x3() @ cu, inv.to_3x3() @ cf)
        lp, lu, lfac = st["cradle"]
        c_pel, c_up, c_face = ch_m @ lp, (ch_m.to_3x3() @ lu).normalized(), (ch_m.to_3x3() @ lfac).normalized()
        # where he holds him: upright against his chest, low enough that the boy's head is below her face
        h_pel, h_up, h_face = hc + fwd * 0.28 + Vector((0, 0, -0.74)), Vector((0, 0, 1)), fwd
        # the pass, designed rather than slerped (the two holds are nearly 180 degrees apart, and a slerp
        # flipped direction mid-way): he tips the boy back first, then lowers him into her arms
        p = ramp(u, 0.1, 0.38)
        r = ramp(u, 0.1, 0.22)          # tipped back early, so his head is never up in front of her face
        pel = h_pel.lerp(c_pel, p) + Vector((0, 0, 0.04 * math.sin(math.pi * p)))
        up = h_up.lerp(c_up, r).normalized()
        face_d = h_face.lerp(c_face, r)
        if face_d.length < 1e-3:
            face_d = c_face
        if u >= 0.5:
            # in the close two-shot she holds him lower, so his raised feet are not up at her chin (the drop
            # happens on the cut, so it never shows)
            pel = pel + Vector((0, 0, -BABY_DROP))
        put_baby(b, pel, up, face_d)
        upd()
        for s in "LR":
            hand.pose_hand(b, s, 0.35)
        held = 1 - ramp(u, 0.34, 0.48)                   # his hands under the boy's arms until she has him
        if held > 0.001:
            bc, bl = wpos(b, "chest"), left(b)
            for s, sg in (("L", 1), ("R", -1)):
                rest = wpos(h, f"{s}_hand", tail=True)
                reach(h, s, rest.lerp(bc + bl * sg * 0.085, held), pole_world=lf * sg + Vector((0, 0, -0.5)))
                hand.pose_hand(h, s, 0.3 + 0.25 * held, spread=0.5 * held)
        recv = ramp(u, 0.04, 0.22) * (1 - ramp(u, 0.36, 0.5))   # her arms open to take him, then close round him
        if recv > 0.001:
            under = wpos(b, "pelvis") + Vector((0, 0, -0.06))
            back = wpos(b, "chest") - forward(b) * 0.07
            for s, tgt in (("R", under), ("L", back)):
                rest = wpos(a, f"{s}_hand", tail=True)
                reach(a, s, rest.lerp(tgt, recv), pole_world=Vector((0, 0, -1)) + left(a) * (1 if s == "L" else -1))
        for s in "LR":
            hand.pose_hand(a, s, 0.45 - 0.15 * recv, spread=0.3 + 0.4 * recv)
        # then he strokes her cheek, and she leans into his hand
        ac = head_c(a)
        toward = (hc - ac).normalized()
        q = ramp(u, 0.56, 0.78)
        if q > 0:
            # his left hand to her right cheek, the side the camera sees: palm just off the cheek, fingers to the temple
            stroke = 0.012 * math.sin((u - 0.78) * 40) * ramp(u, 0.78, 0.84)
            her_right = -left(a)
            R_ = a["F"].R
            cheek = ac + her_right * (R_ * 0.95 + 0.018) + toward * R_ * 0.3 + Vector((0, 0, -0.075 + stroke))
            rest = wpos(h, "L_hand", tail=True)
            rotate(h, "chest", (1, 0, 0), 8 * q)       # lean in so the reach is not at full stretch
            reach(h, "L", rest.lerp(cheek, q), pole_world=Vector((0, 0, -1)) + lf * 0.6,
                  hand_dir=Vector((0, 0, 1)) - toward * 0.25)
            hand.pose_hand(h, "L", 0.2, spread=0.4)
            rotate(a, "head", toward.cross(Vector((0, 0, 1))).normalized(), 7 * ramp(u, 0.74, 0.86))
        bh = head_c(b)
        to_boy = ramp(u, 0.2, 0.32) * (1 - ramp(u, 0.6, 0.72))   # both look down at him, then at each other
        look(a, bh if to_boy > 0.5 else hc, 0.9)
        look(h, bh if to_boy > 0.5 else ac, 0.8)
        if u < 0.25:
            act(a, f, "plead", 0.5, at=bh, seed=2)
        else:
            act(a, f, "tender", 0.7 + 0.3 * ramp(u, 0.4, 0.6), at=bh if to_boy > 0.5 else hc, seed=2)
        act(h, f, "tender", 0.8, at=bh if to_boy > 0.5 else ac, seed=1)
        act(b, f, "smile", 0.5 * ramp(u, 0.4, 0.55), at=ac, seed=4)
        # the camera looks from where both of them face, so both faces read (the mocap turns their bodies well
        # off the way their rigs are placed: framed from the side of the line between them, as before, the
        # handoff showed the back of her veil and the close shot both their backs). Wide while the boy passes
        # between them, then at u = 0.5 a cut in along the same axis to the close two-shot for the caress.
        if st.get("view") is None:
            v = body_facing(h) + body_facing(a)
            if v.length < 0.3:                          # facing square on: fall back to the town side
                dh = ac - hc
                dh.z = 0
                v = Vector((-dh.y, dh.x, 0))
                if v.y > 0:
                    v = -v
            st["view"] = v.normalized().freeze()
        view = Vector(st["view"])
        mid = (hc + ac) / 2
        if u < 0.5:
            push = ramp(u, 0.0, 0.5)
            loc = mid + view * (2.0 - 0.25 * push) + Vector((0, 0, -0.04))
            cam.set(loc, mid.lerp(bh, 0.4) + Vector((0, 0, -0.05)), 35, focus=ac)
        else:
            if not st.get("cut"):
                st["cut"] = (mid + view * 1.25 + Vector((0, 0, -0.02))).freeze()
                cam.aim = None
            cam.set(Vector(st["cut"]) - view * 0.15 * ramp(u, 0.5, 1.0), mid + Vector((0, 0, -0.06)), 42, focus=ac)


class S11:
    """Hector sets the helmet back on his head."""
    n = 96

    def setup(self, c):
        meeting_setup(c, self.n, hrot=-80)

    def frame(self, c, f, u, cam, st):
        h = c["hector"]
        set_aside(h)
        hold_baby(c, "nurse")
        hc, lf = head_c(h), left(h)
        down = ramp(u, 0.1, 0.65)
        pos = hc + Vector((0, 0, 0.3 * (1 - down)))
        move_helmet(h, pos)
        grip = 1.0 - ramp(u, 0.68, 0.85)
        for s, sg in (("L", 1), ("R", -1)):
            rest = wpos(h, f"{s}_hand", tail=True)
            tgt = pos + lf * sg * 0.19 + Vector((0, 0, -0.02))
            reach(h, s, rest.lerp(tgt, grip), pole_world=lf * sg + Vector((0, 0, -0.5)))
            hand.pose_hand(h, s, 0.3 + 0.3 * grip, spread=0.6 * grip)
        act(h, f, "grave", ramp(u, 0.3, 0.8), seed=1)
        cam.set(Vector((-0.55, 2.8, 1.45)).lerp(Vector((-0.4, 2.75, 1.5)), smooth(u)), hc, 35)


class S12:
    """She goes home, turning again and again to look back. Hector watches from the gate."""
    n = 168

    def setup(self, c):
        h, a, nu = c["hector"], c["andromache"], c["nurse"]
        clip(h, "watch", 4.0, self.n)
        clip(a, "walk", n=self.n, speed=0.55, loop=True)
        clip(nu, "walk", n=self.n, speed=0.55, only=LEGS, loop=True)
        clip(nu, "cradle", 5.0, self.n, only=UPPER)
        bpy.context.scene.frame_set(1)
        place(h, (0.6, 4.3), 0)
        place(a, (-0.7, 0.2), 4)
        place(nu, (-1.4, -1.6), 6)
        c["astyanax"]["rig"].rotation_mode = "QUATERNION"

    def frame(self, c, f, u, cam, st):
        h, a, nu = c["hector"], c["andromache"], c["nurse"]
        hold_baby(c, "nurse")
        back = max(bump(u, 0.3, 0.16), bump(u, 0.72, 0.16))
        # Hector is behind her on her left: twist the body that way so the veil turns with her
        rotate(a, "spine", (0, 0, 1), 30 * back)
        rotate(a, "chest", (0, 0, 1), 40 * back)
        look(a, head_c(h), 0.95 * back)
        act(a, f, "plead", 0.8, at=head_c(h) if back > 0.3 else None, seed=2)
        act(h, f, "grave", 0.7, at=head_c(a), seed=1)
        look(h, head_c(a), 0.6)
        # behind Hector's shoulder, a long lens that holds her face as she turns back
        ah = head_c(a)
        cam.set(Vector((1.75, 5.5, 1.6)).lerp(Vector((1.65, 5.35, 1.58)), smooth(u)), ah + Vector((0, 0, -0.25)),
                lerp(50, 85, smooth(u)), focus=ah, fstop=2.0)


SHOTS = [S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12]
ARMED = {1, 2, 3, 4, 5, 6, 12}                 # shots where Hector still carries spear and shield


# ---------------------------------------------------------------- run

def animate(i, c, cam):
    scene = bpy.context.scene
    shot = SHOTS[i - 1]()
    clear_anim(c, cam)
    shot.setup(c)
    cm, st = Cam(cam), {}
    for f in range(1, shot.n + 1):
        scene.frame_set(f)
        restore_props(c["hector"])
        u = (f - 1) / (shot.n - 1)
        default_hands(c, f, i in ARMED)
        shot.frame(c, f, u, cm, st)
        key_all(c, cam, f)
        if f == 1:
            light_rig(cam.location, cm.aim, 1.0)
            if hasattr(shot, "lights"):          # a shot's own extra lights (named shot_*, so the next rig clears them)
                shot.lights()
    scene.frame_start, scene.frame_end = 1, shot.n
    return shot.n


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    only = [int(v) for v in argv[argv.index("--only") + 1].split(",")] if "--only" in argv else list(range(1, 13))
    preview = "--preview" in argv
    samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else (6 if preview else 32)
    res = tuple(int(v) for v in argv[argv.index("--res") + 1].split("x")) if "--res" in argv else \
        ((640, 360) if preview else (1920, 1080))
    scene = lib.reset()
    stage.build_set(fog=float(argv[argv.index("--fog") + 1]) if "--fog" in argv else 0.002)
    toon_on = "--no-toon" not in argv           # the cartoon pass (toon.py): eyes, skin, hair, mouths, lamps
    if toon_on:
        import toon
        importlib.reload(toon)
        toon.install(cast)
    c = cast.build_cast(xs=(0, 0, 0, 0))
    print("SURFACE DETAIL", surface.enrich_materials(list(bpy.data.objects)), flush=True)
    if toon_on:
        toon.apply(c, scene)
    upd()
    stash_props(c)
    stash_faces(c)
    if "--pathtrace" in argv:                   # Cycles ("--cycles" collides with Blender's own options)
        stage.setup_cycles(scene, samples, res)
    else:
        stage.setup_render(scene, samples, res)
    scene.render.fps = FPS
    scene.render.image_settings.file_format = "PNG"
    cd = bpy.data.cameras.new("cam")
    cd.clip_start, cd.clip_end = 0.03, 9000
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    base = os.path.join(ROOT, "renders", argv[argv.index("--out") + 1] if "--out" in argv else
                        ("anim_preview" if preview else "anim"))
    for i in only:
        t = time.time()
        stage.set_time((i - 1) / 11)            # the sun sinks across the twelve shots
        if toon_on:
            toon.per_frame(c, scene)            # the lamps come up as it sinks
        n = animate(i, c, cam)
        print(f"ANIMATED {i}: {n} frames in {time.time() - t:.0f} s", flush=True)
        if "--no-cloth" not in argv:
            t = time.time()
            add_cloth(c, n)
            for f in range(1, n + 1):                   # run the sim in order, so renders can skip frames
                scene.frame_set(f)
            print(f"CLOTH {i}: {time.time() - t:.0f} s", flush=True)
        if "--no-render" in argv:
            continue
        out = os.path.join(base, f"shot_{i:02d}")
        os.makedirs(out, exist_ok=True)
        scene.render.filepath = os.path.join(out, "")
        scene.frame_step = 2 if preview else 1
        if "--range" in argv:
            scene.frame_start, scene.frame_end = (int(v) for v in argv[argv.index("--range") + 1].split(","))
        t = time.time()
        bpy.ops.render.render(animation=True)
        print(f"RENDERED {i} in {time.time() - t:.0f} s", flush=True)
    if "--no-save" not in argv:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "anim.blend"))


if __name__ == "__main__":
    main()
