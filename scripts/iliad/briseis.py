"""Briseis, realistic: for Episode 1, scene 9, always seen from behind and from some way off. She walks away along the
beach between the two heralds, and turns her head once, over her right shoulder.

A young woman of 1.60 m. A long undyed wool dress with a dark woven hem, its upper edge folded over to the hips, bare
forearms, bare feet, dark brown hair loose down her back: pale between two dark men, so that the eye can follow her.

    blender -b --factory-startup -P scripts/iliad/briseis.py -- [--frames 90:210] [--turn 130] [--draft] [--look back,side,turn]
bakes those frames into renders/cache/briseis_walk.blend and .npz (objects brix_*; she walks toward +X on z = 0) and,
with --look, renders tests of her into renders/iliad/briseis/. To put her in a scene:

    her = briseis.Woman("renders/cache/briseis_walk.blend")
    her.pose(120, matrix)                   # the baked world, carried by that matrix (her size is put in here)

The tools are Chryses' (chryses_real.py) and the farewell film's (scripts/cast); nothing in those files is changed.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "cast")]
import chryses_real as CR                   # (first: it sets the kit up for himself; then Andromache's face; then her own body)
import sculpt as S
import sculpt_andromache as AN
import sculpt_dress as D
import sculpt_hand
import hand, lib, shots
from sculpt import ball, chain, cone, curve, cut, ellipsoid, smin, sstep

P_ = "brix_"
SIZE = 0.94                                 # she is built on his bones, 1.70 m, and made 1.60 m when she is placed
S.AT[P_] = (-0.015, 1.585, 1.0)
S.SOCKET[P_] = S.SOCKET["andx_"]
S.become(P_, lids=(0.72, 0.46), lips=0.94, iris=("#2a150a", "#6b4020", "#50301a", "#1f0f08"))
CR.P_ = P_
CR.SHO, CR.ELB, CR.WRI = (15.8, 3.0, -25.4), (20.4, 3.7, -50.5), (22.8, 1.8, -73.0)
CR.HIP, CR.KNEE = (9.2, 1.5, -72.5), (9.6, 0.0, -110.3)
CR.ANK, CR.TOE = (9.6, 3.5, -150.3), (10.4, -9.5, -155.6)
CR.STRIDE = 1.02                            # two steps, metres, before SIZE; a slow walk, not an old man's
CYCLE = 32.0                                # and how many frames they take
AHEAD, APART = CR.AHEAD * CR.STRIDE / 0.87, 0.052
SETTLE, STEP0, EASE = 26, 44, 26            # frames to come into the pose; when she sets out; how long until her full pace
WIND = Vector((-0.45, 1.0, 0.04)).normalized()        # off the sea, which is on her right hand
D.BROW.update(wide=1.0)
BELT = -52.0                               # the height of the belt, in the kit's cm
puff = 0.0                            # how far hair is kept off her body (cm): the thickness of the dress


# ---------------------------------------------------------------- the sculpt

def body(Q, arms=True):
    d = _torso(Q, arms)
    d = smin(d, ellipsoid(Q, (0, 3.2, -68.0), (13.4, 9.0, 9.5)), 4.0)                                 # hips
    d = smin(d, ellipsoid(Q, (6.4, 7.6, -75.0), (7.4, 6.4, 7.6)), 3.0)
    d = smin(d, chain(Q, [CR.HIP, (9.6, 0.6, -92.0), CR.KNEE], [8.0, 6.7, 4.6], 1.5), 2.5)
    d = smin(d, chain(Q, curve([CR.KNEE, (9.5, 2.4, -118.0), (9.6, 3.4, -127.0), (9.6, 3.2, -138.0), (9.6, 2.9, -149.0)], 13),
                      list(np.interp(np.linspace(0, 1, 13), [0, 0.22, 0.45, 0.72, 1], [4.3, 4.5, 4.3, 2.8, 2.3]))), 1.2)
    d = smin(d, CR.foot(Q), 1.8)
    return d - puff * sstep(-5.0, -27.0, Q[:, 2])                    # (from far up, or it makes a shelf on her shoulders)


def _torso(Q, arms):
    d = TORSO(Q, False)
    if arms:
        d = smin(d, chain(Q, [CR.SHO, (18.0, 3.4, -38.0), CR.ELB, (21.6, 3.0, -60.0), CR.WRI], [3.7, 3.4, 2.75, 2.9, 2.05], 1.3), 1.6)
    return d


import importlib.util as _u                 # the kit's own woman's torso (chryses_real has put his body in its place)
_s = _u.spec_from_file_location("sculpt_plain", S.__file__)
_plain = _u.module_from_spec(_s)
_s.loader.exec_module(_plain)
TORSO = _plain.body
S.body, S.head, S.lip_curves, S.paint, S.skin_material = body, AN.head, AN.lip_curves, AN.paint, AN.skin_material
CR.body, CR.paint = body, lambda P, E: AN.paint(P, dict(E, tear=0))


# ---------------------------------------------------------------- the walk

def clock(f):
    """Her own time (frames of steady walking) at frame f: she stands until STEP0, then sets out gently."""
    u = min(max((f - STEP0) / EASE, 0.0), 1.0)
    return EASE * (u ** 3 - u ** 4 / 2) + max(f - STEP0 - EASE, 0)


def looks(f, turn):
    """How far she has turned to look back, 0 to 1."""
    if turn is None:
        return 0.0
    return float(sstep(turn, turn + 24, f) * sstep(turn + 84, turn + 52, f))


def set_pace(speed, size, cycle):
    """Steps for so many metres a second."""
    global CYCLE, AHEAD
    CYCLE = cycle
    CR.STRIDE = speed * CYCLE / 24 / size
    AHEAD = CR.AHEAD * CR.STRIDE / 0.87


def footing(p, q, size, start):
    """walk()'s ground along the line from p to q (briseis_cut.py's metres), and the height its 0 stands for, in the scene.
    start: how far from p the baked figure's own 0 is."""
    import yard
    g = yard.footing(p, q)
    level = g(max(start, 0.3))
    return (lambda x: (g(start + x * size) - level) / size), level


