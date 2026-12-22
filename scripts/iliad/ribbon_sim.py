"""Two ribbons tied to a staff, in a wind that can die: light cloth, air, gravity, and the staff to fall against. numpy only.

Blender's own cloth would not do at this size: it flew like a stick and never came to rest. Here each ribbon is two rails
of points held at their distances (position-based, about a thousand small steps a second). The air pushes on its face
with the square of the speed at which it meets it, and small eddies carried along on the wind make it ripple.
"""
import math
import numpy as np

N = 44                      # points along each rail
G = 9.81
RHO, FACE, SKIN = 1.2, 1.25, 0.05       # the air; how much of it a face stops, and an edge drags
MASS = 0.13                 # kg a square metre
STEPS = 44                  # small steps a frame, at 24 frames a second


def staff_radius(h):
    """The staff's thickness at height h: bare rod, and the fat winding of wool under the knot, round at its shoulders."""
    k = np.clip(np.minimum(h - 1.592, 1.774 - h) / 0.012, 0, 1)
    return 0.0130 + 0.0190 * np.sqrt(k * (2 - k))


class Eddies:
    """A little turbulence, frozen into the air and carried past with it."""
    def __init__(self, seed):
        rng = np.random.default_rng(seed)
        lam = np.geomspace(0.16, 1.1, 9)
        self.k = 2 * math.pi / lam
        self.a = (lam / lam.max()) ** 0.33 * rng.uniform(0.7, 1.3, 9)
        self.a /= np.sqrt((self.a ** 2).sum() / 2)
        self.p, self.v, self.q = rng.uniform(0, 6.28, (2, 9)), rng.uniform(-0.5, 0.5, 9), rng.uniform(0, 6.28, 9)

    def at(self, s, h, gone):
        """At s metres downwind and height h, after the air has travelled `gone` metres: across the wind, and up."""
        w = self.k * (s - 0.8 * gone)[..., None] + self.v * self.k * h[..., None]
        return (self.a * np.sin(w + self.p[0])).sum(-1), (self.a * np.sin(1.13 * w + self.p[1])).sum(-1)


LENGTHS, WIDTH, TIE = (0.40, 0.31), 0.026, 1.782          # the two of them; the height of their knot on the staff


def pair(place, downwind, speed, frames, early=72, turbulence=0.30, ball=None):
    """Both ribbons of the staff, each (frames, 2, N, 3). ball(f): (centre, radius) of something round they must go round."""
    out = []
    for s, a in enumerate((252, 198)):
        out.append(fly(LENGTHS[s], WIDTH, math.radians(a), place, downwind, speed, frames, early, 5 + s, turbulence, ball=ball))
    return out


