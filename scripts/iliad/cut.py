"""Episode 1, scene 4, "The shore": its shots in order, on one clock. Pictures, sea and sound all read it here.

Each shot: its name, whose frames it shows (the bakes of chryses_real.py), and its first and last frame there.
Scene time is in seconds from the moment the vase stops (71.3 s in iliad/test/audio/ep1-s3-4.wav).
"""
FPS = 24
CUT = (("step", "walk", 60, 220),           # 1: the painted man takes light, and sets out
       ("walk", "walk", 221, 475),          # 2: the long walk along the loud sea
       ("pray", "pray", 48, 527),           # 3: he prays
       ("ribbons", "pray", 528, 647),       # 4: the answer: they stir, and the wind drops
       ("alone", "pray", 799, 918))         # 5: small on the wide shore, and nobody speaks
VOICE = 71.3                                # where the scene begins in the recording
TURN = 876                                  # the frame of "alone" on which the shore begins to turn into the vase again (film.sh)
SEA0 = -7.05                                # what the sea's clock (sea.py) says when the scene begins


def shot(name):
    """(whose frames, first, last) of a shot."""
    return next(s[1:] for s in CUT if s[0] == name)


def at(name, f):
    """The scene time of frame f of a shot."""
    t = 0
    for n, _, a, b in CUT:
        if n == name:
            return t + (f - a) / FPS
        t += (b - a + 1) / FPS
    raise KeyError(name)


def sea(name, f):
    return SEA0 + at(name, f)


LENGTH = at("alone", CUT[-1][3] + 1)
BACK = round(at("alone", TURN) * FPS)       # the same moment, in frames of the scene