def led(size, again, cycle):
    """For the two in the porch (briseis_cut.py), what walk() needs: their clock, which stops where they stop; the phase that has
    a foot just down then; and that moment on the clock. A baked frame f is frame f + cut.PORCH0 of the scene."""
    import briseis_cut as cut
    set_pace(cut.LED, size, cycle)
    c = lambda f: clock(f) - 24 * cut.lost(cut.time(f + cut.PORCH0), again)
    halt = c(math.ceil(cut.HALT[1] * 24) + 1 - cut.PORCH0)
    p = cut.HALL(3.12, 3.15)
    ground, level = footing(p, cut.STEP, size, math.dist(p, cut.STEP) - (0.0 if again else cut.BEHIND) - halt * CR.STRIDE / CYCLE * size)
    return dict(clk=c, phase=(halt - 1.2 + 1.6) % (CYCLE / 2), halt=halt, ground=ground), level


def her_arms(act):
    """Her right hand is closed on a fold of her dress at the belt; in the porch her left arm is held, and drawn back a little,
    until he lets go of it."""
    import briseis_cut as cut
    fold = ((0.150, -0.055, 0.095), True, (-0.5, -1.0, -0.35), (0.15, 0.95, -0.20), 1.0)

    def arms(f, s):
        if s == "R":
            return fold
        if act == "porch":
            return (-0.075, 0.105, -0.405), False, (-1.0, 0.35, 0.0), (0.30, -0.05, -1.0), 1.0 - cut.ease(cut.LETGO, cut.LETGO + 0.65, cut.time(f + cut.PORCH0))
        return None
    return arms