def fly(length, width, tie, place, downwind, speed, frames, early, seed, turbulence=0.30, bend=0.018, ball=None):
    """One ribbon. tie: on which side of the staff it comes out of the knot (radians). It leaves it lying flat on the
    staff, pointing down, so that with no wind it hangs with its face outward. place(f): the staff's 4x4 matrix at frame
    f, whole or not. downwind: the way the wind goes (level). speed(f): how fast it blows, m/s. It flies for `early`
    frames before the first that is kept. Returns (frames, 2, N, 3), in the world."""
    d = np.array(downwind, float)
    d[2] = 0
    d /= np.linalg.norm(d)
    side, up = np.cross((0, 0, 1), d), np.array((0.0, 0.0, 1.0))
    r = np.linspace(0, length, N)
    fall = 0.45
    along = d * math.cos(fall) - up * math.sin(fall)
    X = np.empty((2, N, 3))
    flat = np.array((-math.sin(tie), math.cos(tie), 0.0))
    for i in range(N):
        p = np.array((0.0205 * math.cos(tie), 0.0205 * math.sin(tie), TIE)) - up * r[min(i, 1)] + along * (r[i] - r[min(i, 1)])
        w = flat if i < 2 else flat - along * (flat @ along)
        w = w / np.linalg.norm(w)
        for j in range(2):
            X[j, i] = p + w * width * (j - 0.5)
    pinned = X[:, :2].copy()
    M = np.array(place(frames[0] - early), float)
    X = X @ M[:3, :3].T + M[:3, 3]
    V = np.zeros_like(X)
    seg = length / (N - 1)
    im = np.ones((2, N, 1))
    im[:, :2] = 0
    diag = math.hypot(seg, width)
    air = Eddies(seed)
    dt = 1 / 24 / STEPS
    cell = seg * width / 2                   # the cloth each point stands for
    m = MASS * cell
    gone, out = 0.0, []

    def hold(a, b, rest, give=1.0):
        """Bring pairs of points (index tuples) to their distance."""
        D = X[b] - X[a]
        L = np.linalg.norm(D, axis=-1, keepdims=True)
        wa, wb = im[a], im[b]
        c = give * (L - rest) / np.maximum(L, 1e-9) / np.maximum(wa + wb, 1e-9)
        X[a] += D * c * wa
        X[b] -= D * c * wb
    e, o = slice(None), slice
    pairs = [((e, o(0, N - 1, 2)), (e, o(1, N, 2)), seg), ((e, o(1, N - 1, 2)), (e, o(2, N, 2)), seg), ((0, e), (1, e), width),
             ((0, o(0, N - 1)), (1, o(1, N)), diag), ((1, o(0, N - 1)), (0, o(1, N)), diag)]
    bends = [((e, o(q, N - 2, 4)), (e, o(q + 2, N, 4)), 2 * seg) for q in range(4)]
    for f in range(frames[0] - early, frames[-1] + 1):
        for k in range(STEPS):
            M = np.array(place(f + (k + 1) / STEPS - 1), float)
            U = max(speed(f + k / STEPS), 0.0)
            gone += U * dt
            T = np.gradient(X, axis=1)
            T /= np.maximum(np.linalg.norm(T, axis=2, keepdims=True), 1e-9)
            W = np.broadcast_to(X[1] - X[0], X.shape)
            n = np.cross(T, W)
            n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
            a, b = air.at(X @ d, X[..., 2], gone)
            wind = U * (d + turbulence * (a[..., None] * side + 0.45 * b[..., None] * up))
            rel = wind - V
            un = (rel * n).sum(2, keepdims=True)
            push = 0.5 * RHO * FACE * np.abs(un) * un * n + 0.5 * RHO * SKIN * np.linalg.norm(rel, axis=2, keepdims=True) * (rel - un * n)
            # the still air round it moves with it a little: what brings a hanging ribbon to rest
            acc = push * cell / m - V * 1.1
            acc[..., 2] -= G
            V += acc * dt * im
            old = X.copy()
            X += V * dt
            X[:, :2] = pinned @ M[:3, :3].T + M[:3, 3]
            for a_, b_, q in bends:
                hold(a_, b_, q, bend)
            for _ in range(5):
                for a_, b_, q in pairs:
                    hold(a_, b_, q)
            # against the staff, where it drags
            Y = (X - M[:3, 3]) @ M[:3, :3]
            c = np.hypot(Y[..., 0], Y[..., 1])
            R = staff_radius(Y[..., 2]) + 0.0012
            hit = (c < R) & (im[..., 0] > 0)
            if hit.any():
                Y[hit, :2] *= (R[hit] / np.maximum(c[hit], 1e-6))[:, None]
                X[hit] = Y[hit] @ M[:3, :3].T + M[:3, 3]
                X[hit] -= 0.35 * (X[hit] - old[hit])
            if ball:
                c, R = ball(f + (k + 1) / STEPS - 1)
                Y = X - c
                L = np.linalg.norm(Y, axis=-1)
                hit = (L < R) & (im[..., 0] > 0)
                X[hit] = c + Y[hit] * (R / np.maximum(L[hit], 1e-6))[:, None]
            V = (X - old) / dt
            # wool does not ring: neighbours take up each other's motion
            V[:, 1:-1] += 0.10 * (0.5 * (V[:, :-2] + V[:, 2:]) - V[:, 1:-1])
            # nor does it crinkle: where one edge ripples against the other, the ripple is taken out
            E = X[1] - X[0]
            q = 0.05 * (0.5 * (E[1:-3] + E[3:-1]) - E[2:-2]) * im[0, 2:-2]
            X[1, 2:-2] += 0.5 * q
            X[0, 2:-2] -= 0.5 * q
        if f >= frames[0]:
            out.append(X.copy())
    return np.array(out, np.float32)
