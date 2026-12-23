"""Episode 1, scene 10, "The mother": its shots, and what happens when, on one clock. Pictures, sea and sound all read it here.

Seconds from the start of the scene. The times come from the narration (iliad/ep1/voice.mjs), so a changed line moves the
picture with it. Six places for the camera, and it stands still in each. L(k, j): line k, sentence j begins; B(k, i): the
i-th pause before line k; E(k): line k is over.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FPS = 24
_v = json.load(open(os.path.join(ROOT, "renders", "iliad", "ep1", "voice", "s10.json")))
_say = [i for i, c in enumerate(_v["cues"]) if c.get("say")]
LENGTH = float(_v["seconds"])


def L(k, j=0):
    return _v["cues"][_say[k]]["sentences"][j][0]


def E(k):
    return _v["cues"][_say[k]]["end"]


def B(k, i=0):
    first = _say[k - 1] + 1 if k else 0
    return _v["cues"][first + i]["start"]


END = B(6)
AT, FACING = (0.0, -0.95), 40.0             # where he sits, and which way he looks: degrees from the open sea to the right
SHE = (0.72, -1.42)                         # where she sits down, at his right side
# metres; he is small in the wide one, and in none of them do we see him speak
CAMERAS = {
    "wide": dict(x=-1.0, y=-9.0, z=1.05, lens=40, aim=(-1.0, 0.0, 1.00), focus=8.0, fstop=4.0),
    "near": dict(x=0.30, y=-5.3, z=0.74, lens=50, aim=(0.30, 0.0, 0.70), focus=4.3, fstop=3.2),
    "sea": dict(x=0.40, y=-3.1, z=0.92, lens=50, aim=(0.72, 0.0, 0.93), focus=9.0, fstop=2.8),
    "hands": dict(x=0.62, y=-2.55, z=0.86, lens=70, aim=(0.42, -0.42, 0.55), focus=2.1, fstop=4.0),
    "ships": dict(x=1.33, y=-5.92, z=0.86, lens=70, aim=(-0.95, 0.0, 0.84), focus=5.1, fstop=5.6),
    "hollow": dict(x=0.82, y=-3.7, z=0.58, lens=75, aim=(0.66, -1.30, 0.10), focus=2.35, fstop=2.8),
}
CUT = [("wide", 0.0),                       # alone, a long way from the huts; "Mother."
       ("near", L(0, 2) - 0.25),            # "Zeus owed me some honour": his hands over the water, and down
       ("sea", B(1)),                       # far out it goes smooth, and something comes
       ("near", B(2)),                      # it settles at his side: the hollow, the hand in his hair; she asks
       ("hands", B(3)),                     # he tells her, and we hear only the sea
       ("ships", L(3) - 0.1),               # hard again: he, and behind him the ships he means
       ("near", B(4)),                      # she does not move; "Oh, my child"
       ("hands", B(5)),                     # "I will go to him": his hands lie still
       ("hollow", END),                     # it thins; the water comes in
       ("wide", END + 3.2)]                 # he is alone
SEA0 = 2.0                                  # what the sea's clock says when the scene begins
CALM = B(1) + 0.3, B(1) + 2.4               # the far water goes smooth
COME = B(1) + 1.4, B(2) + 1.7               # the mist on its way
SIT = B(2) + 1.4, B(2) + 2.6                # the sand gives
GO = END, END + 4.2                         # and it goes
FILL = END + 0.7, END + 2.9


def shots():
    """(name, first frame, last frame, camera), frames counted from 1 on the scene's clock."""
    at = [round(t * FPS) for _, t in CUT] + [round(LENGTH * FPS)]
    return [(f"{i + 1:02d}_{c}", at[i] + 1, at[i + 1], c) for i, (c, _) in enumerate(CUT)]


def time(f):
    return (f - 1) / FPS


def ease(a, b, t):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * x * (x * (6 * x - 15) + 10)


def keys(t, *K):
    """A value that rests at each (time, value) and moves from one to the next; the last pair holds."""
    v = K[0][1]
    for (a, p), (b, q) in zip(K, K[1:]):
        if t >= a:
            v = p + (q - p) * ease(a, b, t)
    return v


if __name__ == "__main__":
    for n, a, b, c in shots():
        print(f"{n:12s} {time(a):6.2f} {time(b + 1):6.2f}  {(b - a + 1) / FPS:5.2f} s  frames {a}-{b}")