def walk(ch, last, turn=None, bow=(3, 2, 5, 17, 23), sway=1.0, turnout=0.07, stand=False, staff=None, swing_=0.085, clk=None, phase=0.0, halt=None, rest=False, sill=None, arms=None, ground=None):
    """Keys her from frame 1 to `last`. Returns her footprints: (frame, heel x, y, side, heading).
    For the men (men.py): bow: how far hips, spine, chest, neck and head lean forward (degrees); stand: he stays where he
    is; staff: a dict that is given the staff's foot at each frame, his right hand on it and his left under the mantle.
    clk: another clock than clock(), for somebody who stops on the way; phase: moves every step later (frames of walking), so
    that both feet are down when they stop; halt: when, on that clock (the last step is short, and both feet lie flat); rest: the first step begins with the feet side by side; sill: a timber across the way
    so many metres ahead, stepped over and never on; arms(f, side): None (the arm hangs and swings), or how that hand is held:
    (wrist from the shoulder, or from the hips if hips is True; hips; where the elbow points; where the hand points; how much);
    ground(x): how high it lies x metres along the way (flat, if not given): every foot comes down on it."""
    clk, ground = clk or clock, ground or (lambda x: 0.0)
    rig, bones, sc = ch["rig"], ch["rig"].pose.bones, bpy.context.scene
    CR.TURNOUT = turnout
    rig.rotation_euler = (0, 0, math.radians(90))
    for pb in bones:
        pb.rotation_mode = "QUATERNION"
    bpy.context.view_layer.update()
    hand.pose_hand(ch, "L", 0.0)
    hand.pose_hand(ch, "R", 0.0)
    for pb in bones:
        pb.keyframe_insert("rotation_quaternion", frame=1)
    bones["pelvis"].keyframe_insert("location", frame=1)
    lands = {"L": -1.6 + phase, "R": -1.6 + phase + CYCLE / 2}
    side = {"L": 1, "R": -1}
    pace = CR.STRIDE / CYCLE
    rest_z = shots.wpos(ch, "pelvis").z
    full = (bones["L_thigh"].bone.length + bones["L_shin"].bone.length) * 0.990

    comes = lambda s, k: lands[s] * pace + k * CR.STRIDE + AHEAD        # where the ankle of foot s stands, the k-th time
    begin, move = {"L": 0, "R": -1}, {}                              # the step each foot is in when the clock starts; and what is put aside: (foot, step) -> metres
    if rest:
        assert phase == 0.0
        move = {("L", 0): 0.045 - comes("L", 0), ("R", -1): -0.05 - comes("R", -1)}
    if halt is not None:                                             # the foot that has just come down, and the one behind it: nearer together than in a walk
        for s in "LR":
            k, p = divmod((halt - lands[s]) / CYCLE, 1.0)
            move[s, int(k)] = -0.15 if p < 0.3 else 0.10
        print("HALT feet at " + ", ".join(f"{s} {comes(s, k) + v - halt * pace:+.2f}" for (s, k), v in move.items()) + " m from under the hips", flush=True)
    rate = lambda f: 1.0 if halt is None else min(1.0, max(0.0, clk(f + 1) - clk(f)))
    if sill is not None:                                             # no foot comes down on it: the one before stays short of it, the next goes well over
        lo, hi = sill - 0.31, sill + 0.17
        for n in range(1, 40):
            s, k = "R" if n % 2 else "L", n // 2
            x = comes(s, k)
            if lo < x < hi:
                up = hi - x < 0.12 or any(move.get(q) and comes(*q) + move[q] == lo for q in move)
                move[s, k] = (hi if up else lo) - x
        print("SILL " + ", ".join(f"{s}{k} {comes(s, k):.2f} -> {comes(s, k) + v:.2f}" for (s, k), v in move.items()) + f"; it lies at {sill:.2f}", flush=True)

    def planted(s, t, going=1.0):
        if stand:                                                   # one foot a little before the other
            return Vector((0.045 if s == "L" else -0.05, side[s] * (APART + 0.045), 0.082)), 0.0, 0.0
        k, p = divmod((t - lands[s]) / CYCLE, 1.0)
        dx, z, pitch, bend = CR.step(p)
        x, y = comes(s, k), side[s] * APART
        a, b, e = move.get((s, int(k)), 0.0), move.get((s, int(k) + 1), 0.0), float(sstep(CR.OFF, 1.0, p))
        if rest and int(k) == begin[s]:                              # flat and quiet first; then the heel comes up
            g = float(sstep(0.0, 2.8, t)) if p < CR.OFF or s == "R" else 1.0
            dx, z, pitch, bend, y = dx * g, 0.082 + (z - 0.082) * g, pitch * g, bend * g, y + side[s] * 0.045 * (1 - e)
        if going < 0.75:                                             # stopping: the heel goes down again
            g = float(sstep(0.0, 0.75, going))
            dx, z, pitch, bend = dx * g if p < CR.OFF else dx, 0.082 + (z - 0.082) * g, pitch * g, bend * g
        if sill is not None and p > CR.OFF and x + a < sill < x + CR.STRIDE + b:
            z += 0.115 * math.sin(math.pi * (p - CR.OFF) / (1 - CR.OFF)) ** 0.8
        z += ground(x + a + 0.05) * (1 - e) + ground(x + CR.STRIDE + b + 0.05) * e
        return Vector((x + dx + a + (b - a) * e, y, z)), pitch, bend

    def trunk(t, f, z):
        """Hips, back, neck and head."""
        w = 2 * math.pi * (t - lands["L"]) / CYCLE
        go = 0.35 + 0.65 * min(1.0, max(0.0, (f - STEP0) / EASE))
        c, s, e = math.cos(w) * go * sway, math.sin(w) * go * sway, looks(f, turn)
        T = lambda yaw, bow, tip: Matrix.Rotation(math.radians(yaw), 3, "Z") @ Matrix.Rotation(math.radians(bow), 3, "X") @ Matrix.Rotation(math.radians(tip), 3, "Y")
        at = shots.to_arm(ch, Vector((t * pace, 0.016 * s, z)))
        nod = 1.2 * math.sin(2 * w)
        if stand:                                                    # he only shifts his weight, and breathes
            c, s, nod = 0.0, 0.35 * math.sin(f * 0.045), 0.9 * math.sin(f * 0.083)
            at = shots.to_arm(ch, Vector((0.004 * math.sin(f * 0.031), 0.014 * s, z)))
        CR.turned(bones["pelvis"], T(-5 * c - 5 * e, bow[0], -3.2 * s), at)
        CR.turned(bones["spine"], T(1 * c - 14 * e, bow[1], 0.6 * s))
        CR.turned(bones["chest"], T(4.5 * c - 30 * e, bow[2] + 0.4 * nod, 1.6 * s))
        CR.turned(bones["neck"], T(2 * c - 60 * e, bow[3] - 8 * e, 0.8 * s))
        CR.turned(bones["head"], T(1 * c - 96 * e, bow[4] - 15 * e + nod, 0.4 * s))
        return c

    frames = list(range(STEP0, last + 1))
    tops = []
    for f in frames:
        t = clk(f)
        trunk(t, f, rest_z)
        hip = shots.wpos(ch, "pelvis")
        z = []
        for s in "LR":
            j, q = shots.wpos(ch, f"{s}_thigh") - hip, planted(s, t, rate(f))[0]
            dx, dy = q.x - hip.x - j.x, q.y - hip.y - j.y
            z.append(q.z + math.sqrt(max(full ** 2 - dx * dx - dy * dy, 0.2)) - j.z)
        tops.append(min(z))
    n = len(tops)
    top = np.array([min(tops[max(i - 3, 0):i + 4]) for i in range(n)])
    w = np.exp(-0.5 * (np.arange(-3, 4) / 1.6) ** 2)
    top = np.convolve(np.pad(top, 3, mode="edge"), w / w.sum(), "valid")
    print(f"HIPS {top.min():.3f} to {top.max():.3f} m high, rest {rest_z:.3f}; pace {pace * 24 * SIZE:.2f} m/s", flush=True)
    for i, f in enumerate(frames):
        t = clk(f)
        for pb in bones:
            pb.scale = (1, 1, 1)
            if pb.name != "pelvis":
                pb.location = (0, 0, 0)
        c = trunk(t, f, float(top[i]))
        for s in "LR":
            CR.leg(ch, s, *planted(s, t, rate(f)))
        if staff is not None:                                        # (as in chryses_real.steady: it goes down with the left foot)
            hip = shots.wpos(ch, "pelvis")
            k, u = divmod((t - lands["L"]) / CYCLE, 1.0)
            ahead0 = AHEAD + 0.26
            g = float(sstep(CR.HELD, 1.0, u))
            put = [lands["L"] * pace + (k + i) * CR.STRIDE + ahead0 for i in (0, 1)]
            if rest and k == 0:
                put[0] = 0.30                                        # (where it stood)
            if sill is not None:                                     # (never set down on the sill)
                put = [sill + (0.15 if x >= sill else -0.15) if abs(x - sill) < 0.15 else x for x in put]
            high = 0.05 + (0.12 if sill is not None and put[0] < sill < put[1] else 0.0)
            tip = Vector((put[0] + g * (put[1] - put[0]), -0.23, ground(put[0]) * (1 - g) + ground(put[1]) * g + high * math.sin(math.pi * float(np.clip((u - CR.HELD) / (1 - CR.HELD), 0, 1))) ** 1.2))
            if stand:
                tip = Vector((0.30, -0.24, 0.0))
            over = hip.x + (0.33 if stand else 0.45 - 0.08 * float(sstep(0.0, CR.HELD, u)) + 0.08 * g)
            dx = over - tip.x
            grip = tip + Vector((dx, 0.02, math.sqrt(1.14 ** 2 - min(dx * dx, 0.3))))
            staff[f] = tip
            shots.reach(ch, "R", grip + Vector((-0.085, 0.01, 0)), pole_world=(-0.5, -0.25, -1), hand_dir=(1, 0.12, 0.10))
            shots.reach(ch, "L", Vector((hip.x + 0.13, 0.15, 0.98)), pole_world=(0.1, 0.45, -1), hand_dir=(0.45, -0.6, -0.35))
        for s in "LR" if staff is None else "":                      # her arms hang, and swing a little against the legs
            k, sh = side[s], shots.wpos(ch, f"{s}_upperarm")
            L = bones[f"{s}_upperarm"].length + bones[f"{s}_forearm"].length
            swing = -swing_ * c * k * min(1.0, max(0.0, clk(f + 1) - t)) + 0.035        # (and stop when she stops)
            at, pole, point = sh + Vector((swing, 0.075 * k, -math.sqrt((0.975 * L) ** 2 - swing ** 2 - 0.075 ** 2))), Vector((-1, 0.35 * k, 0)), Vector((0.16 + 0.6 * swing, -0.05 * k, -1))
            held = arms(f, s) if arms else None
            if held:
                v, hips, p, d, w = held
                at, pole, point = at.lerp((shots.wpos(ch, "pelvis") if hips else sh) + Vector(v), w), pole.lerp(Vector(p), w), point.lerp(Vector(d), w)
            shots.reach(ch, s, at, pole_world=pole, hand_dir=point)
        for pb in bones:
            if not any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb")):
                pb.keyframe_insert("rotation_quaternion", frame=f)
                if f == STEP0:
                    pb.keyframe_insert("rotation_quaternion", frame=SETTLE)
        bones["pelvis"].keyframe_insert("location", frame=f)
        if f == STEP0:
            bones["pelvis"].keyframe_insert("location", frame=SETTLE)
    for s in "LR":
        if staff is not None and s == "R":
            hand.pose_hand(ch, s, 0.80, thumb=0.75)
        elif arms and s == "R" and arms(last, "R"):                  # closed on a fold of her dress
            hand.pose_hand(ch, s, 0.82, thumb=0.70)
        else:
            hand.pose_hand(ch, s, 0.22, fingers=(0.16, 0.22, 0.28, 0.33))
    for pb in bones:
        if any(q in pb.name for q in ("index", "middle", "ring", "pinky", "thumb")):
            pb.keyframe_insert("rotation_quaternion", frame=SETTLE)
    when = np.array([clk(f) for f in frames]) + 1e-6 * np.arange(n)
    return sorted((float(np.interp(lands[s] + k * CYCLE, when, frames)), lands[s] * pace + k * CR.STRIDE + AHEAD - 0.062, side[s] * APART, side[s], side[s] * CR.TURNOUT)
                  for s in "LR" for k in range(-1, int(when[-1] / CYCLE) + 1) if lands[s] + k * CYCLE < when[-1])


