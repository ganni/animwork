"""Episode 1, scene 9, "Briseis": its shots, where everyone is, and what happens when, on one clock (as mother_cut.py for scene 10).

    python3 scripts/iliad/briseis_cut.py [--check]        the shots; --check: everyone's movement in numbers, and who is seen where
Seconds from the start of the scene, taken from the narration (iliad/ep1/voice.mjs), so a changed line moves the picture.
Seven places for the camera, and it stands still in each. L(k, j): line k, sentence j begins; E(k): line k is over; B(k, i):
the i-th pause before line k. Lines: 0 the narrator, 1 Achilles, 2 the narrator.
Places are metres ahead of the first camera and to the right of it (yard.on), heights above the ground there. Headings are
degrees to the right of straight ahead.
"""
import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FPS = 24
_v = json.load(open(os.path.join(ROOT, "renders", "iliad", "ep1", "voice", "s9.json")))
_say = [i for i, c in enumerate(_v["cues"]) if c.get("say")]
LENGTH = float(_v["seconds"])


def L(k, j=0):
    return _v["cues"][_say[k]]["sentences"][j][0]


def E(k):
    return _v["cues"][_say[k]]["end"]


def B(k, i=0):
    first = _say[k - 1] + 1 if k else 0
    return _v["cues"][first + i]["start"]


HIM, FACING = (3.15, -0.86), -32.0          # where he sits, and how far he is turned to the right of straight away from us (degrees)
FRIEND = (4.5, 1.5)                         # Patroclus sits near him, on the hall's side: he hides neither the gate nor the door
GATE = (13.0, -2.05), (13.0, 0.75)          # its two posts; the heralds wait outside them
HALL = lambda x, y: (7.0 + 0.82 * x + 0.572 * y, 6.3 + 0.572 * x - 0.82 * y)      # a place in the hall's own axes (hall.py: x inward, y across)
STEP = HALL(-0.28, 3.47)                    # where the porch ends and the light begins: there he lets go of her
CAMERAS = {
    "yard": dict(at=(0.0, 0.0, 0.98), lens=35, aim=(10.0, 0.0, 0.70), focus=3.6, fstop=5.6),
    "men": dict(at=(4.6, -0.10, 1.25), lens=75, aim=(13.4, -0.76, 0.92), focus=8.9, fstop=4.0),          # the two of them, in the gate
    "line": dict(at=(10.7, -2.35, 0.52), lens=50, aim=(13.3, -0.70, 0.25), focus=2.9, fstop=4.0),        # their feet, and the line they don't cross
    "over": dict(at=(0.85, -0.30, 1.06), lens=50, aim=(10.0, 0.05, 0.92), focus=7.8, fstop=4.0),         # past his shoulder; Patroclus comes in from the right
    # along the porch from its near corner post: out of the dark door on the right into the light on the left. When his hand
    # leaves her arm, the middle post hides his face. (open: stops more light, for the shade)
    "porch": dict(at=(6.504, 6.137, 1.25), lens=35, aim=(9.70, 3.73, 0.94), focus=3.7, fstop=4.0, open=0.4),
    "hands": dict(at=(2.30, -0.18, 0.70), lens=45, aim=(3.62, -0.45, 0.50), focus=1.4, fstop=2.8),       # she goes by behind them, not sharp
    "after": dict(at=(3.95, 0.0, 1.00), lens=75, aim=(20.0, -1.0, 0.98), focus=13.0, fstop=4.0),         # the gate again, and her between them
}
CROSS = round((L(1) + 1.5) * FPS) / FPS     # after "Come closer": the first foot over the line
CUT = [("yard", 0.0),                       # he sits, his friend near him; two men stand in his gate
       ("men", L(0, 1) - 0.15),             # "He has sent two heralds"; "They didn't want to come"
       ("line", L(0, 2) + 1.9),             # "and now they stand in front of Achilles": their feet
       ("yard", L(0, 2) + 5.5),             # "and can't bring themselves": still nobody moves. "Come closer"
       ("line", CROSS - 0.4),              # the first step over it
       ("over", L(1, 1) + 1.2),             # "My quarrel is with the man who sent you": they come; at his name Patroclus gets up and goes
       ("porch", L(1, 2) + 1.9),            # he goes in, and comes out with her
       ("hands", B(2, 1)),                  # she passes; we stay on his hands
       ("after", B(2, 1) + 3.7)]            # she goes, smaller; turns her head once; silence
