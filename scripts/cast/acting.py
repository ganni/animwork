"""Acting for the sculpted cast: what a face does and where it looks, written as beats on a timeline, and the shots
staged for it. Everything is a function of the frame number, so any frame can be posed by itself.

The rules the shots follow: the eyes go first and the head comes after; a blink covers a change of thought; a
thought is held before the next one; the sun is behind them.
"""
import bpy, math
import numpy as np
from mathutils import Matrix, Vector
import anim, hand, shots
import sculpt as S
import sculpt_shot as SS
from anim import baby_curl, body_facing, head_c, put_baby, reset_bones, rotate, set_aside, upd, wpos
from lib import smooth

PRE = dict(andromache="andx_", hector="hecx_", astyanax="astx_")
UP = Vector((0, 0, 1))


def e(f, a, b):
    """0 before frame a, 1 after b, eased."""
    return smooth(max(0.0, min(1.0, (f - a) / max(b - a, 1e-6))))


def beats(f, *keys):
    """A value along (frame, value) beats, eased between them."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if f <= b:
            return x + (y - x) * e(f, a, b)
    return keys[-1][1]


def blink(f, *at):
    """Lid closure for blinks centred on the given frames: shut in 3 frames, open again in 5."""
    k = 0.0
    for t in at:
        k = max(k, 1 - (t - f) / 3 if f <= t else 1 - (f - t) / 5)
    return smooth(max(0.0, min(1.0, k)))


class Actor:
    def __init__(self, c, who):
        self.ch, self.pre, self.who = c[who], PRE[who], who
        self.new = self.ch["new"]
        self.rig = self.ch["rig"]
        self.face = self.new[self.pre + "bust"]

    def at(self, x, y, z):
        """A point of the face, in sculpt units, in the world."""
        return SS.face_point(self.rig, x, y, z, self.pre)

    def dir(self, x, y, z):
        return (SS.head_matrix(self.rig).to_3x3() @ Vector((x, y, z))).normalized()

    @property
    def eyes(self):
        return self.at(0, -7.5, 0)

    def turn(self, target, amount=0.85):
        """Turn the head, sharing a little of it with the chest so the neck does not do it alone."""
        shots.look(self.ch, target, amount)

    def feel(self, f, look, close=0.0, **E):
        """Expression and gaze for frame f, keyed."""
        pitch = SS.aim_eyes(self.rig, self.new, look, pre=self.pre)
        want = dict(S.NEUTRAL, **E)
        want["up"] -= 0.35 * min(1.0, max(0.0, pitch / 22.0))           # the upper lids follow the eyes down
        S.set_face(self.face, dict(want, close=close))
        for kb in self.face.data.shape_keys.key_blocks[1:]:
            kb.keyframe_insert("value", frame=f)
        for s in "LR":
            self.new[self.pre + "eye" + s].keyframe_insert("rotation_euler", frame=f)
        lash, brim = self.new.get(self.pre + "lashes"), self.new.get(self.pre + "brim")
        if lash and "follow" in lash.modifiers:
            shut = lash.modifiers["follow"].node_group.nodes.get("shut")
            if shut:                                    # (the boy's were made before lashes could fold)
                shut.outputs[0].default_value = close
                shut.outputs[0].keyframe_insert("default_value", frame=f)
        if brim:                                        # no water stands on a closed eye
            brim.hide_render = close > 0.6
            brim.keyframe_insert("hide_render", frame=f)

    def breathe(self, f, rate=78, deep=1.0, phase=0.0):
        k = math.sin(2 * math.pi * f / rate + phase)
        rotate(self.ch, "chest", (1, 0, 0), -0.9 * deep * k)
        for s, sg in (("L", 1), ("R", -1)):
            rotate(self.ch, f"{s}_clav", (0, 1, 0), -0.8 * sg * deep * k)

    def hand_to(self, side, wrist, fingers, palm, blend=1.0, pole=(0, 0, -1)):
        """Bring a hand to a place: its wrist there, its fingers pointing one way, its palm facing another."""
        rest = wpos(self.ch, f"{side}_hand")
        d0 = (wpos(self.ch, f"{side}_hand", tail=True) - rest).normalized()
        d = d0.lerp(Vector(fingers).normalized(), blend).normalized()
        shots.reach(self.ch, side, rest.lerp(Vector(wrist), blend), pole_world=pole, hand_dir=d)
        if blend < 0.02:
            return
        pb = self.rig.pose.bones[f"{side}_hand"]
        M3 = self.rig.matrix_world.to_3x3()
        R = M3 @ pb.matrix.to_3x3() @ pb.bone.matrix_local.to_3x3().inverted()
        now = (R @ Vector((-1 if side == "L" else 1, 0, 0))).normalized()
        want = Vector(palm)
        want = (want - d * want.dot(d)).normalized()
        now = (now - d * now.dot(d)).normalized()
        ang = now.angle(want, 0.0)
        if now.cross(want).dot(d) < 0:
            ang = -ang
        # half of the turn comes from the forearm, as it does in a real arm
        axis = (M3.inverted() @ d).normalized()
        h = pb.matrix.translation.copy()
        pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(ang * blend, 4, axis) @ Matrix.Translation(-h) @ pb.matrix
        upd()


def stand(ch, xy, toward, swing=0.0):
    """Stand a character at xy, its chest facing `toward`, turned `swing` degrees from there."""
    t = Matrix.Rotation(math.radians(swing), 3, "Z") @ Vector((toward[0], toward[1], 0))
    anim.place(ch, xy, math.degrees(math.atan2(t.x, -t.y)))


def chest_at(ch, xy, st, sway=0.15):
    """Shift a character so the chest stands over xy, leaving a little of the clip's own sway."""
    p, key = wpos(ch, "chest"), "chest_" + ch["rig"].name
    d = Vector((xy[0] - p.x, xy[1] - p.y, 0))
    st.setdefault(key, d.copy())
    ch["rig"].location = ch["rig"].location + d.lerp(st[key], sway)
    upd()


