"""The loud sea, moving: open water, breakers that travel in, rear up and fall, foam, run-up on the sand, spray.

    water = sea.Sea(cam, cols, rows)         # the camera must stand still
    water.set(t)                             # any time in seconds, in any order

The mesh is laid evenly on the screen and never moves sideways, so everything that does not change (noise, where each
point reads the wave spectrum) is worked out once, and a frame costs only what moves. Each breaker has a number, a time
it reaches the beach and a gain; where it is at time t follows from how fast waves run over a shelving bottom.
"""
import bpy, math
import numpy as np
from concurrent.futures import ThreadPoolExecutor
import shore
from shore import SEA_Z, SUN, Sh, attr, fbm, mix, new_mat, noise, sky_at, sstep, vec

T0 = 3.0                                    # the moment the breakers below stand where the still wants them
THREADS = 6


# ---------------------------------------------------------------- open water

class Tile:
    """One square of wave spectrum. Holds heights and slopes at several degrees of blur along y (the direction the
    eye runs together at a distance), so far rows of the mesh read waves they can carry, and the spread of the rest."""
    N, LEVELS = 512, 9

    def __init__(self, L, kmin, kmax, seed, x, y, spread, wind=8.5, toward=-68.0, gain=1.0):
        N = self.N
        k = 2 * math.pi * np.fft.fftfreq(N, L / N)
        KX, KY = np.meshgrid(k, k, indexing="ij")
        K = np.hypot(KX, KY)
        K[0, 0] = 1
        w = (math.cos(math.radians(toward)), math.sin(math.radians(toward)))
        along = (KX * w[0] + KY * w[1]) / K
        Lw = wind ** 2 / 9.81
        S = np.exp(-1 / (K * Lw) ** 2) / K ** 4 * np.where(along > 0, along ** 2, 0.12 * along ** 2) * np.exp(-(K * 0.004) ** 2)
        S *= (K >= kmin) & (K < kmax)
        S[0, 0] = 0
        rng = np.random.default_rng(seed)
        h0 = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) * np.sqrt(S * 0.0081 / 2 * 0.5) * (2 * math.pi / L) * gain
        self.h0, self.om = (h0 * N * N).astype(np.complex64), np.sqrt(9.81 * K * (1 + (K / 370) ** 2)).astype(np.float32)
        half = slice(0, N // 2 + 1)
        kx, ky = KX[:, half].astype(np.float32), np.abs(KY[:, half]).astype(np.float32)
        self.d = [np.complex64(1), 1j * kx, 1j * ky]
        sig = [0.0] + [0.02 * 2 ** i for i in range(self.LEVELS - 1)]
        self.blur = [np.exp(-0.5 * (ky * s) ** 2 - 0.5 * (kx * s * 0.15) ** 2) for s in sig]
        self.step(0.0)
        var = self.lay[..., 1:].reshape(self.LEVELS, -1, 2).var(1)
        # where each point of the mesh reads
        lev = np.clip(np.log2(np.maximum(spread * 0.5, 1e-6) / 0.02) + 1, 0, self.LEVELS - 1.001)
        l0 = lev.astype(np.int64)
        f = (lev - l0).astype(np.float32)
        self.lost = np.maximum(var[0] - (var[l0] * (1 - f)[:, None] + var[l0 + 1] * f[:, None]), 0).astype(np.float32)
        u, v = x / L * N, y / L * N
        a, b = np.floor(u).astype(np.int64), np.floor(v).astype(np.int64)
        fu, fv = (u - a).astype(np.float32), (v - b).astype(np.float32)
        self.at, self.w = [], []
        for dl, wl in ((0, 1 - f), (1, f)):
            for da, wa in ((0, 1 - fu), (1, fu)):
                for db, wb in ((0, 1 - fv), (1, fv)):
                    self.at.append((((l0 + dl) * N + (a + da) % N) * N + (b + db) % N).astype(np.int32))
                    self.w.append((wl * wa * wb).astype(np.float32))

    def step(self, t):
        h = np.fft.ifft2(self.h0 * np.exp(-1j * self.om * np.float32(t))).real.astype(np.float32)
        H = np.fft.rfft2(h)
        jobs = [(b, d) for b in self.blur for d in self.d]
        with ThreadPoolExecutor(THREADS) as ex:
            r = list(ex.map(lambda q: np.fft.irfft2(H * q[0] * q[1], s=(self.N, self.N)).astype(np.float32), jobs))
        self.lay = np.stack([np.stack(r[i * 3:i * 3 + 3], -1) for i in range(self.LEVELS)])
        self.flat = self.lay.reshape(-1, 3)

    def read(self, sl):
        return sum(self.flat[i[sl]] * w[sl][:, None] for i, w in zip(self.at, self.w))


# ---------------------------------------------------------------- breakers

YS = np.linspace(0, 95, 3000)
# seconds from y to the beach: a wave this size runs at the root of g times the depth under its crest
TAU = np.concatenate([[0], np.cumsum(np.diff(YS) / np.sqrt(9.81 * (0.045 * YS[1:] + 0.52)))])
GX = np.linspace(-70, 70, 5600)
PUSH = 1.3                                  # how far a passing wave carries what floats on the water, metres
one = lambda v, a, b: np.interp(v, a, b)


class Wave:
    def __init__(self, s, arrives, gain):
        self.s, self.arrives, self.gain = s, arrives, gain
        self.bend = fbm(GX / 9.0 + 7 * s, 0 * GX + s, 3) - 0.5
        q = 2.8 * (fbm(GX / 9.0 + 13 * s, 0 * GX + 5 + s, 2) - 0.5)
        self.env = np.clip(0.60 + 0.55 * q, 0.22, 1.15)
        # where it stands highest it falls first, and from there the break runs both ways along the crest:
        # this many seconds before it reaches the beach
        self.falls = np.clip(np.interp(11.5, YS, TAU) + 2.0 * q + 0.7 * (fbm(GX * 0.8 + 11 * s, 0 * GX + 3, 4) - 0.5),
                             np.interp(3.2, YS, TAU), np.interp(32, YS, TAU))
        self.lag, self.reach = fbm(GX / 2.6 + 3 * s, 0 * GX + 2, 3), fbm(GX / 1.7 + 5 * s, 0 * GX + 8, 4)

    def at(self, t):
        """Its middle, height, front and back lengths now; None when it is far out or has run up the beach."""
        left = self.arrives - t
        if left <= 0 or left >= TAU[-1]:
            return None
        y = float(np.interp(left, TAU, YS))
        H = one(y, [0, 1.5, 4.6, 10.5, 19, 33, 60, 85], [0.03, 0.13, 0.30, 0.52, 0.50, 0.42, 0.22, 0]) * self.gain
        return y, H, one(y, [0, 1.5, 4.6, 10.5, 19, 33, 80], [0.18, 0.22, 0.30, 0.42, 0.7, 1.4, 4]), \
            one(y, [0, 1.5, 4.6, 10.5, 19, 33, 80], [0.5, 0.9, 1.5, 2.6, 4, 6, 12])

    def crest(self, y):
        return y + 0.05 * GX * (-1) ** self.s * min(1, y / 8) + 2.6 * y ** 0.5 * self.bend

    def lift(self, y):
        """How much of it stands up at each x: uneven far out, one long line of white near the beach."""
        return self.env + (0.80 - self.env) * float(sstep(6.5, 1.5, y))

    def fallen(self, y):
        """Seconds since it began to fall, at each x of GX, when its crest is at y; negative before."""
        return self.falls - np.interp(y, YS, TAU)

    def since(self, t, x, y):
        """Seconds since its crest went over the points (x, y); negative where it has yet to come."""
        far = y - 0.05 * x * (-1) ** self.s * np.minimum(1, y / 8) - 2.6 * np.sqrt(np.maximum(y, 0)) * np.interp(x, GX, self.bend)
        far = np.clip(far, 0, YS[-1])
        return np.interp(far, YS, TAU) - (self.arrives - t), far


def waves():
    rng = np.random.default_rng(17)
    out = [Wave(s, T0 + float(np.interp(y, YS, TAU)), 1.0) for s, y in ((1, 4.6), (2, 12.5), (3, 23.0), (4, 38.0))]
    a = out[0].arrives
    for s in range(0, -4, -1):
        a -= 3.6 + rng.uniform(-0.5, 0.5)
        out.append(Wave(s + 40, a, rng.uniform(0.7, 1.1)))
    a = out[3].arrives
    for s in range(5, 22):
        a += 4.1 + rng.uniform(-0.6, 0.6)
        out.append(Wave(s, a, rng.uniform(0.72, 1.12)))
    return out


def profile(u, f, b):
    return np.where(u < 0, np.exp(-(np.abs(u) / f) ** 1.7), 1 / (1 + (u / b) ** 2) * np.exp(-np.maximum(u, 0) / (b * 3)))


# ---------------------------------------------------------------- the sea

class Sea:
    def __init__(self, cam, cols=1500, rows=900):
        x, y, dy = shore.screen_grid(cam, SEA_Z, cols, rows, 0.05, 9000.0)
        self.x, self.y, self.cols, self.rows = x.astype(np.float32), y.astype(np.float32), cols, rows
        spread = np.maximum(dy, 0.004)
        self.tiles = [Tile(311.0, 0.0, 0.9, 1, x, y, spread), Tile(47.0, 0.9, 7.0, 2, x, y, spread), Tile(7.3, 7.0, 220.0, 3, x, y, spread, gain=1.15)]
        calm = 0.10 + 0.90 * sstep(4, 70, y)                 # the shelving bottom takes the swell down
        self.damp = [q.astype(np.float32) for q in (calm, calm, 0.45 + 0.55 * sstep(2, 25, y))]
        self.lost = sum(q.lost * (d ** 2)[:, None] for q, d in zip(self.tiles, self.damp))
        self.patch, self.fine, self.white = fbm(x * 0.35 + 2, y * 0.5, 4), fbm(x * 9, y * 9, 3), fbm(x * 0.2, y * 0.08, 3)
        self.flecks = sstep(0.60, 0.70, fbm(x * 0.42 + 5, y * 0.13 + 9, 4)).astype(np.float32)      # far out only bits of a crest break, never all of it
        self.bed = np.where(y < 4, shore.sand_height(x, np.minimum(y, 4.0)), -9).astype(np.float32)
        self.base = np.interp(x, GX, shore.shoreline(GX)) + 0.50
        self.waves = waves()
        n = max(1, rows // 24)
        self.parts = [slice(i * cols, min(i + n, rows) * cols) for i in range(0, rows, n)]
        self.ob = None

    def edge(self, t, x):
        """The water's edge at x (y of it), and how strongly it is still running up."""
        e, up = np.zeros_like(x), np.zeros_like(x)
        for w in self.waves:
            a = t - w.arrives
            if not 0 < a < 6.5:
                continue
            p = np.clip((a - 0.9 * np.interp(x, GX, w.lag)) / 4.6, 0, 1)
            r = np.sin(math.pi * p ** 0.62) * 1.15 * w.gain * (0.62 + 0.75 * np.interp(x, GX, w.reach))
            up = np.where(r > e, sstep(0.62, 0.30, p), up)
            e = np.maximum(e, r)
        return e, up

    def part(self, t, sl):
        x, y = self.x[sl], self.y[sl]
        H = sum(q.read(sl) * d[sl][:, None] for q, d in zip(self.tiles, self.damp))
        run, up = (self.edge(t, x) if y[0] < 6 else (np.zeros_like(x), np.zeros_like(x)))
        into = y - np.maximum(self.base[sl] - run, 0.06)     # how far past the water's edge
        fade = sstep(0.0, 2.2, into)
        b, bx, by = np.zeros_like(x), np.zeros_like(x), np.zeros_like(x)
        foam, glow = np.zeros_like(x), np.zeros_like(x)
        # drift: where the water now here lay before any wave came. Foam is marked on the water, not on the wave: each
        # wave goes through it, carries it a little way in, and leaves it behind; the run-up takes it up the sand and back.
        drift = y + run * np.exp(-np.maximum(into, 0) / 1.2)
        roller = np.zeros_like(x)
        E1 = 0.02
        for w in self.waves:
            if y[0] < 45 and -9 < w.arrives - t < TAU[-1]:      # the white it left on the water, thinning
                age, far = w.since(t, x, y)
                k = (age > 0) & (age < 9)
                if k.any():
                    fell = np.interp(x[k], GX, w.falls) - np.interp(far[k], YS, TAU)
                    foam[k] = np.maximum(foam[k], sstep(0, 0.5, fell) * sstep(0, 0.12, age[k]) * (0.60 * np.exp(-age[k] / 0.9) + 0.30 * np.exp(-age[k] / 4.0)))
            q = w.at(t)
            if q is None:
                if w.arrives <= t:
                    drift += PUSH
            if q is None:
                continue
            yc, hi, f, bk = q
            c1, v1 = w.crest(yc), w.lift(yc)
            lo_, up_ = c1.min() - 8 * f - 1.6, c1.max() + 9 * bk
            if y[-1] < lo_:
                continue
            if y[0] > up_:
                drift += PUSH
                continue
            c, env = np.interp(x, GX, c1), np.interp(x, GX, v1)
            ce, ee = np.interp(x + E1, GX, c1), np.interp(x + E1, GX, v1)
            u = y - c
            h = hi * env * profile(u, f, bk)
            b += h
            bx += hi * ee * profile(y - ce, f, bk) - h
            by += hi * env * profile(u + E1, f, bk) - h
            drift += PUSH * sstep(-2.0 * f - 0.4, 0.5 * bk, u)
            if yc > 40:
                continue
            m = (u > -4 * f - 1.0) & (u < 1.2 * bk)
            if not m.any():
                continue
            um, em, xm = u[m], env[m], x[m]
            # first a thread of white along the very top; then it spills, and the white runs down the face to its foot
            tb = np.interp(xm, GX, w.fallen(yc))
            lobes = fbm(xm * 1.5 + 5 * w.s, 0 * xm + 1.1 * t, 3) - 0.5
            crumbs = fbm(xm * 5.0 + 9 * w.s, um * 4.0 + 2.6 * t, 3) - 0.5
            down = f * (0.10 + 2.3 * sstep(-0.05, 0.85, tb + 0.7 * lobes)) * (1 + 0.8 * lobes) + 0.30 * f * crumbs
            spill = sstep(-0.12, 0.18, tb + 0.35 * crumbs) * sstep(-down - 0.10 * f, -down + 0.22 * f, um) * sstep(0.45 * bk, 0.05 * bk, um + 0.25 * bk * crumbs)
            # after a while it tires, in places: there the white thins to lace and dark water shows through
            weak = sstep(0.42, 0.66, fbm(xm * 0.42 + 23 * w.s, 0 * xm + 0.22 * t + 4, 3)) * sstep(0.9, 2.4, tb)
            spill = spill * (1 - 0.62 * weak)
            thread = 0.85 * np.exp(-((um + 0.02 * f) / (0.13 * f)) ** 2) * sstep(-0.75, -0.05, tb + 0.5 * crumbs)
            fo = np.maximum(spill, thread)
            foam[m] = np.maximum(foam[m], fo)
            roller[m] = np.maximum(roller[m], spill)
            glow[m] = np.maximum(glow[m], em * np.exp(-((um + 0.25 * f) / (0.55 * f)) ** 2) * (1 - 0.8 * fo))
        sx, sy = (H[:, 1] + bx / E1) * fade, (H[:, 2] + by / E1) * fade
        z = SEA_Z + (H[:, 0] + b) * fade
        crest = np.clip(glow * sstep(0.12, 0.4, b) + 0.35 * sstep(0.25, 0.9, H[:, 0]), 0, 1)
        edge = np.exp(-((into - 0.07) / 0.085) ** 2) * (0.30 + 0.70 * up)
        if y[0] < 4:                                         # a thin sheet sliding over the sand
            film = 0.0015 + 0.014 * sstep(0, 0.6, into) + 0.005 * edge * (0.5 + self.fine[sl])
            thin = self.bed[sl] + film                       # at its edge it lies on the sand, whatever the level of the sea
            deep = np.maximum(z, thin)
            z = np.where(y >= 4, z, np.where(into > 0, thin + (deep - thin) * sstep(0.05, 0.9, into), np.minimum(z, self.bed[sl] - 0.002 + 0.2 * np.minimum(into, 0))))
        lace = 0.55 * np.exp(-np.maximum(into, 0) / 0.6)
        thick = sstep(0.55, 1.0, roller)
        k = np.nonzero(roller * fade > 0.4)[0]               # broken water stands up in lumps, tumbling
        if len(k):
            a = roller[k] * sstep(0.4, 1.0, roller[k]) * fade[k]
            X, U = x[k], drift[k]
            z[k] += a * (0.11 * (fbm(X * 3.1 + 0.8 * t, U * 2.2 - 0.6 * t, 4) - 0.42) + 0.06 * (fbm(X * 11 - 1.5 * t, U * 8 + 1.1 * t, 3) - 0.5))
        caps = 0.7 * self.flecks[sl] * sstep(1.0, 1.6, H[:, 0] / 0.32 + self.white[sl]) * sstep(30, 60, y) * sstep(900, 200, y)
        fo = np.clip(np.maximum.reduce([edge, foam, lace, caps]), 0, 1) * (into > -0.01)
        L = self.lost[sl]
        one_ = np.ones_like(x)
        return (np.stack([x, y, z], 1), np.stack([sx, sy, np.sqrt(L[:, 0] + 0.0010), np.sqrt(L[:, 1] + 0.0010)], 1),
                np.stack([fo, crest, sstep(0, 1.6, into), thick], 1), np.stack([drift, roller, t * one_, one_], 1))

    def set(self, t):
        for q in self.tiles:
            q.step(t)
        with ThreadPoolExecutor(THREADS) as ex:
            r = list(ex.map(lambda sl: self.part(t, sl), self.parts))
        P, A, B, C = (np.concatenate([q[i] for q in r]).astype(np.float32) for i in range(4))
        if self.ob is None:
            self.ob = shore.grid_mesh("sea", P, self.rows, self.cols, material(), {"wave": A, "surf": B, "ride": C})
            self.ob.visible_shadow = False
            return self.ob
        me = self.ob.data
        me.vertices.foreach_set("co", P.ravel())
        for k, v in (("wave", A), ("surf", B), ("ride", C)):
            me.color_attributes[k].data.foreach_set("color", v.ravel())
        me.update()
        return self.ob


# ---------------------------------------------------------------- spray

class Spray:
    """Drops thrown up in bursts where a breaker is falling, each on its own path through the air and the wind."""
    def __init__(self, waves, t0, t1, seed=9):
        rng = np.random.default_rng(seed)
        P, V, T, L, R = [], [], [], [], []
        for w in waves:
            for tb in np.arange(t0 - 1.0, t1, 0.045):
                q = w.at(tb)
                if q is None or not 1.6 < q[0] < 26:
                    continue
                yc, H, f, b = q
                half = 3.5 + yc * 0.75
                fell = w.fallen(yc)
                for x0 in rng.uniform(-half, half, rng.poisson(half * 0.95)):
                    env, ago = float(np.interp(x0, GX, w.lift(yc))), float(np.interp(x0, GX, fell))
                    # most where it is just coming down, less from the rolling foam after
                    if rng.random() > float(sstep(-0.15, 0.10, ago)) * (0.30 + 0.70 * float(sstep(1.3, 0.4, ago))) * float(sstep(1.2, 5, yc)):
                        continue
                    n, force = int(20 + 130 * rng.random() ** 2.5), (0.55 + 0.8 * rng.random()) * (0.55 + H)
                    x = x0 + rng.normal(0, 0.16, n)
                    c = np.interp(x, GX, w.crest(yc))
                    P.append(np.stack([x, c - 0.15 * f + rng.normal(0, 0.06, n), SEA_Z + H * env * 0.93 + 0 * x], 1))
                    V.append(np.stack([rng.normal(-0.35, 0.45, n), rng.normal(-1.1, 0.5, n), rng.gamma(2.2, 0.62, n) * force], 1))
                    T.append(np.full(n, tb) + rng.uniform(0, 0.05, n))
                    L.append(0.12 + 0.55 * rng.random(n))
                    R.append(0.0010 + 0.0042 * rng.random(n) ** 6 + 0.00010 * yc)
        self.P, self.V, self.T, self.L, self.R = (np.concatenate(q) for q in (P, V, T, L, R))
        self.ob = None

    def set(self, t):
        a = t - self.T
        k = (a > 0) & (a < self.L)
        a, P, V, R = a[k][:, None], self.P[k], self.V[k], self.R[k] * np.minimum(1, 3.0 * (1 - a[k] / self.L[k]))
        P = P + V * a + 0.5 * np.array((-2.6, -0.6, -9.0)) * a ** 2
        o = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
        F = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
        # each drop is drawn out along its path, as an open shutter would see it
        W = V + np.array((-2.6, -0.6, -9.0)) * a
        X = P[:, None] + o[None] * R[:, None, None]
        X = X + (o[None] @ (W / np.maximum(np.linalg.norm(W, axis=1, keepdims=True), 1e-6))[:, :, None]) * (W * 0.009)[:, None]
        me = bpy.data.meshes.new("spray")
        if len(P):
            F = (F[None] + 6 * np.arange(len(P))[:, None, None]).reshape(-1, 3)
            me.vertices.add(len(P) * 6)
            me.vertices.foreach_set("co", X.astype(np.float32).ravel())
            me.loops.add(F.size)
            me.loops.foreach_set("vertex_index", F.ravel().astype(np.int32))
            me.polygons.add(len(F))
            me.polygons.foreach_set("loop_start", np.arange(0, F.size, 3, dtype=np.int32))
            me.update(calc_edges=True)
        if self.ob is None:
            self.mat = drops()
            self.ob = bpy.data.objects.new("spray", me)
            bpy.context.scene.collection.objects.link(self.ob)
            self.ob.visible_shadow = False
        else:
            old, self.ob.data = self.ob.data, me
            bpy.data.meshes.remove(old)
        me.materials.append(self.mat)
        self.count = len(P)


def drops():
    m, nt, out = new_mat("spray")
    V_ = Sh(nt, nt.nodes.new("ShaderNodeNewGeometry").outputs["Incoming"]).scale(-1.0)
    glow = V_.dot(tuple(SUN)).clamp() ** 60.0                # brightest between us and the sun
    em, tr, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(vec(nt, 0.62, 0.40, 0.27).scale(glow * 2.4 + 0.62).s, em.inputs[0])
    mx.inputs[0].default_value = 0.5
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    return m


# ---------------------------------------------------------------- what it looks like

def material():
    m, nt, out = new_mat("sea")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    V, P = Sh(nt, geo.outputs["Incoming"]), Sh(nt, geo.outputs["Position"])
    sx, sy, rx, ry = attr(nt, "wave")
    foam, crest, deep, thick = attr(nt, "surf")
    drift, roller, t, _ = attr(nt, "ride")
    x, y, z = P.xyz()
    # ripples finer than the mesh, close to the camera, running in
    r = noise(nt, vec(nt, x + t * 0.10, y + t * 0.45, z), 26.0, 3.0, out=1).xyz()
    near = 1.0 - (y / 22.0).clamp()
    kx, ky = (r[0] - 0.5) * near * 0.35, (r[1] - 0.5) * near * 0.35
    nx, ny = (sx + kx) * -1.0, (sy + ky) * -1.0
    # the reflected sky, seen in a facet leaning a random part of the lost spread
    wn = nt.nodes.new("ShaderNodeTexWhiteNoise")
    nt.links.new(P.scale(971.0).s, wn.inputs[0])
    j = Sh(nt, wn.outputs[1]).xyz()
    N = vec(nt, nx + (j[0] - 0.5) * rx * 2.4, ny + (j[1] - 0.5) * ry * 2.4, 1.0).v("NORMALIZE")
    nv = N.dot(V).clamp(0.03, 1.0)
    R = N.scale(nv * 2.0).v("SUBTRACT", V)
    a = R.xyz()
    R = vec(nt, a[0], a[1], a[2].m("ABSOLUTE").m("MAXIMUM", 0.012)).v("NORMALIZE")
    mirror = sky_at(nt, R).v("MINIMUM", (1.9, 1.15, 0.6))
    fres = (((1.0 - nv) ** 5.0) * 0.98 + 0.02) * 0.80
    # the sun in facets of every lean (Cox and Munk's glitter; facet lean is minus its slope)
    Hv = V.v("ADD", tuple(SUN)).v("NORMALIZE").xyz()
    px, py = Hv[0] / Hv[2] - nx, Hv[1] / Hv[2] - ny
    q, q2 = (px / rx).m("MULTIPLY", px / rx), (py / ry).m("MULTIPLY", py / ry)
    D = ((q + q2) * -0.5).m("EXPONENT") / (rx * ry * 2 * math.pi)
    vz = V.xyz()[2].m("ABSOLUTE").m("MAXIMUM", 0.07)
    glit = (D * 0.010 / vz).m("MINIMUM", 14.0)
    # what comes up out of the water: slate blue-green, and light through the thin top of a wave
    body = mix(nt, deep, (0.075, 0.055, 0.042), (0.012, 0.030, 0.036))
    lit = body.v("ADD", vec(nt, 0.20, 0.19, 0.075).scale(crest * crest))
    col = mix(nt, fres, lit, mirror).v("ADD", vec(nt, 1.0, 0.56, 0.24).scale(glit))
    # distance: the air over the sea takes its colour from the sky just above the horizon
    cd = nt.nodes.new("ShaderNodeCameraData")
    far = 1.0 - (Sh(nt, cd.outputs["View Distance"]) / -5200.0).m("EXPONENT")
    vd = V.scale(-1.0).xyz()
    hz = sky_at(nt, vec(nt, vd[0], vd[1], 0.008).v("NORMALIZE")).v("MINIMUM", (3.0, 1.8, 0.8))
    col = mix(nt, far * 0.85, col, hz)
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(col.s, em.inputs[0])

    # foam, marked on the water itself (drift), so that waves pass through it; in the rolling front it also churns
    def cells(c, scale):
        n = nt.nodes.new("ShaderNodeTexVoronoi")
        n.feature = "DISTANCE_TO_EDGE"
        nt.links.new(c.s, n.inputs["Vector"])
        n.inputs["Scale"].default_value = scale
        return Sh(nt, n.outputs[0])

    def web(c):
        """Bubbles in cells within cells: the big ones open first, the fine ones only where the foam is dense."""
        c = c.v("ADD", noise(nt, c, 1.6, 5.0, out=1).v("SUBTRACT", (0.5, 0.5, 0.5)).scale(0.75))
        c = c.v("ADD", noise(nt, c, 8.0, 3.0, out=1).v("SUBTRACT", (0.5, 0.5, 0.5)).scale(0.13))
        return (cells(c, 3.1) * 2.0).m("MINIMUM", cells(c, 8.0) * 3.0 + 0.16).m("MINIMUM", cells(c, 21.0) * 4.0 + 0.40)
    lying = vec(nt, x * 0.95, drift * 1.15, t * 0.05)
    grain, fizz = noise(nt, vec(nt, x, y, z + t * 0.4), 42.0, 4.0), noise(nt, vec(nt, x, y, z + t * 0.6), 150.0, 2.0)
    # drawn up the face of the wave in threads, and torn
    thread = noise(nt, vec(nt, x * 9.0 + drift * 1.5, drift * 0.9, z * 1.5 + t * 1.4), 1.0, 5.0)
    torn = noise(nt, vec(nt, x * 1.0, drift * 1.0, z * 2.0 + t * 0.42), 3.4, 8.0)
    body_ = foam + (thread - 0.5) * 0.7 * roller * foam
    w_ = web(lying)
    lace = ((body_ * 1.25 - w_ * 1.2 + (grain - 0.5) * 0.36 + (fizz - 0.5) * 0.16 - 0.07) * 8.0).clamp() * (foam * 7.0).clamp()
    solid = ((thick * 1.05 + (torn - 0.5) * 3.0 + (thread - 0.5) * 1.3 + (grain - 0.5) * 1.5 - 0.40) * 4.0).clamp()
    k = lace.m("MAXIMUM", solid * thick) * (1.0 - thick * (1.0 - solid) * 0.75)
    bs, tr = nt.nodes.new("ShaderNodeBsdfDiffuse"), nt.nodes.new("ShaderNodeBsdfTranslucent")
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.9, 0.03
    nt.links.new((grain * 0.7 + noise(nt, vec(nt, x, drift, z + t * 0.3), 11.0, 3.0) + torn * 1.5 + fizz * 0.2).s, bp.inputs["Height"])
    # hollows in the froth are darker than its tops, thin lace is greyer than thick froth, and the low sun comes through
    dark = 1.0 - thick * (1.0 - ((torn - 0.30) * 3.2).clamp()) * 0.34
    dark = dark * (0.72 + 0.28 * lace.m("MAXIMUM", thick)) * (0.86 + (grain - 0.3) * 0.5).clamp(0.6, 1.1)
    nt.links.new(vec(nt, 0.86, 0.84, 0.82).scale(dark).s, bs.inputs[0])
    nt.links.new(vec(nt, 0.95, 0.88, 0.80).scale(dark).s, tr.inputs[0])
    nt.links.new(bp.outputs[0], bs.inputs["Normal"])
    nt.links.new(bp.outputs[0], tr.inputs["Normal"])
    mx, fin = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeMixShader")
    mx.inputs[0].default_value = 0.6
    nt.links.new(bs.outputs[0], mx.inputs[1])
    nt.links.new(tr.outputs[0], mx.inputs[2])
    # froth is all scattering: light that went in at the sunny back of the wave comes out on our side, most at its top
    gl, ad = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeAddShader")
    lift = (z * 1.9).clamp(0.0, 1.0)
    nt.links.new(vec(nt, 0.30, 0.200, 0.150).scale(dark * dark * (0.30 + thick * 0.35 + lift * thick * 0.75)).s, gl.inputs[0])
    nt.links.new(mx.outputs[0], ad.inputs[0])
    nt.links.new(gl.outputs[0], ad.inputs[1])
    nt.links.new((k * 0.94).s, fin.inputs[0])
    nt.links.new(em.outputs[0], fin.inputs[1])
    nt.links.new(ad.outputs[0], fin.inputs[2])
    nt.links.new(fin.outputs[0], out.inputs[0])
    return m