CUT = [(n, round(t * FPS) / FPS) for n, t in CUT]                       # exactly on a frame, so that nobody jumps one frame late
RISE = L(1, 2) + 0.4                       # he is up, outside the picture
# The porch: he is just going in when we see it. She has stood inside, by the door, and heard everything; so they come out of
# the dark at once, his hand on her arm. Both stop where the light begins; he lets go; half a breath; she walks on alone.
IN, OUT = L(1, 2) + 2.75, L(1, 2) + 3.42   # he is past the door post, inside; and they come out from behind it
HALT, LETGO, GOES = (B(2, 1) - 1.72, B(2, 1) - 1.32), B(2, 1) - 1.17, (B(2, 1) - 0.52, B(2, 1) - 0.02)       # both stop; his hand opens; she goes
LED, BEHIND = 0.66, 0.47                    # their pace (m/s), and how far behind her he walks
COMES = 0.53, 0.55                          # the heralds' pace, coming in (hera, herb): slow, they don't want to
LOOK= B(2, 3) - 0.3                        # she begins to turn her head
LOOKS = 3.2                                 # and this long after it she looks ahead again
AWAY = 0.55                                 # how fast they go (m/s): she doesn't want to, and the two don't hurry her
_at = lambda name: [t for n, t in CUT if n == name][-1]
_go, _porch, _hands = _at("after"), _at("porch"), _at("hands")


def leave(ahead, right, start=(13.6, 0.0), bend=(-2.0, -32.0), step=0.25):
    """Out of the gate and then along the shore: one curve for all three, each with a place beside or before the others."""
    n = math.ceil((LENGTH - _go) / step)
    P, (f, r) = [], start
    for i in range(n + 1):
        t = min(_go + i * step, LENGTH)
        h = math.radians(bend[0] + (bend[1] - bend[0]) * (t - _go) / (LENGTH - _go))
        P.append((t, f + ahead * math.cos(h) - right * math.sin(h), r + ahead * math.sin(h) + right * math.cos(h)))
        d = AWAY * (min(t + step, LENGTH) - t)
        f, r = f + d * math.cos(h), r + d * math.sin(h)
    return P


SETOUT = 26 / FPS                           # how long it takes to get from standing to walking (briseis.py's EASE)


def set_out(t):
    """Seconds of steady walking done, t seconds after the first step begins (the same curve as briseis.clock)."""
    u = min(max(t / SETOUT, 0.0), 1.0)
    return SETOUT * (u ** 3 - u ** 4 / 2) + max(t - SETOUT, 0.0)


def _soft(a, b, t):
    """The area under a smooth step from 0 (at a) to 1 (at b), up to t."""
    u = min(max((t - a) / (b - a), 0.0), 1.0)
    return (b - a) * (u ** 3 - u ** 4 / 2) + max(t - b, 0.0)


def lost(t, again=True):
    """Seconds of walking lost by stopping in the porch, up to time t. again: she goes on afterwards; he stays."""
    return _soft(*HALT, t) - (0.9 * _soft(*GOES, t) if again else 0.0)


_ALONG = (lambda a, b: ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)))(HALL(3.12, 3.15), STEP)


def led(who, t):
    """The two in the porch, step for step as they are baked: no softening afterwards, or their feet would slide."""
    full = lambda s: s - lost(s, who == "bris")
    d = LED * (full(t) - full(HALT[1])) - (BEHIND if who == "patr" else 0.0)
    return STEP[0] + _ALONG[0] * d, STEP[1] + _ALONG[1] * d


_COME = {"hera": (CROSS, (13.50, -1.42), (8.7, -1.80), COMES[0]), "herb": (CROSS + 12 / FPS, (13.65, -0.10), (9.1, -0.25), COMES[1])}      # (first step, from, to, pace)