def plant(ch):
    """Both soles flat, and the lower one on the ground (the clips leave the toes hanging)."""
    rig = ch["rig"]
    for s in "LR":
        pb = rig.pose.bones[f"{s}_foot"]
        R0 = pb.bone.matrix_local.to_3x3()
        toe = pb.matrix.to_3x3() @ R0.inverted() @ Vector((0, -1, 0))
        yaw = Matrix.Rotation(math.atan2(toe.x, -toe.y), 3, "Z")
        pb.matrix = Matrix.Translation(pb.matrix.translation) @ (yaw @ R0).to_4x4()
        upd()
    rest = rig.data.bones["L_foot"].head_local.z
    rig.location.z += rest - min(wpos(ch, "L_foot").z, wpos(ch, "R_foot").z)
    upd()


def ground_helmet(h, at, st, toward=0.0):
    """Set the helmet down on the stones at `at`. Call it when his pose is final: it hangs from his head bone, so its
    place in the world has to be worked back from there."""
    upd()
    if st.get("helmet") is None:
        c = head_c(h)
        turn = Matrix.Rotation(math.radians(toward), 4, "Z") @ Matrix.Rotation(math.radians(-6), 4, "X")
        M = {ob: turn @ Matrix.Translation(-c) @ ob.matrix_world for ob in h["helmet"]}
        low = min((M[ob] @ v.co).z for ob in h["helmet"] if "helmet" in ob.name for v in ob.data.vertices)
        st["helmet"] = {ob: Matrix.Translation((at[0], at[1], -low)) @ m for ob, m in M.items()}
    for ob, m in st["helmet"].items():
        ob.matrix_world = m
    upd()


# ---------------------------------------------------------------- the shots

INTO = math.radians(205)                                    # the camera looks this way, a little to the left of the sun
AHEAD = Vector((math.cos(INTO), math.sin(INTO), 0))
RIGHT = Vector((AHEAD.y, -AHEAD.x, 0))
SPOT = Vector((-0.2, 1.5, 0))


