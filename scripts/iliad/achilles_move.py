"""Moves the seated Achilles (achilles.py): his arms and fingers, his head, his breath, the stir of his hair.

    him = achilles_move.Achilles()              # loads renders/cache/achilles.blend into the scene
    him.grey_day(cycles=False)                  # his skin for a grey sky; for Cycles, paler still
    him.place(matrix)                           # where he sits; he faces -Y in his own frame
    him.pose(L=KNEE["L"], R=KNEE["R"], bow=0, turn=0, breath=0, sob=0, t=0, wind=1)

Legs, seat and cloak never move. An arm is told where the wrist is, where the fingers point, where the back of the hand
looks, how far the fingers are bent, and where the elbow leans; the elbow follows from the length of his bones. All in the
left arm's terms, in cm, like achilles.py (the right is mirrored). mix(a, b, k) goes from one arm to another.

    blender -b --factory-startup -P scripts/iliad/achilles_move.py -- [--look knees,reach,...] [--view back,right] [--res 640x560]
renders tests of the poses in POSES into renders/iliad/achilles/move_*.png.
"""
import bpy, math, os, sys
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles as A

V3, sstep = A.V3, A.sstep
unit = lambda v: np.asarray(v, float) / np.linalg.norm(v)
REST = A.FREE["L"]
UP, FORE = np.linalg.norm(REST["elb"] - A.SHO), np.linalg.norm(REST["wri"] - REST["elb"])
FINGERS = ("index", "middle", "ring", "pinky", "thumb")
TURNS = 24                                  # how many steps the turn of the wrist is spread over, up the forearm (6 showed as stripes)


def arm(wri, to, back, curl=(17, 24, 15), fan=(0, 2, 5, 9), lean=(1.0, 0.25, -0.35), thumb=0.0, sho=(0, 0, 0)):
    """lean: where the elbow would fall if it could; thumb: degrees in toward the palm; sho: the shoulder's own move."""
    return {k: np.array(v, float) for k, v in dict(wri=wri, to=to, back=back, curl=curl, fan=fan, lean=lean, thumb=thumb, sho=sho).items()}


def mix(a, b, k):
    out = {n: a[n] * (1 - k) + b[n] * k for n in a}
    if 0 < k < 1:                           # a hand turns evenly from one way of lying to the other: mixed as plain directions it flips
        p, q = (Matrix(frame(v["to"], v["back"]).tolist()).to_quaternion() for v in (a, b))
        M = np.array(p.slerp(q, k).to_matrix())
        out["to"], out["back"] = -M[:, 2], M[:, 0]
    return out


KNEE = {"L": arm((12.5, -48.5, 47.3), (-0.30, -0.62, -0.72), (0.15, -0.70, 0.55), (26, 34, 22), (0, 4, 9, 15), lean=(0.8, 0.0, -0.6)),
        "R": arm((16.0, -51.8, 47.8), (-0.12, -0.56, -0.82), (0.10, -0.80, 0.50), (17, 27, 17), (0, 5, 8, 13), lean=(0.8, 0.0, -0.6))}
# held out over the water, palms half up: asking
REACH = {"L": arm((22.0, -52.5, 62.0), (-0.10, -0.96, 0.10), (0.62, 0.10, -0.55), (10, 15, 9), (0, 2, 5, 9), lean=(0.7, 0.1, -1.0), sho=(0.3, -1.6, 0.9)),
         "R": arm((23.5, -51.5, 59.5), (-0.05, -0.97, 0.02), (0.70, 0.10, -0.45), (13, 19, 11), (0, 2, 6, 10), lean=(0.7, 0.1, -1.0), sho=(0.2, -1.4, 0.7))}


def turned(axis, a):
    return np.array(Matrix.Rotation(a, 3, Vector(axis)))


def frame(to, back):
    z = -unit(to)
    x = unit(np.asarray(back, float) - z * np.dot(back, z))
    return np.stack([x, np.cross(z, x), z], 1)