# ---------------------------------------------------------------- the dress

def gown(name, rig, last, seg, rows, ring, hem, off, seed, mass, quality, fold=1.0, hole=0.88, hips=0.55):
    """One tube of wool hung from her shoulders. ring: (half width, half depth, height) down the body; off: cm off the skin;
    hole: armholes, narrower toward 1; hips: how firmly a knee-length one stays on the hips."""
    ph = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    yoke, r = 14, seed * 1.7
    z = np.concatenate([np.full(yoke, -25.0), np.linspace(-25.0, hem, rows - yoke + 1)[1:]])
    rx, ry = (np.interp(-z, [-q[2] for q in ring], [q[i] for q in ring]) for i in (0, 1))
    deep = (0.055 + 0.030 * np.sin(5 * ph + 1.3 + r) + 0.018 * np.sin(11 * ph + 0.4)) * fold
    p_ = ph[:, None] + 0.10 * np.sin(3 * ph + 2 + r)[:, None] * sstep(-60, -145, z)[None]
    pl = 1 + deep[:, None] * (0.72 * np.sin(19 * p_ + 1.7 * np.sin(3 * p_ + 0.7 + r)) + 0.42 * np.sin(31 * p_ + 2.1 * np.sin(4 * p_ + r))) * sstep(-20, -36, z)[None]
    ragged = (1.0 * np.sin(4 * ph + 1 + r) + 0.6 * np.sin(9 * ph + 2.2))[:, None] * sstep(hem + 30, hem, z)[None]
    G = np.stack([np.cos(ph)[:, None] * rx * pl, 3.6 + np.sin(ph)[:, None] * ry * pl, z[None] + ragged], -1)
    s, c = np.sin(ph), np.cos(ph)
    neck = np.stack([10.4 * c, 3.2 + np.where(s > 0, 6.0, 6.0) * s, -20.0 - 4.6 * np.clip(-s, 0, 1) ** 1.6 - 1.6 * np.clip(s, 0, 1) + 3.0 * c ** 2], 1)
    k = (np.arange(yoke) / yoke)[None, :, None]
    Y = neck[:, None] * (1 - k) + G[:, yoke][:, None] * k
    Y[..., 2] += 6.0 * np.sin(math.pi * k[..., 0]) ** 0.8 * np.abs(c)[:, None]
    Y = Y.reshape(-1, 3)
    f = lambda q: S.field(q.astype(np.float32), dict(S.NEUTRAL))
    lay = off + (0.10 + 0.26 * k) * (1 + np.sin(37 * ph + 1.1 * np.sin(5 * ph)))[:, None, None]
    lay, hold = np.broadcast_to(lay, (seg, yoke, 1)).reshape(-1), np.broadcast_to(1 - k ** 2, (seg, yoke, 1)).reshape(-1)
    for _ in range(14):
        d = f(Y) - lay
        g = S.grad(f, Y.astype(np.float32))
        g = g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-5)
        Y = Y - g * (d * np.where(d < 0, 1.0, hold) * 0.7)[:, None]
    G[:, :yoke] = Y.reshape(seg, yoke, 3)
    o = CR.sheet(P_ + name, G, True, dead=lambda i, j: (np.abs(np.cos(ph[i])) > hole) & (z[j] < -31.5) & (z[j] > -46))
    row, zz = np.tile(np.arange(rows), seg), np.tile(z, seg)
    pin = np.maximum(row < 2, (row < yoke) & (np.abs(G.reshape(-1, 3)[:, 0]) > 8.0)).astype(float)
    pin = np.maximum(pin, 0.92 * np.exp(-((zz - BELT) / 1.6) ** 2))
    if hem < -100:                                                   # and hardly at all the hips
        pin = np.maximum(pin, hips * np.exp(-((zz + 88.0) / 9.0) ** 2))
    CR.simulate(o, rig, pin, ["pelvis", "spine", "chest"] + CR.ARMS, last, mass, 0.09, quality, neck=True)
    return o