def backlight(at, fill=1.0, rim=1.0, side=-1.7, glint=0.35):
    """The low sun is behind them. Their faces are lit by what the sunlit wall and paving throw back: one big warm
    soft light from the front, high on one side so the faces keep their modelling."""
    O = bpy.data.objects
    bpy.data.objects.remove(O["shot_key"])
    r = O["shot_rim"].data                                  # a hard edge on hair turns to white specks: keep it soft
    r.energy, r.specular_factor = r.energy * 0.7 * rim, 0.15
    O["sun"].data.specular_factor = 0.35
    # the light is behind them, so expose for the faces and let the evening glow
    O["sun"].data.energy *= 1.6
    s = bpy.context.scene
    s.view_settings.exposure = 0.38
    s.eevee.shadow_ray_count = 3                            # the big soft light's shadow was grain on her neck
    b = O["shot_fill"]
    O["shot_eye"].data.energy *= glint * 2.5                # a point of light in the eyes; more of it makes skin look wet
    b.location = Vector(at) - AHEAD * 2.6 + RIGHT * side + UP * 1.1
    b.rotation_euler = (Vector(at) - b.location).to_track_quat("-Z", "Y").to_euler()
    b.data.energy, b.data.size, b.data.color = 70 * fill, 2.2, (1.0, 0.80, 0.62)
    b.data.use_shadow, b.data.specular_factor = True, 0.6
    # it is for the people: on the paving it made a pool, like a stage
    skip = bpy.data.collections.get("not_filled") or bpy.data.collections.new("not_filled")
    for n in ("court", "troy_hill", "troy_pebbles"):
        if n in O and n not in skip.objects:
            skip.objects.link(O[n])
    b.light_linking.receiver_collection = O["shot_rim"].light_linking.receiver_collection = skip
    for co in skip.collection_objects:
        co.light_linking.link_state = "EXCLUDE"


