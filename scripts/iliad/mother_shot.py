"""Episode 1, scene 10, "The mother": Achilles calls, and she comes in as mist. Shots and times are in mother_cut.py.

    blender -b --factory-startup -P scripts/iliad/mother_shot.py -- --shot 1 [--frames 60:130 | --frame 80,120 | --t 6.0,12.5] [--every 1]
        [--grey | --traced (in Cycles)] [--res 960x540] [--samples 24] [--part 0/2] [--out folder]
The finished picture is made in two layers, for Cycles needs longer for the mist than for all the rest: --traced --layer base,
then --layer mist (in Eevee), then --join, all with the same --shot and --out. --resume leaves the frames that are there; --most 30 stops after 30 new ones and says how many are LEFT.
Frames are the scene's own (1 = its first). --grey: the first gate, plain and quick, every second frame. Into renders/iliad/mother/.
He is achilles.py moved by achilles_move.py; the shore is shore.py and sea.py under grey.py's sky, unchanged. Here: what he
does, the water going smooth, the mist, and the hollow where she sits.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import achilles_move as M
import mother_cut as cut
import shore, grey
from mother_cut import B, E, L, keys
from sculpt import sstep

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
GREY = "--grey" in argv
LAYER = opt("--layer", "")

# ---------------------------------------------------------------- what he does

K, R_ = M.KNEE, M.REACH
OPEN = M.arm((24, -41, 58), (0.25, -0.85, 0.25), (0.45, 0.1, -0.88), (14, 20, 12), lean=(0.8, 0.1, -0.9))
GIVE = M.arm((15, -47, 60), (-0.12, -0.97, 0.10), (0.40, 0.1, -0.90), (9, 14, 8), lean=(0.8, 0.1, -0.9), sho=(0, -1.0, 0.4))
TAKE = M.arm((11, -30, 53), (-0.86, -0.25, 0.30), (-0.05, -1.0, 0.10), (42, 58, 38), lean=(1.0, 0.1, -0.5), thumb=20)
FIST = M.arm((17, -46, 50.5), (-0.10, -0.90, -0.25), (0.35, -0.25, 0.85), (72, 92, 58), lean=(0.9, 0.0, -0.5), thumb=35)
GRIP = M.arm((13, -52, 52), (-0.10, -0.92, -0.20), (0.75, -0.10, 0.55), (48, 62, 40), lean=(0.9, 0.0, -0.6), thumb=25, sho=(0, -1.2, 0))
AWAY = M.arm((37, -35, 57), (0.62, -0.72, 0.16), (0.10, 0.25, 0.95), (12, 16, 10), lean=(0.6, 0.4, -0.8), sho=(0.4, -0.6, 0.5))


def path(t, *P):
    """An arm that rests at each (time, pose) and moves from one to the next."""
    v = P[0][1]
    for (a, p), (b, q) in zip(P, P[1:]):
        if t >= a:
            v = M.mix(p, q, cut.ease(a, b, t))
    return v


def acting(t):
    tk = B(3)                               # while he talks and we hear only the sea
    left = path(t, (3.3, K["L"]), (5.3, R_["L"]), (L(0, 3) + 0.5, R_["L"]), (L(0, 3) + 2.7, K["L"]), (tk - 0.5, K["L"]), (tk + 0.4, OPEN), (tk + 1.3, OPEN),
                (tk + 2.0, GIVE), (tk + 2.7, OPEN), (tk + 3.7, TAKE), (tk + 4.6, TAKE), (tk + 5.4, FIST),
                (L(3, 3) + 0.2, FIST), (L(3, 3) + 1.1, AWAY), (L(3, 3) + 3.2, AWAY), (L(3, 3) + 4.6, K["L"]))
    right = path(t, (3.5, K["R"]), (5.6, R_["R"]), (L(0, 3) + 0.2, R_["R"]), (L(0, 3) + 2.3, K["R"]), (tk - 0.8, K["R"]), (tk + 0.1, GIVE), (tk + 0.9, OPEN),
                 (tk + 1.7, OPEN), (tk + 2.5, GIVE), (tk + 3.4, TAKE), (tk + 4.4, FIST), (L(3, 1) - 0.1, FIST), (L(3, 1) + 0.9, GRIP), (L(3, 2) + 1.2, GRIP),
                 (L(3, 2) + 2.2, FIST), (E(3) - 1.6, FIST), (E(3) + 0.2, K["R"]))
    # arms held out are never quite still
    held = cut.ease(4.5, 6.0, t) * (1 - cut.ease(L(0, 3) + 0.4, L(0, 3) + 2.0, t))
    for a, s in ((left, 0.0), (right, 1.9)):
        a["wri"] = a["wri"] + held * np.array((0.25 * math.sin(1.3 * t + s), 0.0, 0.45 * math.sin(0.9 * t + s) + 0.12 * math.sin(7.3 * t + s)))
    bow = keys(t, (3.0, 9), (5.2, -15), (L(0, 3) + 0.2, -13), (L(0, 3) + 2.6, 8), (B(1) + 1.6, 8), (B(1) + 3.4, -9), (B(2) + 1.8, -6), (B(2) + 3.4, 4),
               (tk - 0.4, 3), (tk + 0.8, -2), (L(3) - 0.6, -3), (L(3) + 0.3, -13), (L(3, 1) + 0.6, -7), (L(3, 3), -8), (L(3, 3) + 1.0, -12), (E(3), -8), (E(3) + 2.4, 6),
               (L(4, 2) + 1.0, 6), (L(4, 2) + 4.0, 11), (cut.END + 3.0, 10), (cut.END + 5.0, -4))
    turn = keys(t, (B(2) + 1.6, 0), (B(2) + 3.2, -9), (tk, -9), (tk + 1.0, -4), (L(3), -4), (L(3, 3) - 0.2, 0), (L(3, 3) + 1.0, 24), (E(3) - 0.4, 24), (E(3) + 1.2, -6), (cut.END, -6), (cut.END + 1.6, -14), (cut.END + 4.0, 2))
    weep = max(1 - cut.ease(3.0, 4.6, t), cut.ease(L(4, 2) + 1.4, L(4, 2) + 2.4, t) * (1 - cut.ease(B(5) - 0.5, B(5) + 1.0, t)))
    beat = (t % 2.7) / 2.7                  # a breath that catches three times, and goes out slowly
    sob = weep * max(0.0, math.sin(min(1, beat / 0.42) * math.pi * 3)) * (1 - beat / 0.55 if beat < 0.55 else 0)
    breath = 0.5 + 0.5 * math.sin(2 * math.pi * t / 3.9)
    s0, s1 = L(2) + 0.2, L(4) + 0.3         # her hand, down his hair, three slow times each
    strokes = [s0, s0 + 2.5, s0 + 5.0, s1, s1 + 2.9, s1 + 5.8, s1 + 8.7]
    stroke = max((math.sin(math.pi * (t - a) / 2.1) ** 2 if 0 < t - a < 2.1 else 0) for a in strokes)
    still = cut.ease(*cut.CALM, t) * (1 - cut.ease(*cut.GO, t))     # when she is there the wind is not
    return dict(L=left, R=right, bow=bow, turn=turn, breath=breath, sob=sob, t=t, wind=1 - 0.75 * still, stroke=stroke)


# ---------------------------------------------------------------- the shore, which listens

FAR = (15.0, 62.0)                          # where she comes up


def fan(cam, z, cols, rows, y0, y1, over=1.08):
    """shore.screen_grid for a camera that is turned to the side or looks down: it fills the picture to its corners."""
    c, mw = np.array(cam.matrix_world.translation), cam.matrix_world.to_3x3()
    half = 0.5 * cam.data.sensor_width / cam.data.lens * over
    corner = lambda sx, sy: mw @ Vector((sx * half, sy * half * 9 / 16, -1))
    across = [v.x / v.y for v in (corner(sx, sy) for sx in (-1, 1) for sy in (-1, 1))]
    h = c[2] - z
    down = [h * v.y / -v.z for v in (corner(-1, -1), corner(1, -1))]         # how far off the bottom of the picture meets the ground
    if y0 < c[1] + 3:                       # (the sand's near edge; the sea's stays where it is)
        y0 = c[1] + 0.92 * min(down)
    inv = np.linspace(1 / max(0.05, y0 - c[1]), 1 / (y1 - c[1]), rows)
    yy = 1 / inv
    X = c[0] + yy[:, None] * np.linspace(min(across), max(across), cols)[None]
    Y = np.broadcast_to(yy[:, None] + c[1], X.shape)
    dy = np.broadcast_to(np.abs(np.gradient(yy))[:, None], X.shape)
    return X.ravel(), Y.ravel().copy(), dy.ravel().copy()


shore.screen_grid = fan


def cool_sand():
    """The sand was coloured for a sunset; under this sky its brown would come and go from shot to shot."""
    for n in bpy.data.objects["sand"].active_material.node_tree.nodes:
        if n.type == "MIX":
            for i in (6, 7):
                if not n.inputs[i].is_linked:
                    r, g, b = n.inputs[i].default_value[:3]
                    m = 0.3 * r + 0.55 * g + 0.15 * b
                    n.inputs[i].default_value = (0.92 * (m + 0.42 * (r - m)), 0.92 * (m + 0.42 * (g - m)), 0.95 * (m + 0.42 * (b - m)), 1)


def white_froth():
    """Under a closed sky froth is lit from above, and hardly through: so more of it scatters back up, or it is grey."""
    n = [n for n in bpy.data.objects["sea"].active_material.node_tree.nodes if n.type == "MIX_SHADER" and not n.inputs[0].is_linked]
    assert len(n) == 1, "sea.py's froth has changed"
    n[0].inputs[0].default_value = 0.22


class Shore:
    def __init__(self, sc, cam, t0, t1, detail):
        grey.morning()
        self.place = p = shore.Place(sc, cam, cut.SEA0 + t0, cut.SEA0 + t1, detail)
        s = p.sea
        # a floor under the sea: the sand ends a few metres out, and past its end Cycles lit the froth from below, in a line
        m, nt, o_ = shore.new_mat("seabed")
        b = nt.nodes.new("ShaderNodeBsdfDiffuse")
        b.inputs[0].default_value = (0.10, 0.085, 0.07, 1)
        nt.links.new(b.outputs[0], o_.inputs[0])
        shore.obj("seabed", [(-9000, 3.0, -0.42), (9000, 3.0, -0.42), (9000, 60, -3.0), (-9000, 60, -3.0), (9000, 9500, -3.0), (-9000, 9500, -3.0)],
                  [(0, 1, 2, 3), (3, 2, 4, 5)], m)
        self.damp0 = [d.copy() for d in s.damp]
        far = np.hypot((s.x - FAR[0]) / 34.0, (s.y - FAR[1]) / 30.0)
        self.calm = sstep(1.5, 0.55, far + 0.22 * (shore.fbm(s.x * 0.05, s.y * 0.09, 3) - 0.5)).astype(np.float32)
        for w in s.waves:                   # the breakers that come in while she is there are small ones
            k = cut.ease(cut.CALM[0] + 2, cut.CALM[1] + 4, w.arrives - cut.SEA0) * (1 - cut.ease(cut.GO[0] - 1, cut.GO[1] + 2, w.arrives - cut.SEA0))
            w.gain *= 1 - 0.55 * k
        g = p.sand
        self.z0, self.look0 = g.z.copy(), g.look.copy()
        u, v = g.x - cut.SHE[0], g.y - cut.SHE[1]
        a = math.radians(14)                # she looks out to sea, turned a little to him
        ahead, side = v * math.cos(a) - u * math.sin(a), u * math.cos(a) + v * math.sin(a)
        rough = shore.fbm(g.x * 5 + 3, g.y * 5, 4) - 0.5
        d = np.sqrt((side / 0.215) ** 2 + (ahead / 0.165) ** 2) + 0.55 * rough
        self.near = n = np.nonzero((np.abs(side) < 0.6) & (ahead > -0.5) & (ahead < 1.0))[0]
        d, ahead, side, rough = d[n], ahead[n], side[n], rough[n]
        # where the weight was, deepest at the back; and the two shallow troughs of her legs, running out to the heels
        seat = sstep(1.35, 0.15, d) * (0.030 + 0.010 * sstep(0.12, -0.12, ahead))
        legs = sum(np.exp(-((side - s * (0.085 + 0.05 * ahead)) / 0.052) ** 2) for s in (-1, 1)) * sstep(0.02, 0.16, ahead) * sstep(0.74, 0.50, ahead + 0.25 * rough)
        self.dent = -np.maximum(seat, 0.011 * legs) + 0.0045 * np.exp(-((d - 1.45) / 0.26) ** 2) * sstep(0.25, -0.05, ahead) * (1 + 1.5 * rough)
        self.inside = ((d < 1.5) & (ahead < 0.20)).astype(np.float32)         # water stands only where she sat: the beach falls away below it
        self.level = float(np.percentile(self.z0[self.near][np.abs(d - 1.0) < 0.12], 25)) - 0.012 if len(self.near) else 0.0
        # the spit of land runs on to the left, out of the picture: the shared one was made for a camera that never looks there
        me, c = bpy.data.objects["spit"].data, cam.matrix_world.translation
        P = np.empty(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", P)
        P = P.reshape(-1, 3)
        dx, dy = P[:, 0] - c.x, P[:, 1] - c.y
        az, far = np.degrees(np.arctan2(dx, dy)), np.hypot(dx, dy)
        az = np.where(az < -22, -22 + (az + 22) * 5, az)
        low = sstep(-22, -27, az)           # dunes there, not a wall
        P[:, 2] *= 1 - low * (0.72 - 0.75 * (shore.fbm(az * 0.45 + 3, 0 * az, 4) - 0.35))
        az = np.radians(az)
        P[:, 0], P[:, 1] = c.x + far * np.sin(az), c.y + far * np.cos(az)
        me.vertices.foreach_set("co", P.ravel())
        me.update()

    def set(self, t, steps):
        s, g = self.place.sea, self.place.sand
        k = cut.ease(*cut.CALM, t) * (1 - cut.ease(*cut.GO, t))
        s.damp = [d0 * (1 - 0.86 * k * self.calm) for d0 in self.damp0]
        s.lost = sum(q.lost * (d ** 2)[:, None] for q, d in zip(s.tiles, s.damp))
        if len(self.near):
            press, fill = cut.ease(*cut.SIT, t), cut.ease(*cut.FILL, t)
            n = self.near
            z, look = self.z0[n] + press * self.dent, self.look0[n].copy()
            if fill:
                low = float(z.min())
                level = low + (self.level - low) * fill
                pool = sstep(-0.001, 0.0015, level - z) * self.inside
                z = np.where(self.inside > 0.5, np.maximum(z, level), z)
                look[:, 1], look[:, 3] = np.maximum(look[:, 1], pool), np.maximum(look[:, 3], pool)
            g.z[n], g.look[n] = z, look
            g.shown = None
        self.place.set(cut.SEA0 + t, steps)


# ---------------------------------------------------------------- she

class Mist:
    """Soft pictures of vapour, always turned to the camera, many and faint. It lies on the water, comes in against the
    wind, and gathers at his side about as high as someone sitting."""
    def __init__(self, sc, cam, n=64):
        rng = np.random.default_rng(21)
        self.cam, self.n = cam, n
        m = bpy.data.materials.new("mist")
        m.use_nodes = True
        m.surface_render_method = "BLENDED"
        nt = m.node_tree
        nt.nodes.clear()
        N, K_ = nt.nodes.new, nt.links.new
        uv, ob = N("ShaderNodeTexCoord"), N("ShaderNodeObjectInfo")
        ctr = N("ShaderNodeVectorMath")
        ctr.operation = "SUBTRACT"
        ctr.inputs[1].default_value = (0.5, 0.5, 0)
        K_(uv.outputs["UV"], ctr.inputs[0])
        ln = N("ShaderNodeVectorMath")
        ln.operation = "LENGTH"
        K_(ctr.outputs[0], ln.inputs[0])
        rim = N("ShaderNodeMapRange")
        rim.interpolation_type = "SMOOTHERSTEP"
        rim.inputs["From Min"].default_value, rim.inputs["From Max"].default_value = 0.5, 0.0
        K_(ln.outputs["Value"], rim.inputs["Value"])
        nz = N("ShaderNodeTexNoise")
        nz.noise_dimensions = "4D"
        nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value, nz.inputs["Roughness"].default_value = 2.1, 5.0, 0.55
        self.w = N("ShaderNodeMath")
        self.w.operation = "MULTIPLY_ADD"
        self.w.inputs[1].default_value = 40.0
        K_(ob.outputs["Random"], self.w.inputs[0])
        K_(uv.outputs["UV"], nz.inputs["Vector"])
        K_(self.w.outputs[0], nz.inputs["W"])
        br = N("ShaderNodeMapRange")
        br.inputs["From Min"].default_value, br.inputs["From Max"].default_value = 0.42, 0.70
        K_(nz.outputs["Fac"], br.inputs["Value"])
        al = N("ShaderNodeMath")
        al.operation = "MULTIPLY"
        K_(rim.outputs[0], al.inputs[0])
        K_(br.outputs[0], al.inputs[1])
        al2 = N("ShaderNodeMath")
        al2.operation = "MULTIPLY"
        K_(al.outputs[0], al2.inputs[0])
        K_(ob.outputs["Alpha"], al2.inputs[1])
        em, tr, mx, out = N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader"), N("ShaderNodeOutputMaterial")
        em.inputs[0].default_value, em.inputs[1].default_value = (0.60, 0.645, 0.68, 1), 1.0
        K_(al2.outputs[0], mx.inputs[0])
        K_(tr.outputs[0], mx.inputs[1])
        K_(em.outputs[0], mx.inputs[2])
        K_(mx.outputs[0], out.inputs[0])
        me = bpy.data.meshes.new("puff")
        me.from_pydata([(-0.5, -0.5, 0), (0.5, -0.5, 0), (0.5, 0.5, 0), (-0.5, 0.5, 0)], [], [(0, 1, 2, 3)])
        me.uv_layers.new(name="uv")
        me.uv_layers[0].data.foreach_set("uv", np.array((0, 0, 1, 0, 1, 1, 0, 1), np.float32))
        me.materials.append(m)
        self.obs = []
        for i in range(n):
            o = bpy.data.objects.new(f"mist{i}", me)
            o.visible_shadow = False
            sc.collection.objects.link(o)
            self.obs.append(o)
        self.off, self.lag = rng.normal(0, 1, (n, 3)).clip(-2, 2), rng.random(n)
        self.size, self.ph = rng.uniform(0.7, 1.35, n), rng.random((n, 2)) * 6.28
        # where each veil comes to rest, from where she sits (m), its size and how thick it is. Never a figure, but what is
        # there has the weight of one: broad and low, narrower above, leaning to him; and wisps that lie about on the sand
        g, self.home, self.big, self.thick = rng.normal(0, 1, (n, 3)).clip(-1.8, 1.8), np.zeros((n, 3)), np.zeros(n), np.zeros(n)
        for i in range(n):
            u = i / n
            if u < 0.34:                    # her lap
                self.home[i], self.big[i], self.thick[i] = (0.17 * g[i, 0], 0.10 + 0.17 * g[i, 1], 0.20 + 0.06 * g[i, 2]), 0.50, 1.0
            elif u < 0.64:                  # her back and shoulders
                self.home[i], self.big[i], self.thick[i] = (-0.05 + 0.09 * g[i, 0], 0.08 * g[i, 1], 0.52 + 0.11 * g[i, 2]), 0.40, 1.15
            elif u < 0.76:                  # and above them, bent toward him
                self.home[i], self.big[i], self.thick[i] = (-0.13 + 0.05 * g[i, 0], 0.02 + 0.05 * g[i, 1], 0.80 + 0.05 * g[i, 2]), 0.27, 1.0
            else:
                self.home[i], self.big[i], self.thick[i] = (0.42 * g[i, 0], 0.30 + 0.45 * g[i, 1], 0.09 + 0.03 * abs(g[i, 2])), 0.55, 0.55

    def set(self, t):
        up = cut.ease(cut.COME[0] - 1.0, cut.COME[0] + 0.8, t)
        self.w.inputs[2].default_value = 0.16 * t
        q = self.cam.matrix_world.to_quaternion()
        far, she = np.array((*FAR, 0.9)), np.array((*cut.SHE, 0.0))
        for i, o in enumerate(self.obs):
            a, b = cut.COME
            u = cut.ease(a + 0.9 * self.lag[i], b - 0.9 + 0.9 * self.lag[i], t)
            go = cut.ease(cut.GO[0] + 0.8 * self.lag[i], cut.GO[1] - 0.8 + 0.8 * self.lag[i], t)
            s = (1 - u) ** 1.6              # how much of the way is left: most of it is over the far water
            c = she + (far - she) * s
            p = c + self.home[i] * (1 - s) + self.off[i] * np.array((9.0, 6.0, 0.55)) * s +0.05 * (1 + 6 * s) * np.array((math.sin(0.5 * t + self.ph[i, 0]), math.cos(0.4 * t + self.ph[i, 1]), 0.6 * math.sin(0.33 * t + self.ph[i, 1])))
            p = p + go * np.array((0.35, 1.9, 0.10)) * (0.6 + 0.8 * self.lag[i])        # back over the water
            p[2] = max(p[2], 0.06 + 0.29 * s)
            z = self.size[i] * (self.big[i] * (1 - s) + 7.0 * s + 0.8 * go)
            o.location = p
            o.rotation_mode = "QUATERNION"
            flat = max(float(sstep(0.0, 0.3, s)), 0.9 if self.thick[i] < 0.6 else 0.0)                   # far out it lies low and level; close to, it is round
            o.rotation_quaternion = q @ Matrix.Rotation((self.ph[i, 0] - math.pi) * (1 - flat), 4, "Z").to_quaternion()
            o.scale = (z * (1 + 0.5 * flat), z * (1 - 0.4 * flat), 1)
            near = float(sstep(0.8, 1.9,math.dist(p, self.cam.location)))      # none right before the lens
            o.color = (1, 1, 1, up * (0.20 * self.thick[i] * (1 - min(1, 4 * s)) + 0.27 * min(1, 4 * s)) * (1 - go) * near)
            o.hide_render = o.color[3] < 0.002


# ---------------------------------------------------------------- the shot

def main():
    T = time.time()
    n = int(opt("--shot", "1"))
    name, first, last, view = cut.shots()[n - 1]
    sc = bpy.context.scene
    sc.render.fps = cut.FPS
    if "--t" in argv:
        frames = [round(float(v) * cut.FPS) + 1 for v in opt("--t", "").split(",")]
    elif "--frame" in argv:
        frames = [int(v) for v in opt("--frame", "").split(",")]
    else:
        a, b = (int(v) for v in opt("--frames", f"{first}:{last}").split(":"))
        step = int(opt("--every", "2" if GREY else "1"))        # (counted on the scene's clock, so the shots join in time)
        frames = [f for f in range(first, last + 1) if a <= f <= b and (f - 1) % step == 0]
    i, k = (int(v) for v in opt("--part", "0/1").split("/"))
    frames = frames[i::k]
    cam = shore.camera(sc, **cut.CAMERAS[view])
    small = view in ("wide", "hollow")
    him = M.Achilles(hair=0.06 if GREY else 0.3 if small else 1.0 if view == "hands" else 0.7)
    him.grey_day(cycles="--traced" in argv)
    if GREY:
        cam.data.dof.use_dof = False
        for o in him.objs:
            for mod in list(o.modifiers):
                o.modifiers.remove(mod)
    place = Shore(sc, cam, cut.time(first), cut.time(last), float(opt("--detail", "0.3" if GREY else "0.7")))
    at, G = Vector((*cut.AT, 0.0)), place.place.sand
    under = np.hypot(G.x - at.x, G.y - at.y) < 0.45
    at.z = float(np.percentile(shore.sand_height(*(v.ravel() for v in np.meshgrid(np.linspace(-0.4, 0.4, 24) + at.x, np.linspace(-0.4, 0.4, 24) + at.y))), 60)) - 0.012
    W = Matrix.Translation(at) @ Matrix.Rotation(math.pi - math.radians(cut.FACING), 4, "Z")
    him.place(W)
    him.by["cloak"].matrix_world = Matrix.Translation((0, 0, 0.012)) @ W
    rng, steps = np.random.default_rng(6), []       # the way he came, from the camp on the left
    for j in range(14):
        d, a = 0.55 + 0.62 * j, math.radians(205 + 0.8 * j)
        side, h = "LR"[j % 2], a + math.pi
        off = 0.10 if side == "L" else -0.10
        steps.append((at.x + d * math.cos(a) - off * math.sin(h), at.y + d * math.sin(a) + off * math.cos(h), h + rng.normal(0, 0.06), side, 3.5 + j * 0.6))       # (half washed out: he has sat here a while)
    mist = Mist(sc, cam)
    man = bpy.data.collections.new("man")
    for o in him.objs:
        man.objects.link(o)
    for nm, d, watts in (("edge", (2.6, 2.4, 1.8), 95), ("edge_left", (-2.4, 2.4, 1.7), 60)):       # the pale sky at his edges
        ld = bpy.data.lights.new(nm, "AREA")
        ld.energy, ld.size, ld.color, ld.specular_factor = watts, 1.4, (0.93, 0.97, 1.0), 0.4
        o = bpy.data.objects.new(nm, ld)
        sc.collection.objects.link(o)
        o.location = at + Vector((0, 0, 0.5)) + Vector(d)
        o.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
        o.light_linking.receiver_collection = man
    shore.setup(sc, tuple(int(v) for v in opt("--res", "640x360" if GREY else "960x540").split("x")), int(opt("--samples", "4" if GREY else "24")), "--traced" in argv)
    c = sc.cycles
    c.transparent_max_bounces = 80          # (she is 64 veils, one behind the other)
    c.use_light_tree = False                # two lamps and a sky need no sorting: a third less time, the same picture
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 2, 2
    if GREY:
        sc.eevee.use_raytracing = False
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = 0.12
    out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "mother", ("grey" if GREY else "lit"), name))
    os.makedirs(out, exist_ok=True)
    print(f"BUILT {name} {time.time() - T:.1f} s, {len(frames)} frames", flush=True)
    if LAYER:                               # light as it is, to be put together and graded in join()
        sc.render.image_settings.file_format, sc.render.image_settings.color_depth = "OPEN_EXR", "16"
        sc.render.image_settings.color_mode = "RGBA" if LAYER == "mist" else "RGB"
        sc.render.image_settings.exr_codec = "DWAA"         # (a tenth of the size, and no one can see it)
    if LAYER == "mist":                     # only she; all the rest cuts out of her what it hides
        sc.render.engine = "BLENDER_EEVEE"
        sc.render.film_transparent, sc.eevee.use_raytracing, sc.compositing_node_group = True, False, None
    cooled, made, most = False, 0, int(opt("--most", "1000000"))
    for i, f in enumerate(frames):
        if made >= most:
            print(f"LEFT {len(frames) - i}", flush=True)
            break
        T = time.time()
        t = cut.time(f)
        sc.render.filepath = os.path.join(out, f"{f:04d}{LAYER and '_' + LAYER}.{'exr' if LAYER else 'png'}")
        if "--resume" in argv and os.path.exists(sc.render.filepath):
            continue
        him.pose(**acting(t))
        place.set(t, steps)
        if not cooled:
            grey.cool()
            cool_sand()
            if "--traced" in argv:
                white_froth()
            cooled = True
        mist.set(t)
        if LAYER == "mist":                 # (every frame: the sea, the sand and the spray are only made when they are first set)
            for o in sc.objects:
                if o.type in ("MESH", "CURVES", "CURVE", "POINTCLOUD") and o not in mist.obs:
                    o.is_holdout = True
        if LAYER == "mist" and all(o.hide_render for o in mist.obs):
            continue
        if LAYER == "base":
            for o in mist.obs:
                o.hide_render = True
        U = time.time()
        bpy.ops.render.render(write_still=True)
        made += 1
        print(f"FRAME {f} set {U - T:.2f} s, rendered {time.time() - U:.2f} s", flush=True)
    else:
        print("LEFT 0", flush=True)


def join():
    """Puts the mist over the rest, in light and not in colours, and grades it like every other picture."""
    sc = bpy.context.scene
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look, sc.view_settings.exposure = "AgX - Medium High Contrast", 0.12
    sc.render.image_settings.file_format = "PNG"
    d = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "mother", "lit", cut.shots()[int(opt("--shot", "1")) - 1][0]))

    def read(p):
        im = bpy.data.images.load(p)
        a = np.empty(im.size[0] * im.size[1] * im.channels, np.float32)
        im.pixels.foreach_get(a)
        size = tuple(im.size)
        a = a.reshape(-1, im.channels)
        bpy.data.images.remove(im)
        return a, size
    done = 0
    for n in sorted(os.listdir(d)):
        if not n.endswith("_base.exr"):
            continue
        a, size = read(os.path.join(d, n))
        px = np.ones((len(a), 4), np.float32)
        px[:, :3] = a[:, :3]
        m = os.path.join(d, n.replace("_base", "_mist"))
        if os.path.exists(m):
            v, s2 = read(m)
            assert s2 == size, f"{m}: {s2}, not {size}"
            assert (v[:, 3] > 0.98).mean() < 0.02, f"{m}: something in it is solid, and it should hold only mist"
            px[:, :3] = px[:, :3] * (1 - v[:, 3:4]) + v[:, :3]
        im = bpy.data.images.new("whole", *size, float_buffer=True)
        im.pixels.foreach_set(px.ravel())
        im.save_render(os.path.join(d, n.replace("_base.exr", ".png")), scene=sc)
        bpy.data.images.remove(im)
        done += 1
    print(f"JOINED {done}", flush=True)


def check():
    """Every frame's movement in numbers, without pictures: speed and jerks of his joints, arms at full stretch, wrists
    twisted too far, and hands inside his legs. Prints the worst of each and when; what a person can't do is a fault."""
    N = round(cut.LENGTH * cut.FPS)
    J, W, reach, twist, into = {}, {}, [], [], []
    for f in range(1, N + 1):
        p = acting(cut.time(f))
        B_ = M.Achilles.bones(None, p["L"], p["R"], p["bow"], p["turn"], 0.0)
        for s in "LR":
            for part in ("fore", "hand", "index2", "thumb2"):
                J.setdefault(s + part, []).append(B_[s + part][2])
            v = B_[s + "fore"][0].T @ B_[s + "hand"][0]
            W.setdefault(s, []).append(B_[s + "hand"][0])
            reach.append((np.linalg.norm(p[s]["wri"] - M.A.SHO - p[s]["sho"]) / (M.UP + M.FORE), s, f))
            twist.append((math.degrees(math.acos(min(1, max(-1, (np.trace(v) - 1) / 2)))), s, f))
            tips = np.array([B_[s + n][2] for n in ("hand", "index0", "index2", "middle2", "pinky2")])
            tips[:, 0] = np.abs(tips[:, 0])
            into.append((float(M.A.leg(tips.astype(np.float32)).min()), s, f))
    at = lambda f: f"{cut.time(f):.2f} s"
    for k, v in J.items():
        v = np.array(v)
        s = np.linalg.norm(np.diff(v, axis=0), axis=1) * cut.FPS
        a = np.linalg.norm(np.diff(v, 2, axis=0), axis=1)
        print(f"JOINT {k:8s} fastest {s.max():5.0f} cm/s at {at(int(s.argmax()) + 1)}, biggest jerk {a.max():.2f} cm at {at(int(a.argmax()) + 2)}")
    for k, v in W.items():
        d = [math.degrees(math.acos(min(1, max(-1, (np.trace(a.T @ b) - 1) / 2)))) * cut.FPS for a, b in zip(v, v[1:])]
        print(f"HAND {k} turns at most {max(d):.0f} degrees/s at {at(int(np.argmax(d)) + 1)}")
    r, s, f = max(reach)
    print(f"REACH at most {r:.3f} of the arm ({s}, {at(f)})")
    r, s, f = max(twist)
    print(f"TWIST of a hand from its forearm, against how it was sculpted: at most {r:.0f} degrees ({s}, {at(f)})")
    r, s, f = min(into)
    print(f"LEGS: a hand comes to {r:.1f} cm of the skin ({s}, {at(f)}); {len({f for d, _, f in into if d < -0.5})} frames inside")


if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    check() if "--check" in argv else join() if "--join" in argv else main()