def finger(curl, fan, thumb):
    """How each finger bone lies in the hand's frame: name -> (joint, its rotation from REST) for its three bones."""
    was, now = REST["J"], A.joints(dict(curl=curl, fan=fan))
    out, (c0, f0) = {}, (REST["curl"], REST["fan"])
    for i, n in enumerate(FINGERS[:4]):
        d0 = unit((0, was[n][0][1] * 0.36, -1.0))
        ax, a, L = unit(np.cross(d0, (-1.0, 0, 0))), 0.0, []
        for k in range(3):
            s = (0.6, 1.0, 0.6)[k]
            a += math.radians((curl[k] + fan[i] * s) - (c0[k] + f0[i] * s))
            L.append((was[n][k], now[n][k], turned(ax, a)))
        out[n] = L
    J, a = was["thumb"], math.radians(float(thumb))
    ax, p, L = unit((0.25, 0.25, 1.0)), np.array(J[0]), []
    for k in range(3):
        R = turned(ax, -a * (0.5, 0.8, 1.0)[k])
        L.append((J[k], p.copy(), R))
        p = p + R @ (J[k + 1] - J[k])
    out["thumb"] = L
    return out


def seg_near(P, a, b):
    """How far along a-b each point is (cm, unclipped), and how far from the line."""
    z = unit(b - a)
    t = (P - a) @ z
    return t, np.linalg.norm(P - a - t[:, None] * z, axis=1)