# which frame of the bake is which frame of the scene: scene = baked + this
PORCH0 = int(OUT * FPS) + 1 - 75
FIRST = 64                                  # the baked frame in which a herald's first step begins (briseis.STEP0 for him)
COME0 = {w: round(_COME[w][0] * FPS) + 1 - FIRST for w in _COME}


def there(who):
    """When this herald has arrived."""
    t0, a, b, v = _COME[who]
    return t0 + math.dist(a, b) / v + SETOUT


def come(who, t):
    """The heralds coming in, step for step as they are baked."""
    t0, a, b, v = _COME[who]
    d, far = v * set_out(t - t0), math.dist(a, b)
    d = min(d, far) if t < there(who) - SETOUT else far - v * set_out(there(who) - t)
    return a[0] + (b[0] - a[0]) * d / far, a[1] + (b[1] - a[1]) * d / far


# where each one is: (time, ahead, right). Between two entries he walks; two entries at one time are a jump, which lies on a cut.
PATHS = {
    "hera": [(0.0, *_COME["hera"][1]), (CROSS, *_COME["hera"][1]), (there("hera"), 8.7, -1.80), (_hands + 0.9, 8.7, -1.80), (_go, 10.05, -1.73), *leave(0.9, -0.60)],         # (he goes first, she after him, the other last)
    "herb": [(0.0, *_COME["herb"][1]), (_COME["herb"][0], *_COME["herb"][1]), (there("herb"), 9.1, -0.25), (_hands + 2.3, 9.1, -0.25), (_go, 9.65, -0.17), *leave(-0.9, 0.53)],
    "bris": [(OUT, *led("bris", OUT)), (_hands, *led("bris", _hands)), (_hands, 9.9, 0.75), (_hands + 2.35, 10.0, -0.55), (_go, 10.65, -0.83), *leave(0.0, 0.0)],         # (round behind the nearer herald, and between them)
    "patr": [(0.0, *FRIEND), (RISE, *FRIEND), (_porch, 6.5, 1.45), (_porch, *HALL(2.50, 3.50)), (IN, *HALL(3.20, 3.00)), (OUT, *HALL(3.20, 3.00)),
             (OUT, *led("patr", OUT)), (_hands, *led("patr", HALT[1])), (LENGTH, *led("patr", HALT[1]))],         # (a step behind her, his hand on her arm)
}
STEPS = {"bris": (OUT, _hands, led), "patr": (OUT, _hands, led), "hera": (CROSS, there("hera"), come), "herb": (_COME["herb"][0], there("herb"), come)}      # who walks when exactly as baked
REST = {"patr": -25.0, "bris": -145.0}      # which way they look before they have walked
SOFT, TURN = 0.35, 0.65                     # nobody starts or stops at once, or turns at once: seconds on either side


def seen(who, t):
    return t >= OUT if who == "bris" else not IN < t < OUT if who == "patr" else True


def sits(who, t):
    return who == "patr" and t < RISE


def _chunk(who, t):
    """The entries between two jumps that hold time t."""
    P, a = PATHS[who], 0
    for i in range(1, len(P)):
        if P[i][0] == P[i - 1][0]:
            if t < P[i][0]:
                return P[a:i]
            a = i
    return P[a:]


def _raw(who, P, t):
    t = min(max(t, P[0][0]), P[-1][0])
    way = REST.get(who)
    for (a, f0, r0), (b, f1, r1) in zip(P, P[1:]):
        go = math.hypot(f1 - f0, r1 - r0) > 0.01
        to = (_COME[who][2] if (f0, r0) == _COME[who][1] else HIM) if who[:3] == "her" else None      # outside the gate he stands along his line; inside he faces Achilles
        h = math.degrees(math.atan2(r1 - r0, f1 - f0)) if go else math.degrees(math.atan2(to[1] - r0, to[0] - f0)) if to else way
        if t <= b:
            k = (t - a) / (b - a)
            return f0 + (f1 - f0) * k, r0 + (r1 - r0) * k, h
        way = h
    return (*P[-1][1:], way)