class S10:
    """Against the sunset he gives her the boy. She bends over him; then she looks up, and Hector's hand finds her
    cheek. She leans into it and shuts her eyes."""
    n, cut = 216, 92

    def setup(self, c):
        # (not the cradling clip: it leans back against the boy's weight before she has him)
        anim.meeting_setup(c, self.n, andro=("idle", 4.0), nurse=("idle", 4.0))
        self.h, self.a, self.b = (Actor(c, k) for k in ("hector", "andromache", "astyanax"))
        # facing each other across the frame, both opened a little toward the camera
        stand(c["hector"], SPOT - RIGHT * 0.35, RIGHT, -20)
        stand(c["andromache"], SPOT + RIGHT * 0.35, -RIGHT, 38)
        self.home = {k: c[k]["rig"].location.copy() for k in ("hector", "andromache")}
        for n, o in self.a.new.items():
            if n.startswith("andx_tear"):              # the drop itself was one white pixel; its wet track is enough
                o.hide_render = True

    def lights(self):
        backlight(SPOT + UP * 1.5, rim=2.2)

    def sits(self, a):
        """The boy on her arm: sitting, his side against her, turned to look out over her elbow."""
        fwd, lf = body_facing(a), anim.left(a)
        return wpos(a, "chest") + fwd * 0.18 + lf * 0.07 - UP * 0.26, UP - fwd * 0.12 + lf * 0.05, fwd * 0.75 + lf * 0.65

    def frame(self, c, f, u, cam, st):
        H, A, B = self.h, self.a, self.b
        h, a, b = H.ch, A.ch, B.ch
        close = f > self.cut
        c["nurse"]["rig"].location = (0, 0, -50)
        for k, s in (("hector", 1), ("andromache", -1)):
            c[k]["rig"].location = self.home[k] + RIGHT * s * 0.03 * e(f, 30, 60)
        upd()
        # she leans in to take him, his weight comes onto her and she settles back a little under it, then bows over him
        lean = beats(f, (1, 3), (26, 13), (44, 13), (72, -4), (92, -2), (104, 5), (120, 5), (150, 6))
        for bone, share in (("spine", 0.6), ("chest", 0.4)):
            rotate(a, bone, (1, 0, 0), lean * share)
            rotate(h, bone, (1, 0, 0), beats(f, (1, 0), (34, 8), (48, 8), (76, 0)) * share)
        H.breathe(f, 92)
        A.breathe(f, 74, phase=1.0)
        plant(h)
        plant(a)
        set_aside(h)                                   # his shield lies on the stones behind them, the helmet by it
        h["shield"].matrix_world = Matrix.Translation(SPOT + AHEAD * 1.9 - RIGHT * 1.55 + UP * 0.014)
        h["spear"].matrix_world = Matrix.Translation((0, 0, -30))
        q = e(f, 124, 160)                             # reaching out, his shoulder comes round and he leans in
        for bone, twist, bend in (("spine", 8, 5), ("chest", 13, 7)):
            rotate(h, bone, (0, 0, 1), twist * q)
            rotate(h, bone, (1, 0, 0), bend * q)
        if close:                                      # feet are out of frame: how near they stand is set at the chest
            chest_at(h, SPOT - RIGHT * (0.21 - 0.03 * q), st)
            chest_at(a, SPOT + RIGHT * (0.2 - 0.06 * q), st)

        # ---- the boy goes from his father's chest to his mother's arms
        reset_bones(b)
        baby_curl(b)
        chest = a["rig"].matrix_world @ a["rig"].pose.bones["chest"].matrix
        if st.get("cradle") is None:                   # where her arms hold him, fixed to her chest
            p, up, face = self.sits(a)
            i = chest.inverted()
            st["cradle"] = (i @ p, i.to_3x3() @ up, i.to_3x3() @ face)
        p, up, face = st["cradle"]
        p1, up1, face1 = chest @ p, chest.to_3x3() @ up, chest.to_3x3() @ face
        hc, fwd = head_c(h), body_facing(h)
        p0 = hc + fwd * 0.25 + Vector((0, 0, -0.62))
        k, r = e(f, 16, 56), e(f, 14, 42)
        pel = p0.lerp(p1, k) + UP * 0.05 * math.sin(math.pi * k)
        put_baby(b, pel, UP.lerp(up1.normalized(), r), fwd.lerp(face1.normalized(), r))
        upd()
        for s in "LR":
            hand.pose_hand(b, s, 0.35 + 0.1 * math.sin(f * 0.07 + (s == "L")))
        held = 1 - e(f, 50, 74)
        if held > 0.001:
            bc, bl = wpos(b, "chest"), anim.left(b)
            for s, sg in (("L", 1), ("R", -1)):
                rest = wpos(h, f"{s}_hand", tail=True)
                away = (body_facing(h) * 0.16 + anim.left(h) * sg * 0.14) * 4 * held * (1 - held)     # round his body, not through it
                shots.reach(h, s, rest.lerp(bc + bl * sg * 0.1, held) + away, pole_world=anim.left(h) * sg + Vector((0, 0, -0.6)))
                hand.pose_hand(h, s, 0.3 + 0.2 * held, spread=0.5 * held)
        # she takes him under the seat with her left arm and round the back with her right, and keeps him there
        recv = 0.35 + 0.65 * e(f, 4, 30)
        bf, bl, seat, back = anim.forward(b), anim.left(b), wpos(b, "pelvis"), wpos(b, "chest")
        af, al = body_facing(a), anim.left(a)
        A.hand_to("L", seat - UP * 0.075 + al * 0.07 - af * 0.03, -al + af * 0.35 - UP * 0.05, UP, recv, pole=al - UP * 0.8 - af * 0.4)
        A.hand_to("R", back - bf * 0.085 - al * 0.06 - UP * 0.02, al * 0.6 + UP * 0.55 + af * 0.3, bf, recv, pole=-al - UP * 0.7)
        hand.pose_hand(a, "L", 0.3, spread=0.4)
        hand.pose_hand(a, "R", 0.28, spread=0.5)

        # ---- the boy: one hand on his father's arm until he is lifted away, then reaching after him, then down in his
        # lap; the other finds his mother's dress and holds on. His head goes where he looks, and his feet are never still
        gone = e(f, 34, 62)
        me, lap = wpos(b, "chest"), wpos(b, "pelvis") + bf * 0.14 + UP * 0.07
        out = me + (wpos(h, "chest") - me).normalized() * 0.2 + bf * 0.03 + UP * 0.02
        near_ = me + bf * 0.13 - bl * 0.05 - UP * 0.05
        rh = near_.lerp(out, gone).lerp(lap - bl * 0.03, e(f, 78, 112))
        rh += UP * 0.012 * math.sin(f * 0.21) + bl * 0.01 * math.sin(f * 0.13)
        shots.reach(b, "R", rh, pole_world=-bl - UP * 0.8)
        hand.pose_hand(b, "R", beats(f, (1, 0.45), (34, 0.4), (62, 0.12), (84, 0.2), (112, 0.42)), spread=0.35 * gone)
        dress = me + bf * 0.13 + bl * 0.13 + UP * 0.02          # where her dress is, just in front of his shoulder
        lh = (me + bf * 0.15 + bl * 0.05 - UP * 0.03).lerp(dress, e(f, 30, 66))
        shots.reach(b, "L", lh, pole_world=bl - UP * 0.8)
        hand.pose_hand(b, "L", beats(f, (1, 0.3), (40, 0.12), (66, 0.7)), spread=0.3 * (1 - e(f, 50, 66)))
        for s, w, ph in (("L", 0.19, 0.0), ("R", 0.23, 1.9)):
            rotate(b, f"{s}_shin", (1, 0, 0), 9 * math.sin(f * w + ph) * (0.4 + 0.6 * math.sin(f * 0.05 + ph) ** 2))
            rotate(b, f"{s}_foot", (1, 0, 0), 12 * math.sin(f * w + ph + 0.9))
        B.turn(H.eyes.lerp(A.eyes, e(f, 64, 86)) - UP * 0.1, 0.36)     # (his eyes go the rest of the way up)

        # ---- heads: she is lost in the boy, then finds his eyes; he has been watching her
        boy = B.eyes
        # her head only goes part of the way down to him; her eyes do the rest
        low = A.eyes + ((boy - A.eyes).normalized() + body_facing(a) * 0.9 + anim.left(a) * 0.25) * 0.5
        him = H.eyes
        A.turn((him - UP * 0.05).lerp(low, e(f, 8, 34)) if f < 100 else low.lerp(him, e(f, 124, 148)),
               0.8 - 0.14 * e(f, 124, 148) - 0.2 * e(f, 172, 204))     # her eyes do the rest; and shut, her head comes down
        H.turn(boy.lerp(A.eyes, e(f, 58, 84)) + UP * 0.04, 0.8)
        lean = e(f, 169, 197)
        rotate(a, "head", (a["rig"].matrix_world.to_3x3().inverted() @ -AHEAD), 0)
        axis = a["rig"].matrix_world.to_3x3().inverted() @ A.dir(0, -1, 0)
        rotate(a, "head", axis, -8.0 * lean)
        rotate(h, "head", h["rig"].matrix_world.to_3x3().inverted() @ RIGHT.cross(UP), -5.0 * e(f, 176, 206))

        # ---- his hand comes up to her cheek
        q = e(f, 110, 144)                             # up from his side while it is still out of frame
        near = e(f, 130, 176)                          # and then slowly to her: any faster and he grabs her
        if q > 0:
            # the heel of the hand under her jaw, the fingers long over her ear, the thumb on her cheek: held any
            # higher the hand hides the face it is there to touch
            out, back = A.dir(0.96, 0.28, -0.1).normalized(), A.dir(0.3, 0.52, 0.8)
            palm = A.at(6.2, -1.4, -7.4) + out * (0.019 + 0.05 * (1 - near)) - (UP * 0.17 + RIGHT * 0.07) * (1 - near)
            H.hand_to("R", palm - back * 0.085 + out * 0.012, back, -out, q, pole=-UP - AHEAD * 0.35)
            stroke = math.sin((f - 176) * 0.16) * e(f, 176, 184)
            hand.pose_hand(h, "R", 0.3, thumb=0.1 + 0.12 * stroke, spread=0.35 + 0.25 * near,
                           fingers=[0.3 - near * k for k in (0.25, 0.2, 0.14, 0.06)])
            if f in (145, 177):
                print("REACH", f, "short by", round((wpos(h, "R_hand") - (palm - back * 0.085 + out * 0.012)).length, 3), flush=True)

        ground_helmet(h, SPOT + AHEAD * 0.75 - RIGHT * 1.1, st, 40)

        # ---- faces
        s = e(f, 116, 124)                            # her eyes lift eight frames before her head
        A.feel(f, him.lerp(boy, e(f, 4, 16)) if f < 100 else boy.lerp(him, s),
               close=max(blink(f, 6, 58, 118, 150), 0.97 * e(f, 177, 191)),
               smile=beats(f, (1, 0.0), (40, 0.15), (76, 0.45), (112, 0.4), (138, 0.0), (164, 0.05), (196, 0.5)),
               brow_in=beats(f, (1, 0.7), (60, 0.35), (112, 0.4), (140, 0.95), (180, 0.8), (210, 0.6)),
               brow_up=beats(f, (1, 0.1), (120, 0.0), (140, 0.25), (190, 0.05)),
               part=beats(f, (1, 0.02), (118, 0.02), (140, 0.12), (166, 0.14), (190, 0.03)),
               droop=beats(f, (1, 0.1), (130, 0.12), (150, 0.2)), lo=beats(f, (1, 0.95), (112, 0.95), (140, 0.66)))
        H.feel(f, boy.lerp(A.eyes, e(f, 50, 58)), close=blink(f, 52, 104, 146, 196),
               smile=beats(f, (1, 0.25), (70, 0.3), (130, 0.1), (190, 0.35)),
               brow_in=beats(f, (1, 0.3), (80, 0.6), (150, 0.9)), brow_up=0.05,
               up=beats(f, (1, 1.0), (150, 0.92), (200, 0.75)), lo=beats(f, (1, 0.95), (180, 0.78)), droop=0.08)
        B.feel(f, H.eyes.lerp(A.eyes, e(f, 60, 70)), close=blink(f, 26, 88, 140), smile=beats(f, (1, 0.35), (34, 0.5), (60, 1.0)),
               part=beats(f, (1, 0.1), (90, 0.04)))

        if not close:
            loc = SPOT - AHEAD * (4.3 - 0.25 * e(f, 1, self.cut)) + UP * 1.0
            cam.set(loc, SPOT + UP * 0.93, 37, focus=A.eyes, fstop=4.0)
        else:
            if not st.get("cut"):
                st["cut"], cam.aim = True, None
            mid = SPOT + UP * 1.6 + RIGHT * 0.03
            cam.set(mid - AHEAD * (1.86 - 0.2 * e(f, self.cut, self.n)) - UP * 0.02, mid, 52, focus=A.eyes, fstop=2.8)