class Achilles:
    def __init__(self, path=os.path.join(A.ROOT, "renders", "cache", "achilles.blend"), hair=1.0):
        """hair: how much of it, 0 to 1."""
        with bpy.data.libraries.load(path) as (src, dst):
            dst.objects = [n for n in src.objects if hair or "hair" not in n]
        self.objs = [o for o in dst.objects if o]
        for o in self.objs:
            bpy.context.scene.collection.objects.link(o)
        self.by = {o.name.split(".")[0].replace(A.P_, ""): o for o in self.objs}
        self.X = {}
        for n in ("body", "tunic", "cord"):
            P = np.empty(len(self.by[n].data.vertices) * 3, np.float32)
            self.by[n].data.vertices.foreach_get("co", P)
            self.X[n] = P.reshape(-1, 3) * 100
        self.W = {n: self.bind(P, n == "body") for n, P in self.X.items()}
        if "hair" in self.by:
            hc = self.by["hair"].data
            P = np.empty(len(hc.points) * 3, np.float32)
            hc.position_data.foreach_get("vector", P)
            P = P.reshape(len(hc.curves), -1, 3) * 100
            q = A.in_head(P[:, ::2]).astype(np.float32)         # strands that spring off his crown in a loop: a few are hair, many are wire
            up = q[..., 2] > 1.0
            off = np.zeros(up.shape, np.float32)
            off[up] = A.head(q[up])
            wild = np.nonzero((off.max(1) > 2.3) & (np.random.default_rng(5).random(len(P)) > 0.08))[0]
            assert len(wild) < 0.2 * len(P), f"{len(wild)} of {len(P)} strands stand off his head: the hair has changed, look at it"
            if len(wild):
                hc.remove_curves(indices=wild.tolist())
            print(f"STRAY strands taken out: {len(wild)} of {len(P)}", flush=True)
            if hair < 1:                    # fewer strands, and thicker: for tests, and where he is small
                n = len(hc.curves)
                hc.remove_curves(indices=np.nonzero(np.random.default_rng(3).random(n) > hair)[0].tolist())
                r = np.empty(len(hc.points), np.float32)
                hc.attributes["radius"].data.foreach_get("value", r)
                hc.attributes["radius"].data.foreach_set("value", r * min(5.0, hair ** -0.6))
            P = np.empty(len(hc.points) * 3, np.float32)
            hc.position_data.foreach_get("vector", P)
            self.H = P.reshape(len(hc.curves), -1, 3) * 100
            v = np.linspace(0, 1, self.H.shape[1])
            # the ends lie on his back and shoulders and are left behind a little when he turns his head
            low = sstep(66.0, 50.0, self.H[..., 2])
            self.hw = (1 - 0.72 * low * sstep(0.2, 0.9, v)[None]).astype(np.float32)
            self.push = {0: 0.0, **{b: self.clear(b) for b in (-18, 12)}}

    def grey_day(self, cycles=False):
        """His skin was mixed for a warm sun: under a closed sky it must be paler and greyer. Hair casts no shadow (nobody
        can see it, and in Eevee it takes a frame from 5 s to 13)."""
        nt = self.by["body"].active_material.node_tree
        b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        was = b.inputs["Base Color"].links[0].from_socket
        hs = nt.nodes.new("ShaderNodeHueSaturation")
        hs.inputs["Hue"].default_value, hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = 0.512, 0.66 if cycles else 0.80, 0.88
        nt.links.new(was, hs.inputs["Color"])
        nt.links.new(hs.outputs[0], b.inputs["Base Color"])
        b.inputs["Subsurface Weight"].default_value = 0.10 if cycles else 0.12
        if "hair" in self.by:
            self.by["hair"].visible_shadow = cycles

    def clear(self, bow):
        """How far his hair must give way to his back, when his head is bent by so much: worked out once, then mixed."""
        r = turned((1, 0, 0), math.radians(bow)).astype(np.float32)
        a = A.NECK.astype(np.float32)
        Y = self.H + self.hw[..., None] * ((self.H - a) @ r.T - (self.H - a))
        near = np.nonzero((Y[..., 2] < 66) & (Y[..., 1] > 0.5) & (np.abs(Y[..., 0]) < 18))      # (what hangs in front of his shoulders hangs free)
        P, start = Y[near].astype(np.float32), Y[near].copy()

        def f(p):
            return np.minimum(A.under_hair(p), A.nape(p))
        for _ in range(3):
            d = f(P)
            i = np.nonzero(d < 0.2)[0]
            g = A.S.grad(f, P[i])
            P[i] += g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-5) * (0.2 - d[i])[:, None]
        out = np.zeros_like(self.H)
        out[near] = P - start
        out *= np.minimum(1, 5.0 / np.maximum(np.linalg.norm(out, axis=-1, keepdims=True), 1e-5))
        for _ in range(3):                  # (evenly along each strand, or it kinks where it meets him)
            out[:, 1:-1] = 0.25 * out[:, :-2] + 0.5 * out[:, 1:-1] + 0.25 * out[:, 2:]
        return out

    # ------------------------------------------------------------ which bone moves what

    def bind(self, P, skin):
        """name -> (points, weights). An arm: upper, fore (without the turn of the wrist), wrist (with it), fingers."""
        W, n = {}, len(P)
        head = sstep(-1.0, 9.0, (P - A.NECK) @ unit(A.HEAD + A.RH @ V3(0, 2.2, -3.0) - A.NECK)) * sstep(17, 12, np.abs(P[:, 0]))
        W["head"] = head * (P[:, 2] > 56)
        if not skin:
            W["head"] *= 0.5
        for s, sx in (("L", 1), ("R", -1)):
            M = P * V3(sx, 1, 1)
            z1, z2 = unit(REST["elb"] - A.SHO), unit(REST["wri"] - REST["elb"])
            t, r = seg_near(M, A.SHO.astype(float), REST["elb"].astype(float))
            on = sstep(-5.0, 9.0, t) * sstep(16.0, 9.0, r) * (M[:, 0] > 4)
            t2, r2 = seg_near(M, REST["elb"].astype(float), REST["wri"].astype(float))
            past = t2 > 2
            on = np.where(past, (r2 < (9.5 if skin else 0)) & (M[:, 2] > 44), on * (M[:, 2] > 40))
            if skin:                        # his thighs and knees are near, and not his arms
                far = np.nonzero(on > 0)[0]
                on[far] *= A.leg(M[far].astype(np.float32)) > 0.8
            e = sstep(-3.6, 3.6, (M - REST["elb"]) @ unit(z1 + z2)) * (t > UP * 0.6)
            w = sstep(-2.8, 2.4, t2 - FORE)
            # the forearm's skin turns with the wrist, more the nearer to it: in TURNS steps, for the mean of two skins
            # turned far from each other is a thinner arm, pinched like the paper of a sweet
            tw = np.clip((t2 - 3.0) / (FORE - 4.0), 0, 1) * TURNS
            W[s + "up"], W[s + "fore"], W[s + "hand"] = on * (1 - e), on * e * (1 - w) * np.clip(1 - tw, 0, 1), on * e * w
            for k in range(1, TURNS + 1):
                W[f"{s}turn{k}"] = on * e * (1 - w) * np.clip(1 - np.abs(tw - k), 0, 1)
            if not skin:
                continue
            q = ((M - REST["wri"]) @ REST["M"]) / A.HAND
            hand = np.nonzero(W[s + "hand"] > 0)[0]
            best, D = None, []
            for f in FINGERS:
                J = REST["J"][f]
                D.append(np.min([np.linalg.norm(q[hand] - (J[k] + np.clip((q[hand] - J[k]) @ unit(J[k + 1] - J[k]), 0, np.linalg.norm(J[k + 1] - J[k]))[:, None] * unit(J[k + 1] - J[k])), axis=1) for k in range(3)], 0))
            best = np.argmin(D, 0)
            left = W[s + "hand"].copy()
            for i, f in enumerate(FINGERS):
                J, mine = REST["J"][f], hand[best == i]
                share = [sstep(-0.028, 0.028, (q[mine] - J[k]) @ unit((J[k + 1] - J[k]) if k == 0 else unit(J[k + 1] - J[k]) + unit(J[k] - J[k - 1]))) for k in range(3)]
                if f == "thumb":
                    share[0] = sstep(-0.02, 0.08, (q[mine] - J[0]) @ unit(J[1] - J[0]))
                for k in range(3):
                    g = np.zeros(n)
                    g[mine] = W[s + "hand"][mine] * np.prod(share[:k + 1], 0) * (1 - share[k + 1] if k < 2 else 1)
                    W[f"{s}{f}{k}"] = g
                    left -= g
            W[s + "hand"] = np.maximum(left, 0)
        total = sum(W[k] for k in W if k != "head")
        W["head"] = np.minimum(W["head"], 1 - np.clip(total, 0, 1))
        self.trunk = getattr(self, "trunk", {})
        return {k: (i, w[i][:, None].astype(np.float32)) for k, w in W.items() if len(i := np.nonzero(w > 1e-3)[0])}

    # ------------------------------------------------------------ where the bones are

    def bones(self, L, R, bow, turn, tilt):
        """name -> (rotation, moved from, moved to), in his frame, cm."""
        B = {}
        at = A.NECK.astype(float)
        Rh = turned((0, 0, 1), math.radians(turn)) @ turned((1, 0, 0), math.radians(bow)) @ turned((0, 1, 0), math.radians(tilt))
        B["head"] = (Rh, at, at)
        for s, a in (("L", L), ("R", R)):
            sho, wri = A.SHO + a["sho"], a["wri"]
            d = wri - sho
            n = min(np.linalg.norm(d), (UP + FORE) * 0.995)
            u = unit(d)
            wri = sho + u * n
            c = (UP ** 2 + n ** 2 - FORE ** 2) / (2 * UP * n)
            side = unit(a["lean"] - u * np.dot(a["lean"], u))
            elb = sho + u * UP * c + side * UP * math.sqrt(max(0, 1 - c * c))
            z0, y0 = unit(REST["elb"] - A.SHO), unit(REST["wri"] - REST["elb"])
            z1, y1 = unit(elb - sho), unit(wri - elb)

            def swing(p, q):                # the shortest way from p to q
                return np.array(Vector(p).rotation_difference(Vector(q)).to_matrix())
            U = swing(z0, z1)
            F = swing(U @ y0, y1) @ U
            Hn = frame(a["to"], a["back"])
            H = Hn @ REST["M"].astype(float).T
            # what is left of the hand's turn about the forearm
            v = F.T @ H
            x = Matrix(v.tolist()).to_quaternion()
            tw = 2 * math.atan2(np.dot((x.x, x.y, x.z), y0), x.w)
            tw = (tw + math.pi) % (2 * math.pi) - math.pi
            E0, W0 = REST["elb"].astype(float), REST["wri"].astype(float)
            B[s + "up"], B[s + "fore"] = (U, A.SHO.astype(float), sho), (F, E0, elb)
            for k in range(1, TURNS + 1):
                B[f"{s}turn{k}"] = (F @ turned(y0, tw * k / TURNS), E0, elb)
            B[s + "hand"] = (H, W0, wri)
            M0 = REST["M"].astype(float)
            for f, bs in finger(a["curl"], a["fan"], a["thumb"]).items():
                for k, (j0, j1, r) in enumerate(bs):
                    B[f"{s}{f}{k}"] = (Hn @ r @ M0.T, W0 + M0 @ (np.array(j0) * A.HAND), wri + Hn @ (np.array(j1) * A.HAND))
        for k in list(B):                   # the right arm is the left one in a mirror
            if k[0] == "R":
                S = np.diag((-1.0, 1, 1))
                B[k] = (S @ B[k][0] @ S, S @ B[k][1], S @ B[k][2])
        return B

    # ------------------------------------------------------------ and all of him there

    def heave(self, P, breath, sob):
        """The chest fills, forward and up; a sob lifts the shoulders and lets them fall."""
        z = P[:, 2]
        k = sstep(24, 44, z) * sstep(66, 56, z)
        top = sstep(38, 56, z)
        D = np.zeros_like(P)
        front = sstep(4, -10, P[:, 1]) - 0.55 * sstep(2, 12, P[:, 1])
        D[:, 1] -= 0.75 * breath * k * front
        D[:, 0] += 0.45 * breath * k * np.clip(P[:, 0] / 16, -1, 1)
        D[:, 2] += (0.45 * breath + 1.1 * sob) * top
        D[:, 1] -= 0.8 * sob * top
        return D

    def pose(self, L=None, R=None, bow=0.0, turn=0.0, tilt=0.0, breath=0.0, sob=0.0, t=0.0, wind=1.0, stroke=0.0):
        """bow, turn, tilt: his head, degrees from how it was sculpted (bow + is down, turn + to his left).
        stroke: 0 to 1, a hand no one sees goes down the hair at his right temple."""
        L, R = (dict(a) for a in (L or KNEE["L"], R or KNEE["R"]))
        lift = np.array((0, -0.8 * sob, 0.45 * breath + 1.1 * sob))
        L["sho"], R["sho"] = L["sho"] + lift, R["sho"] + lift
        B = self.bones(L, R, bow, turn, tilt)
        for n, P in self.X.items():
            D = np.zeros_like(P)
            on = np.zeros((len(P), 1), np.float32)
            for k, (i, w) in self.W[n].items():
                r, a, b = B[k]
                off = (b - a) if k != "head" else 0 * a
                D[i] += w * ((P[i] - a) @ r.T.astype(np.float32) + a + off - P[i]).astype(np.float32)
                if k != "head":
                    on[i] += w
            D += self.heave(P, breath, sob) * (1 - on)
            me = self.by[n].data
            me.vertices.foreach_set("co", ((P + D) / 100).astype(np.float32).ravel())
            me.update()
        if "hair" in self.by:
            r, a, _ = B["head"]
            X = self.H
            Y = X + self.hw[..., None] * ((X - a) @ r.T - (X - a))
            if bow:
                far = -18 if bow < 0 else 12
                Y += self.push[far] * min(1.2, bow / far)
            Y[..., 2] += (0.45 * breath + 1.1 * sob)
            Y[..., 1] -= 0.8 * sob
            K = X.shape[1]
            v = np.linspace(0, 1, K)[None] ** 1.8
            q = X[:, 0]
            ph = 0.42 * q[:, 0] + 0.30 * q[:, 1] + 0.36 * q[:, 2]
            sw = wind * (0.6 * np.sin(2.3 * t + ph)[:, None] + 0.4 * np.sin((3.9 * t + 1.7 * ph)[:, None] - 2.2 * v))
            Y[..., 0] += 0.75 * v * sw
            Y[..., 1] += 0.55 * v * wind * np.sin((1.7 * t + 1.3 * ph)[:, None] - 1.5 * v)
            if stroke:
                near = np.exp(-(((q - (A.HEAD + A.RH @ V3(-7.0, 0.5, 4.0))) / np.array((4.0, 5.0, 6.0))) ** 2).sum(1))[:, None]
                Y += (near * np.sin(math.pi * v))[..., None] * stroke * np.array((0.9, 1.3, -0.5))
            hc = self.by["hair"].data
            hc.position_data.foreach_set("vector", (Y / 100).astype(np.float32).ravel())
            hc.update_tag()

    def place(self, M):
        for o in self.objs:
            o.matrix_world = M.copy()