def _place(who, t):
    P = _chunk(who, t)
    a, b, _ = STEPS[who]                                                 # (nothing is softened across the edge of the baked steps)
    P = [p for p in P if p[0] <= a] if t < a else [p for p in P if p[0] >= b - 1e-6]
    w = max(0.0, min(SOFT, t - P[0][0], P[-1][0] - t))
    S = [_raw(who, P, t + w * k / 6) for k in range(-6, 7)]
    f, r = sum(s[0] for s in S) / 13, sum(s[1] for s in S) / 13
    w = max(0.0, min(TURN, t - P[0][0], P[-1][0] - t))                   # a turn takes longer than a start, and goes one way round
    H = [_raw(who, P, t + w * k / 12)[2] for k in range(-12, 13)]
    for i in range(1, len(H)):
        H[i] = H[i - 1] + (H[i] - H[i - 1] + 180) % 360 - 180
    return f, r, (sum(H) / len(H) + 180) % 360 - 180


def where(who, t):
    """(ahead, right, heading, metres per second) at time t."""
    a, b, walk = STEPS[who]
    if a <= t < b:
        e = 0.004
        p, q = walk(who, max(a, t - e)), walk(who, min(b, t + e))
        f, r = walk(who, t)
        (f0, r0), (f1, r1) = walk(who, a), walk(who, b - 1e-6)
        straight = math.degrees(math.atan2(r1 - r0, f1 - f0))
        if who[:3] == "her":                                             # (he stood facing along his line already: turning on a standing foot would slide it)
            last = math.degrees(math.atan2(HIM[1] - r1, HIM[0] - f1))
            straight += ((last - straight + 180) % 360 - 180) * ease(b - 1.2, b, t)
        return f, r, (straight + 180) % 360 - 180, math.dist(p, q) / (min(b, t + e) - max(a, t - e))
    f, r, h = _place(who, t)
    P, e = _chunk(who, t), 0.02
    P = [p for p in P if p[0] <= a] if t < a else [p for p in P if p[0] >= b - 1e-6]
    a, b = max(t - e, P[0][0]), min(t + e, P[-1][0] - 1e-6)
    p, q = _place(who, a), _place(who, b)
    return f, r, h, math.hypot(q[0] - p[0], q[1] - p[1]) / (b - a) if b > a else 0.0


def baked(who, n):
    """(file in renders/cache, its frame) when somebody's steps are made for just this frame n of the scene; else None."""
    t = time(n)
    if t >= _go and who in AWAY_:
        file, turns = AWAY_[who]                                         # (his frame when she begins to turn her head: nobody in step)
        return file, turns + round((t - LOOK) * FPS)
    if who in COME0 and CUT[4][1] <= t < _porch and os.path.exists(os.path.join(CACHE, f"{who}_come.npz")):      # (from the cut to the sill; not baked yet, 2026-12-23)
        return f"{who}_come", n - COME0[who]
    if who in ("bris", "patr") and OUT <= t < _hands:
        return {"bris": "briseis_porch", "patr": "patr_led"}[who], n - PORCH0
    return None


CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "renders", "cache")
AWAY_ = {"bris": ("briseis_away", 112), "hera": ("hera_away", 118), "herb": ("herb_away", 129)}


def look(t):
    """How far she has turned to look back, 0 to 1."""
    return ease(LOOK, LOOK + 0.9, t) * (1 - ease(LOOK + LOOKS - 1.0, LOOK + LOOKS, t))


def shots():
    """(name, first frame, last frame, camera), frames counted from 1 on the scene's clock."""
    at = [round(t * FPS) for _, t in CUT] + [round(LENGTH * FPS)]
    return [(f"{i + 1:02d}_{c}", at[i] + 1, at[i + 1], c) for i, (c, _) in enumerate(CUT)]


def time(f):
    return (f - 1) / FPS


def ease(a, b, t):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * x * (x * (6 * x - 15) + 10)


