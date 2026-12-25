"""The words of a scene whose sound has its own script and its own recording (father, shore, arrows, hand): which reading of them is heard.

    words = Reading(7, "ep1-s7")        # iliad/test/audio/ep1-s7; with ILIAD=.../renders/iliad/performed the one that iliad/ep1/retime.py put there
    (A, B) = words.now(A, B)            # moments of the film's reading, in the one that is heard (as Scene.now in iliad/ep1/sound.py): asked once, words.cues are the new ones from then on
"""
import json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.environ.get("ILIAD", os.path.join(ROOT, "renders", "iliad"))


class Reading:
    def __init__(self, n, own=None):
        path = os.path.join(R, "ep1", "voice", f"s{n}") if "ILIAD" in os.environ or not own else os.path.join(ROOT, "iliad", "test", "audio", own)
        v = json.load(open(path + ".json"))
        self.wav, self.cues, self.when = path + ".wav", v["cues"], v.get("when")
        self.seconds = v["seconds"] if self.when else None                            # how long the scene is, in another reading
        self.level = 0.82 if self.when else 1.0                                       # (as in iliad/ep1/sound.py)

    def now(self, *ts):
        if not self.when:
            return ts
        a, b = zip(*self.when)
        move = lambda t: float(np.interp(t, a, b)) + max(0, t - a[-1])
        for c in self.cues:
            c["start"], c["end"] = move(c["start"]), move(c["end"])
            if c.get("sentences"):
                c["sentences"] = [[move(t) for t in s] for s in c["sentences"]]
        return tuple(map(move, ts))