class S04:
    """She begs him to stay: over his shoulder, the sun behind her. She searches his face, starts to say it, cannot;
    she looks down at the boy; and back up, asking."""
    n = 156

    def setup(self, c):
        anim.meeting_setup(c, self.n, andro=("idle", 4.0), nurse=("idle", 4.0))
        self.h, self.a = Actor(c, "hector"), Actor(c, "andromache")
        stand(c["andromache"], SPOT, -AHEAD, 14)
        stand(c["hector"], SPOT - AHEAD * 0.62 - RIGHT * 0.52, AHEAD + RIGHT * 0.5, 0)
        self.home = {k: c[k]["rig"].location.copy() for k in ("hector", "andromache")}
        for n, o in self.a.new.items():
            if "tear" in n:                            # she has not wept yet
                o.hide_render = True

    def lights(self):
        # her light comes from the left, the side she turns to, past Hector's back: from in front it flattened her, and
        # with nothing but the sky to light her she went grey
        backlight(SPOT + UP * 1.5, 0.9, side=2.3, glint=0.05)
        at, f = SPOT + UP * 1.52, bpy.data.objects["shot_fill"]
        f.location = at - AHEAD * 1.25 - RIGHT * 2.0 + UP * 0.85
        f.rotation_euler = (at - f.location).to_track_quat("-Z", "Y").to_euler()
        f.data.energy, f.data.size, f.data.color = 98, 1.1, (1.0, 0.78, 0.58)
        bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.62

    def frame(self, c, f, u, cam, st):
        H, A = self.h, self.a
        h, a = H.ch, A.ch
        for k in ("nurse", "astyanax"):
            c[k]["rig"].location = (0, 0, -50)
        for k, at in self.home.items():                # chest_at() moves them from their marks, every frame anew
            c[k]["rig"].location = at
        upd()
        A.breathe(f, 62, 1.6)
        H.breathe(f, 92)
        set_aside(h)                                   # no spear or shield between us and her
        for k in ("shield", "spear"):
            h[k].matrix_world = Matrix.Translation((0, 0, -30))
        chest_at(a, SPOT, st, 0.4)
        chest_at(h, SPOT - AHEAD * 0.75 - RIGHT * 0.46, st, 0.3)       # (just out of frame: his helmet alone was a blob)
        him = H.eyes
        boy = SPOT + RIGHT * 0.75 - AHEAD * 0.25 + UP * 1.0          # in the nurse's arms, out of frame
        down, back = e(f, 66, 90), e(f, 118, 140)
        for k in (0.97, 0.55):                         # (one look() only gets the head three quarters of the way)
            A.turn(him.lerp(him.lerp(boy, 0.66), down * (1 - back)) - UP * 0.13, k)      # chin down; her eyes go up to him
        H.turn(A.eyes, 0.8)
        axis = a["rig"].matrix_world.to_3x3().inverted() @ A.dir(0, -1, 0)
        rotate(a, "head", axis, beats(f, (1, 0), (40, 4), (90, -2), (150, 5)))
        # from one of his eyes to the other and back: reading him
        eye = 0.032 * beats(f, (1, 1), (14, 1), (17, -1), (34, -1), (37, 1), (142, 1), (145, -1))
        look = (him + H.dir(1, 0, 0) * eye).lerp(boy, e(f, 58, 65) * (1 - e(f, 110, 117)))
        A.feel(f, look, close=blink(f, 24, 60, 112), up=beats(f, (1, 0.84), (40, 0.92), (90, 0.8), (140, 0.94)),
               smile=beats(f, (1, 0.0), (36, -0.05), (56, -0.15), (100, -0.08), (140, -0.12)),     # (more reads as sour)
               brow_in=beats(f, (1, 0.45), (40, 0.8), (90, 0.7), (140, 1.0)),
               brow_up=beats(f, (1, 0.0), (40, 0.25), (90, 0.05), (140, 0.3)),
               part=beats(f, (1, 0.03), (28, 0.05), (36, 0.16), (46, 0.13), (56, 0.0), (120, 0.0), (140, 0.1)),
               droop=beats(f, (1, 0.12), (140, 0.24)), lo=beats(f, (1, 0.95), (60, 0.8), (140, 0.85)))
        H.feel(f, A.eyes, close=blink(f, 50, 128), brow_in=0.6, brow_up=0.0)
        at = A.at(0, -4, -2.5)
        if st.get("at") is None:
            st["at"] = at.copy().freeze()
        aim = Vector(st["at"]).lerp(at, 0.5)
        loc = Vector(st["at"]) - AHEAD * (1.5 - 0.2 * e(f, 1, self.n)) + RIGHT * 0.16 + UP * 0.1
        cam.set(loc, aim - RIGHT * 0.075 - UP * 0.03, 70, focus=A.eyes, fstop=2.0)