# ---------------------------------------------------------------- hair

def scalp(P):
    a = np.arctan2(np.abs(P[:, 0]), -(P[:, 1] - 0.9))
    ear = np.exp(-(((np.abs(P[:, 0]) - 7.2) / 1.3) ** 2 + ((P[:, 1] - 1.0) / 1.9) ** 2 + ((P[:, 2] + 1.2) / 3.0) ** 2))
    return sstep(-0.1, 0.6, P[:, 2] - S.HAIR_Z(a)) * (1 - np.clip(1.6 * ear, 0, 1)) * (P[:, 2] > -8.5)


def hair(o, count, locks=170, K=34, seed=6):
    """Loose and long: back off the face and behind the ears, together at the nape, then down her back to the waist."""
    global puff
    rng = np.random.default_rng(seed)
    n = len(o.data.vertices)
    P, N = np.empty(n * 3, np.float32), np.empty(n * 3, np.float32)
    o.data.vertices.foreach_get("co", P)
    o.data.vertices.foreach_get("normal", N)
    P, N = S.from_world(P.reshape(-1, 3)), N.reshape(-1, 3)
    ar = np.zeros(n)
    for p in o.data.polygons:
        if p.center.z > S.EYE_Z - 0.12:
            for v in p.vertices:
                ar[v] += p.area / len(p.vertices)
    w = ar * scalp(P)
    w /= w.sum()
    E = dict(S.NEUTRAL)
    field = lambda q: S.field(q.astype(np.float32), E, False)
    unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
    puff = 2.4

    def run(p0, n0, L, jit, ph, part):
        q, d, out = p0.copy(), unit(n0 * 0.55 + np.array((0, 0.9, 0.0)) + 0.12 * jit), [p0.copy()]
        for j in range(1, K):
            v = j / (K - 1)
            nape = sstep(-28.0, -14.0, q[:, 2]) * sstep(1.0, -6.0, q[:, 2])
            front = sstep(6.0, 0.0, q[:, 1]) * sstep(-24.0, -12.0, q[:, 2])                # what grows in front goes back first
            loose = 0.55 * sstep(0.6, 4.0, field(q)) * sstep(3.0, 8.0, q[:, 1])                # and nothing stands away from her back
            pull = np.stack([-0.042 * q[:, 0] * nape + 0.05 * jit[:, 0] + 0.10 * v, 1.5 * front - loose + 0.04 * jit[:, 1], -np.ones(len(q))], 1)
            d = unit(d * 0.62 + unit(pull) * 0.38 + np.stack([np.cos(ph + v * 15), 0 * ph, 0 * ph], 1) * 0.055 * sstep(0.25, 0.6, v))
            q = q + d * (L / (K - 1))[:, None]
            for _ in range(2):
                s, lay = field(q), 0.25 + 0.9 * part
                low = s < lay
                if low.any():
                    g = S.grad(field, q[low].astype(np.float32))
                    q[low] += unit(g) * (lay - s)[low][:, None]
            out.append(q.copy())
        return np.stack(out, 1)
    c = rng.choice(n, locks, p=w)
    long = lambda q: 58.0 + 1.1 * np.clip(q[:, 2], -8, 11) - 0.7 * np.clip(q[:, 1], -8, 9)
    lL, phase, layer = long(P[c]) * rng.uniform(0.86, 1.10, locks), rng.random(locks) * 6.28, rng.random(locks)
    C = run(P[c], N[c], lL, rng.normal(0, 1, (locks, 3)), phase, layer)
    r = rng.choice(n, count, p=w)
    R = P[r] + rng.normal(0, 0.10, (count, 3))
    near = np.concatenate([np.argsort(((R[i:i + 2000, None] - P[c][None]) ** 2).sum(-1), 1)[:, :3] for i in range(0, count, 2000)])
    own = near[np.arange(count), rng.choice(3, count, p=(0.7, 0.2, 0.1))]
    A = run(R, N[r], lL[own] * (0.62 + 0.42 * rng.random(count) ** 0.6), rng.normal(0, 0.8, (count, 3)), phase[own], np.clip(layer[own] + rng.normal(0, 0.2, count), 0, 1.2))
    puff = 0.0
    v = np.linspace(0, 1, K)[None, :, None]
    k = 0.80 * sstep(0.10, 0.70, v) * (rng.random(count) > 0.07)[:, None, None]
    at = np.clip(v[..., 0] * (np.linalg.norm(np.diff(A, axis=1), axis=2).sum(1) / lL[own])[:, None], 0, 1) * (K - 1)
    i0 = np.minimum(at.astype(int), K - 2)
    fr, m = (at - i0)[..., None], np.arange(count)[:, None]
    X = A * (1 - k) + (C[own][m, i0] * (1 - fr) + C[own][m, i0 + 1] * fr + (R - P[c][own])[:, None] * (0.35 - 0.2 * v) + rng.normal(0, 0.35, (count, 1, 3)) * v) * k
    mat = D.hair_material(P_ + "hair", "#1c110a", "#5a3a22", 0.46, 0.16)
    return D.curves(P_ + "hair", X, 0.00016 * math.sqrt(26000 / count), mat, taper=0.3)