POSES = {"knees": dict(), "reach": dict(L=REACH["L"], R=REACH["R"], bow=-16, turn=5, breath=0.6),
         "half": dict(L=mix(KNEE["L"], REACH["L"], 0.5), R=mix(KNEE["R"], REACH["R"], 0.5), bow=-8), "weep": dict(bow=9, sob=1.0, breath=0.4)}

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    import time
    bpy.ops.wm.read_factory_settings(use_empty=True)
    T = time.time()
    him = Achilles(hair="--bald" not in argv)
    print(f"BOUND {time.time() - T:.1f} s", flush=True)
    out = os.path.join(A.ROOT, "renders", "iliad", "achilles")
    first = True
    for p in opt("--look", "knees,half,reach").split(","):
        T = time.time()
        him.pose(**POSES[p])
        print(f"POSE {p} {time.time() - T:.2f} s", flush=True)
        for v in opt("--view", "back,right").split(","):
            if first:
                A.look([v], tuple(int(n) for n in opt("--res", "640x560").split("x")))
                first = False
            else:
                d, dist, at, lens = A.VIEWS[v]
                d, cam = Vector(d).normalized(), bpy.context.scene.camera
                cam.location, cam.data.lens = Vector(at) + d * dist, lens
                cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
                bpy.context.scene.render.filepath = os.path.join(out, f"look_{v}.png")
                bpy.ops.render.render(write_still=True)
            os.replace(os.path.join(out, f"look_{v}.png"), os.path.join(out, f"move_{p}_{v}.png"))