def across(camera, f, r):
    """(where a place falls across the picture: -1 its left edge, 1 its right; metres in front of the camera)"""
    c = CAMERAS[camera]
    h = math.atan2(c["aim"][1] - c["at"][1], c["aim"][0] - c["at"][0])
    x, y = f - c["at"][0], r - c["at"][1]
    d = x * math.cos(h) + y * math.sin(h)
    return ((y * math.cos(h) - x * math.sin(h)) / d * c["lens"] / 18.0 if d > 0.05 else 9.0), d


def check(half=0.24):
    """Every frame in numbers: speeds, sudden changes and turns, how near people come to each other, and who is in the picture."""
    for name, a, b, c in shots():
        print(f"{name}")
        T = [time(f) for f in range(a, b + 1)]
        W = {w: [(where(w, t) if seen(w, t) else None) for t in T] for w in PATHS}
        for w, P in W.items():
            X = [across(c, *p[:2]) for p in P if p]
            shown = [x for x, d in X if abs(x) < 1 + half / max(d, 0.1) * CAMERAS[c]["lens"] / 18]
            if not shown:
                continue
            pairs = [(p, q, t) for p, q, t in zip(P, P[1:], T) if p and q]
            jump, tj = max((math.hypot(q[0] - p[0], q[1] - p[1]) * FPS, t) for p, q, t in pairs)
            jerk, te = max((abs(q[3] - p[3]), t) for p, q, t in pairs)
            turn, tt = max((abs((q[2] - p[2] + 180) % 360 - 180) * FPS, t) for p, q, t in pairs)
            print(f"   {w}: seen {len(shown) / FPS:5.2f} s, across {min(shown):+.2f} to {max(shown):+.2f}; fastest {jump:.2f} m/s at {tj:.2f}; "
                  f"speed changes at most {jerk:.2f} m/s a frame at {te:.2f}; turns at most {turn:.0f} degrees/s at {tt:.2f}")
        near = [(math.hypot(p[0] - q[0], p[1] - q[1]), v, w, t) for v in W for w in W if v < w for p, q, t in zip(W[v], W[w], T) if p and q]
        d, v, w, t = min(near)
        print(f"   nearest: {v} and {w}, {d:.2f} m at {t:.2f}")
    # the last shot: is anyone hidden by the gate's post before she has looked back?
    post = across("after", *GATE[0])
    edge = post[0] + 0.17 / post[1] * CAMERAS["after"]["lens"] / 18
    for w in ("hera", "bris", "herb"):
        gone = [t for t in (time(f) for f in range(round(_go * FPS) + 1, round(LENGTH * FPS) + 1))
                if (lambda x, d: x - half / d * CAMERAS["after"]["lens"] / 18 < edge)(*across("after", *where(w, t)[:2]))]
        print(f"GATE {w}: {'clear to the end' if not gone else f'touches the post at {gone[0]:.2f}'} (she looks from {LOOK:.2f} to {LOOK + LOOKS:.2f})")
    for t in (_go, LOOK, LOOK + LOOKS):
        S = sorted((across("after", *where(w, t)[:2])[0], half / across("after", *where(w, t)[:2])[1] * CAMERAS["after"]["lens"] / 18, w) for w in ("hera", "bris", "herb"))
        print(f"GAPS at {t:.2f}: " + ", ".join(f"{p[2]}-{q[2]} {(q[0] - q[1] - p[0] - p[1]) * 480:.0f} px" for p, q in zip(S, S[1:])) + " (of 960)")
    x, d = across("over", *FRIEND)
    print(f"SEAT in shot 'over': his near side at {x - half / d * CAMERAS['over']['lens'] / 18:+.2f} (outside the picture from 1.00)")
    print(f"INSIDE the hall {OUT - IN:.2f} s")


if __name__ == "__main__":
    for n, a, b, c in shots():
        print(f"{n:10s} {time(a):6.2f} {time(b + 1):6.2f}  {(b - a + 1) / FPS:5.2f} s  frames {a}-{b}")
    if "--check" in sys.argv:
        check()