# ---------------------------------------------------------------- all of it

def build(first, last, turn, draft, bow=(3, 2, 5, 17, 23), act=""):
    T0 = time.time()
    say = lambda s: print(f"{s} {time.time() - T0:.1f} s", flush=True)
    sc = lib.reset()
    sc.render.fps = 24
    ch = CR.make_rig()
    rig = ch["rig"]
    o, _ = CR.sculpt_skin(0.8 if draft else 0.5)
    eyes = S.eyes()
    D.brows_lashes(o, dict(S.NEUTRAL))
    CR.skin(o, rig, ["pelvis", "spine", "chest"] + CR.ARMS + CR.LEGS)
    sculpt_hand.replace(rig, CR.OLD, P_, "woman")
    CR.join_wrists(o, rig)
    say("SCULPT")
    CR.collider(rig)
    how, level = dict(arms=her_arms(act), swing_=0.15) if act else {}, None
    if act == "porch":
        more, level = led(SIZE, True, 34.0)
        how.update(more)
    steps = walk(ch, last, turn, bow, **how)
    say("WALK")
    seg, rows, short = (110, 60, 26) if draft else (160, 80, 34)
    long_ = gown("dress", rig, last, seg, rows, [(20.5, 10.4, -25), (20.5, 11.2, -35), (15.0, 10.6, -45), (11.2, 8.4, BELT), (14.6, 11.2, -60), (17.6, 14.0, -72),
                                                 (20.5, 20.0, -105), (24.0, 27.0, -150)], -147.0, 0.45, 1, 0.30, 5, 1.7)
    # the upper edge of the same cloth, folded over and hanging to the hips; the belt is tied over both
    over = gown("fold", rig, last, seg, short, [(20.8, 11.6, -25), (20.8, 12.8, -35), (17.4, 13.0, -44), (12.3, 9.5, BELT), (15.6, 12.2, -57), (18.8, 15.4, -76)], -74.0, 1.15, 4, 0.30, 5, 1.9)
    tied = int(np.argmin(np.abs(np.concatenate([np.full(14, -25.0), np.linspace(-25.0, -74.0, short - 13)[1:]]) - BELT)))
    wd = bpy.data.objects.new("wind", None)
    sc.collection.objects.link(wd)
    bpy.context.view_layer.objects.active = wd
    with bpy.context.temp_override(active_object=wd, object=wd):
        bpy.ops.object.forcefield_toggle()
    wd.field.type, wd.field.noise, wd.field.flow = "WIND", 1.2, 0.6
    wd.rotation_euler = WIND.to_track_quat("Z", "Y").to_euler()
    for f in range(1, last + 1, 4):
        wd.field.strength = 2300.0 * CR.gust(f / 24)
        wd.field.keyframe_insert("strength", frame=f)
    quads = [tuple(p.vertices) for p in over.data.polygons]
    of = lambda b: rig.matrix_world @ rig.pose.bones[b].matrix @ rig.data.bones[b].matrix_local.inverted()
    kept = {k: [] for k in ("head", "chest", "hip", "arm", P_ + "dress", P_ + "fold", P_ + "belt")}      # (arm: where somebody would hold her by it)
    upper = rig.pose.bones["L_upperarm"]
    for f in range(1, last + 1):
        sc.frame_set(f)
        if f < first:
            continue
        dg = bpy.context.evaluated_depsgraph_get()
        A, B = CR.coords(long_, dg), CR.coords(over, dg)
        A = CR.tuck(A, B, quads, short)
        cord, along = CR.roll(B.reshape(seg, short, 3)[:, tied - 1:tied + 1], seg, 2)
        mid = cord.mean(1, keepdims=True)
        out = (mid - mid.mean(0)) * (1, 1, 0)
        cord = mid + (cord - mid) * 0.62 + out / np.linalg.norm(out, axis=2, keepdims=True) * 0.007      # (it lies over the folds)
        for k, v in ((P_ + "belt", cord.reshape(-1, 3)), ("head", of("head")), ("chest", of("chest")), ("hip", rig.matrix_world @ rig.pose.bones["pelvis"].head), ("arm", rig.matrix_world @ upper.head.lerp(upper.tail, 0.55)), (P_ + "dress", A), (P_ + "fold", B)):
            kept[k].append(np.array(v, np.float32))
    say("CLOTH")
    data = {k: np.stack(v) for k, v in kept.items()}
    data["frames"], data["steps"] = np.arange(first, last + 1), np.array(steps, float)
    if level is not None:                                            # (made for one place: its 0 lies so high in the scene)
        data["level"] = np.array(level)
    belt = CR.roll_mesh(cord, along)
    belt.name, belt["follows"] = P_ + "belt", "baked"
    belt.data.materials.append(CR.wool(P_ + "belt", "#4a211d", "#2c1210", weave=6.0, through=0.0))
    keep = [belt]
    for c, length in ((long_, 1), (over, 0)):
        c.name = c.name + "_sim"
        me = bpy.data.meshes.new_from_object(c.evaluated_get(dg), depsgraph=dg)
        q = bpy.data.objects.new(c.name[:-4], me)
        sc.collection.objects.link(q)
        uv = np.empty(len(me.vertices) * 3, np.float32)
        me.attributes["cuv"].data.foreach_get("vector", uv)
        end = float(np.median(uv.reshape(-1, 3)[:, 1].reshape(seg, -1)[:, -1]))
        band = [(end - 7.6, end - 6.8, "#3d1c1a"), (end - 5.4, end - 1.6, "#3d1c1a")] if length else [(end - 2.6, end - 1.2, "#3d1c1a")]
        me.materials.clear()
        me.materials.append(CR.wool(c.name[:-4], "#cdc2ad", "#b6aa93", edge=band, weave=12.0, pleat=1.5, through=0.20))
        me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
        so = q.modifiers.new("solidify", "SOLIDIFY")
        so.thickness, so.offset = 0.0022, 0.0
        ss = q.modifiers.new("ss", "SUBSURF")
        ss.levels = ss.render_levels = 1
        q["follows"] = "baked"
        keep.append(q)
    h = hair(o, 7000 if draft else 26000)
    h["follows"] = "hair"
    say("HAIR")
    keep.append(h)
    for c in [bpy.data.objects[P_ + "brows"], bpy.data.objects[P_ + "lashes"]] + eyes:
        c["follows"], c.visible_shadow = "head", False
        keep.append(c)
    for s in "LR":
        q = bpy.data.objects[f"{CR.OLD}{s}_hand"]
        q.name = f"{P_}{s}_hand"
        keep.append(q)
    rig.name = P_ + "rig"
    keep += [o, rig]
    for x in list(bpy.data.objects):
        if x not in keep:
            bpy.data.objects.remove(x)
    for c in keep:
        c["base"] = [v for row in c.matrix_world for v in row]
    say("DONE")
    return keep, data