class S07:
    """The crest has made the boy cry, and they laugh, both of them: he under the helmet that did it, she against his
    shoulder, her hand on his bronze. The boy's curls are close to us, out of focus: it is him they look at."""
    n = 96
    faces = dict(andromache="andromache_laugh.blend", hector="hector_laugh.blend")

    def setup(self, c):
        anim.meeting_setup(c, self.n, andro=("idle", 4.0), nurse=("idle", 4.0))
        self.h, self.a, self.b = (Actor(c, k) for k in ("hector", "andromache", "astyanax"))
        stand(c["hector"], SPOT - RIGHT * 0.24, -AHEAD, 34)
        stand(c["andromache"], SPOT + RIGHT * 0.24, -AHEAD, -38)
        self.home = {k: c[k]["rig"].location.copy() for k in ("hector", "andromache")}
        for n, o in self.a.new.items():
            if "tear" in n or "brim" in n:
                o.hide_render = True

    def lights(self):
        backlight(SPOT + UP * 1.55, 1.25, rim=2.2, side=-1.4)

    def frame(self, c, f, u, cam, st):
        H, A, B = self.h, self.a, self.b
        h, a, b = H.ch, A.ch, B.ch
        c["nurse"]["rig"].location = (0, 0, -50)
        for k, at in self.home.items():
            c[k]["rig"].location = at
        upd()
        set_aside(h)
        for k in ("shield", "spear"):
            h[k].matrix_world = Matrix.Translation((0, 0, -30))
        # laughing shakes the ribs: quick and small, over a slow sway
        shake = math.sin(f * 1.15) * (0.55 + 0.45 * math.sin(f * 0.11))
        rotate(h, "spine", (1, 0, 0), -4)
        rotate(h, "chest", (1, 0, 0), -3 + 1.1 * shake)
        rotate(a, "spine", (1, 0, 0), 5)
        rotate(a, "chest", (1, 0, 0), 3 + 0.9 * math.sin(f * 1.3 + 1.0))
        chest_at(h, SPOT - RIGHT * 0.21, st, 0.3)
        chest_at(a, SPOT + RIGHT * 0.13 - AHEAD * 0.09, st, 0.3)
        baby_curl(b)
        boy = SPOT - AHEAD * 0.95 + RIGHT * 0.05 + UP * 1.01      # (up on the nurse's shoulder, she is below the frame)
        put_baby(b, boy, UP, AHEAD)
        him = B.eyes
        A.hand_to("R", wpos(h, "chest") - AHEAD * 0.15 + RIGHT * 0.07 - UP * 0.02, -RIGHT * 0.75 + UP * 0.55 + AHEAD * 0.12, AHEAD, 1.0,
                  pole=RIGHT * 0.4 - UP)
        hand.pose_hand(a, "R", 0.2, thumb=0.1, spread=0.05, fingers=[0.12, 0.17, 0.22, 0.28])
        # turned a little to each other as well as to him: straight on, a laugh is a mask
        for k in (0.9, 0.5):
            H.turn(him + UP * 0.2 + RIGHT * 0.3, k)
            A.turn(him + UP * 0.12 - RIGHT * 0.34, k)
        for w, deg in ((H, -4), (A, 11)):               # heads leaning together
            axis = w.rig.matrix_world.to_3x3().inverted() @ w.dir(0, -1, 0)
            rotate(w.ch, "head", axis, deg)
        H.feel(f, him, close=0.0, up=1.2)
        A.feel(f, him, close=0.0, up=1.2)
        B.feel(f, H.eyes + UP * 0.2, brow_in=0.6)
        mid = (H.at(0, -4, -3) + A.at(0, -4, -3)) / 2
        cam.set(mid - AHEAD * 1.8 - UP * 0.02, mid + UP * 0.01, 52, focus=A.eyes.lerp(H.eyes, 0.5), fstop=4.0)
        print("HEADS", f, "his", [round(v, 2) for v in H.eyes], "hers", [round(v, 2) for v in A.eyes], "boy", [round(v, 2) for v in him], flush=True)


SHOTS = {4: S04, 7: S07, 10: S10}