def grey_day(m):
    """Skin mixed for a warm sun, made paler and greyer for a closed sky (as achilles_move.py does for him)."""
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    if not b.inputs["Base Color"].links or b.inputs["Base Color"].links[0].from_node.type == "HUE_SAT":
        return
    hs = nt.nodes.new("ShaderNodeHueSaturation")
    hs.inputs["Hue"].default_value, hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = 0.512, 0.66, 1.05
    nt.links.new(b.inputs["Base Color"].links[0].from_socket, hs.inputs["Color"])
    nt.links.new(hs.outputs[0], b.inputs["Base Color"])
    b.inputs["Subsurface Weight"].default_value = 0.10


class Woman:
    """Her, baked, set to any baked frame anywhere. (Also the men of men.py: their files say how tall they are.)"""
    def __init__(self, path, objs=None):
        self.d = dict(np.load(os.path.splitext(path)[0] + ".npz", allow_pickle=False))
        self.size = float(self.d["size"]) if "size" in self.d else SIZE
        if objs is None:
            with bpy.data.libraries.load(path, link=False) as (src, dst):
                dst.objects = [n for n in src.objects if n[4:5] == "_"]
            objs = [o for o in dst.objects if o]
            for o in objs:
                bpy.context.scene.collection.objects.link(o)
        self.objs, self.rig = objs, next(o for o in objs if o.type == "ARMATURE")
        self.frames = [int(f) for f in self.d["frames"]]
        a = self.rig.animation_data                                  # her keys are read only by pose(): the scene has one clock, and others stand in it at other frames
        self.keys = (a.action, a.action_slot)
        a.action = None
        self.rest = {o.name: Matrix([o["base"][i * 4:i * 4 + 4] for i in range(4)]) for o in objs}
        for o in objs:
            for sl in o.material_slots:
                if sl.material and sl.material.name.split(".")[0].endswith("skin"):
                    grey_day(sl.material)
        h = next((o for o in objs if o.get("follows") == "hair"), None)
        self.hair = h
        if h is None:
            return
        X = np.empty(len(h.data.points) * 3, np.float32)
        h.data.position_data.foreach_get("vector", X)
        self.hair, self.X = h, X.reshape(len(h.data.curves), -1, 3)

    def dressed(self):
        """Is the body inside its clothes? (metres between its hips and where they were when the cloth was made; call it
        when everyone is in place, before a picture is made)"""
        bpy.context.view_layer.update()
        e = self.rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
        return (e.matrix_world @ e.pose.bones["pelvis"].head - self.hip).length

    def webbed(self):
        """The longest stretched edge of skin in this pose, in cm: more than a few, and an arm is grown to the side."""
        dg, worst = bpy.context.evaluated_depsgraph_get(), 0.0
        for o in self.objs:
            if o.type != "MESH" or not o.name.split(".")[0].endswith("bust"):
                continue
            E = np.empty(len(o.data.edges) * 2, int)
            o.data.edges.foreach_get("vertices", E)
            L = []
            for m in (o.data, o.evaluated_get(dg).data):
                P = np.empty(len(m.vertices) * 3, np.float32)
                m.vertices.foreach_get("co", P)
                if len(P) // 3 != len(o.data.vertices):
                    return -1.0                                      # (something changes its points: it can't be compared)
                P = P.reshape(-1, 3)[E]
                L.append(np.linalg.norm(P[0::2] - P[1::2], axis=1))
            worst = max(worst, float(np.where(L[1] > 4 * L[0], L[1], 0).max()) * 100)
        return worst

    def pose(self, f, root=Matrix()):
        i = self.frames.index(f)
        a = self.rig.animation_data
        a.action, a.action_slot = self.keys
        bpy.context.scene.frame_set(f)
        now = {b.name: b.matrix_basis.copy() for b in self.rig.pose.bones}
        a.action = None
        for b in self.rig.pose.bones:
            b.matrix_basis = now[b.name]
        root = root @ Matrix.Scale(self.size, 4)
        self.rig.matrix_world = root @ self.rest[self.rig.name]
        self.hip = root @ Vector(self.d["hip"][i].tolist())
        for o in self.objs:
            how = o.get("follows")
            if how in ("head", "staff"):
                o.matrix_world = root @ Matrix(self.d[how][i].tolist()) @ self.rest[o.name]
            elif how == "baked":
                o.matrix_world = root
                o.data.vertices.foreach_set("co", self.d[o.name.split(".")[0]][i].ravel())
                o.data.update()
        if self.hair is None:
            bpy.context.view_layer.update()
            return
        # her hair goes with the head at its roots and with her back below the shoulders; that part answers late
        X, D_ = self.X, self.d
        late = max(i - 3, 0)
        put = lambda M, p: p @ M[:3, :3].T + M[:3, 3]
        C = D_["chest"][i].copy()
        C[:3, :3] = 0.5 * (C[:3, :3] + D_["chest"][late][:3, :3])
        k = sstep(1.47, 1.27, X[..., 2])[..., None]
        Y = put(D_["head"][i], X) * (1 - k) + put(C, X) * k
        t, r = f / 24, X[:, 0]
        v = np.linspace(0, 1, X.shape[1])[None] ** 2.0
        ph = (30 * r[:, 0] + 22 * r[:, 1] + 35 * r[:, 2])[:, None]
        g = CR.gust(t)
        blow = v * (0.030 * g + 0.018 * np.sin(4.6 * t + ph - 2.0 * v) + 0.010 * np.sin(8.1 * t + 1.7 * ph - 3 * v))
        Y = Y + blow[..., None] * np.array(WIND) + (0.012 * v * np.sin(5.3 * t + 1.4 * ph))[..., None] * np.array((-1.0, 0, 0.3))
        self.hair.matrix_world = root
        self.hair.data.position_data.foreach_set("vector", Y.astype(np.float32).ravel())
        self.hair.data.update_tag()
        bpy.context.view_layer.update()


def tests(her, jobs, out):
    """jobs: (name, frame, direction from her to the camera, distance, height looked at, lens)."""
    import grey, shore
    sc = bpy.context.scene
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.60, 0.63, 0.68, 1), 0.9
    sc.world = w
    ld = bpy.data.lights.new("cloud", "SUN")
    ld.energy, ld.angle = 1.6, math.radians(50)
    x = bpy.data.objects.new("cloud", ld)
    sc.collection.objects.link(x)
    x.rotation_euler = Vector((0.3, -0.8, 0.8)).to_track_quat("Z", "Y").to_euler()
    m, nt, o_ = shore.new_mat("floor")
    b = nt.nodes.new("ShaderNodeBsdfDiffuse")
    b.inputs[0].default_value = (0.24, 0.20, 0.16, 1)
    nt.links.new(b.outputs[0], o_.inputs[0])
    shore.obj("floor", [(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [(0, 1, 2, 3)], m)
    shore.setup(sc, (480, 720), 32, True)
    sc.view_settings.exposure = 0.35
    cd = bpy.data.cameras.new("c")
    cam = bpy.data.objects.new("c", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    os.makedirs(out, exist_ok=True)
    for name, f, d, dist, high, lens in jobs:
        hip = Vector(her.d["hip"][her.frames.index(f)].tolist()) * her.size
        her.pose(f, Matrix.Translation((-hip.x, -hip.y, 0)))
        d =Vector(d).normalized()
        cam.location, cd.lens = Vector((0, 0, high)) + d * dist, lens
        cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"look_{name}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    a, b = (int(v) for v in opt("--frames", "90:120").split(":"))
    turn_ = int(opt("--turn", "0")) or None
    path = opt("--save", os.path.join(ROOT, "renders", "cache", "briseis_walk.blend"))
    if "--stride" in argv:                                           # two steps, in metres of her own size, in 34 frames: slower than her usual walk
        CR.STRIDE, CYCLE = float(opt("--stride", "")), 34.0
        AHEAD = CR.AHEAD * CR.STRIDE / 0.87
    kept_, data_ = build(a, b, turn_, "--draft" in argv, tuple(float(v) for v in opt("--bow", "3,2,5,17,23").split(",")), opt("--act", ""))      # (--bow: how far she leans and hangs her head, see walk; --act away or porch: see her_arms)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.savez(path[:-6] + ".npz", **data_)
    bpy.data.libraries.write(path, set(kept_), fake_user=True)
    want = [v for v in opt("--look", "").split(",") if v]
    if want:
        f1, f2 = int(opt("--at", str(b))), min((turn_ or b) + 38, b)
        J = {"back": (f1, (-1, 0.12, 0.10), 4.4, 0.82, 65), "side": (f1, (0, -1, 0.06), 4.4, 0.82, 65), "front": (f1, (1, -0.3, 0.06), 4.4, 0.82, 65),
             "quarter": (f1, (-1, -0.8, 0.10), 4.4, 0.82, 65), "turn": (f2, (-1, -0.35, 0.08), 4.4, 0.82, 65), "face": (f2, (-1, -0.45, 0.02), 1.7, 1.42, 85)}
        tests(Woman(path, kept_), [(v, *J[v]) for v in want], opt("--looks", os.path.join(ROOT, "renders", "iliad", "briseis")))
        print("LOOKED", flush=True)
