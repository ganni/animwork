"""The sound of "The assembly" (Episode 1, scene 6), made with numpy, no recordings. The fires of the night go out one by one, men come and
sit, and from then on the crowd is one breath: it hums, it stops, it draws back. What is scratched in the clay is heard as a dry scratch.
The king's temper is a low coal under everything from the moment he swallows it. When the vase turns to another place, that place is heard
and the camp is not. The times are those of iliad/test/assembly/assembly.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/assembly_sound.py        # renders/iliad/assembly/assembly_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import SR, noise, puff, ring, rng, thud

s = S.Scene(6)
s.music = []
L, E = s.L, s.E
# as in assembly.js
SEER, SWALLOW, BACK, MEAN, HE, PLAGUE = L(0, 1) - 0.25, L(1, 1) + 1.5, L(1, 1) + 3.55, L(2, 2) + 0.95, L(3) - 0.35, L(3, 1) - 0.2
RISE, EYES, UP, GIRL, WIFE, GIVE, ANOTHER, NOTHING, PRIZE, LOSE = E(3) + 0.35, E(3) + 2.0, E(3) + 3.5, L(4, 1) - 0.15, L(4, 2) - 0.1, L(5) - 0.25, L(5, 1) - 0.15, L(5, 2) - 0.2, L(6) - 0.35, L(6, 1) - 0.2
WHERE, THREE, FOUR, COME, AJAX, ODY, YOURS, LEAN = L(7) - 0.35, L(7, 1) + 3, L(7, 1) + 4.75, L(8, 1) - 0.1, L(8, 1) + 2.18, L(8, 1) + 3.08, L(8, 1) + 4.08, E(8) + 0.55
WHAT, CATTLE, HILLS, SEA, DOG, FACE = L(9) - 0.4, L(9, 1) - 0.2, L(9, 2) - 0.6, L(9, 2) + 4.46, L(9, 3) - 0.1, L(9, 3) + 0.76
HER, FOUGHT, GAVE, HANDS, GREAT, SMALL, HOME, AWAY = L(9, 5) - 0.05, L(9, 6) - 0.1, L(9, 6) + 1.74, L(9, 7) + 0.05, L(9, 7) + 2.06, L(9, 7) + 4.26, L(10) - 0.55, L(10) + 0.75
RUN, OTHERS, ZEUS, SHIPS, BUT, HUT = L(11) - 0.35, L(11, 2) - 0.05, L(11, 2) + 2.19, L(11, 3) - 0.1, L(12) - 0.4, L(12, 1) - 0.15
TAKE, YOUR, GREATER, STILL = L(12, 1) + 2.56, L(12, 1) + 4.26, L(12, 1) + 5.56, E(12) + 0.05
(SEER, SWALLOW, BACK, MEAN, HE, PLAGUE, RISE, EYES, UP, GIRL, WIFE, GIVE, ANOTHER, NOTHING, PRIZE, LOSE, WHERE, THREE, FOUR, COME, AJAX, ODY, YOURS, LEAN, WHAT, CATTLE, HILLS, SEA, DOG, FACE,
 HER, FOUGHT, GAVE, HANDS, GREAT, SMALL, HOME, AWAY, RUN, OTHERS, ZEUS, SHIPS, BUT, HUT, TAKE, YOUR, GREATER, STILL) = s.now(
    SEER, SWALLOW, BACK, MEAN, HE, PLAGUE, RISE, EYES, UP, GIRL, WIFE, GIVE, ANOTHER, NOTHING, PRIZE, LOSE, WHERE, THREE, FOUR, COME, AJAX, ODY, YOURS, LEAN, WHAT, CATTLE, HILLS, SEA, DOG, FACE,
    HER, FOUGHT, GAVE, HANDS, GREAT, SMALL, HOME, AWAY, RUN, OTHERS, ZEUS, SHIPS, BUT, HUT, TAKE, YOUR, GREATER, STILL)       # (in the reading that is heard)
END = s.end


def scratch(t, dur, gain=1.0, pan=0.0):
    """A point drawn over dry clay."""
    n = int(dur * SR)
    u = np.arange(n) / n
    grain = np.interp(u, np.linspace(0, 1, max(8, int(dur * 70))), rng.uniform(0.25, 1, max(8, int(dur * 70))))
    s.add(noise(2300, 6800, n) * grain * np.minimum(1, u / 0.05) * np.minimum(1, (1 - u) / 0.15), 0.0052 * gain, pan, t)


def breath(t, gain=1.0):
    """Many men draw in their breath."""
    s.add(puff(450, 2300, 0.75, 0.7, 1.0), 0.013 * gain, 0, t)


# ---------------------------------------------------------------- the place
away = [(PLAGUE, RISE), (PRIZE, WHERE), (YOURS, LEAN), (CATTLE, DOG), (HER, HOME), (BUT, YOUR)]                # the vase is turned to somewhere else


def camp(*keys):
    """Loudness keys of the camp, with the camp gone while the vase is elsewhere."""
    at = lambda t: float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))
    out = [k for k in keys if not any(a <= k[0] <= b for a, b in away)]
    for a, b in away:
        out += [(a - 0.05, at(a - 0.05)), (a + 0.35, 0), (b - 0.2, 0), (b + 0.25, at(b + 0.25))]
    return sorted(out)


s.crowd(*camp((0, 0.15), (3.4, 1.0), (4.6, 0.5), (SEER, 0.5), (SEER + 1, 0.15), (L(1), 0.12), (L(2), 0.25), (MEAN, 0.3), (MEAN + 0.5, 0.05), (PLAGUE, 0.05), (RISE, 0.2), (RISE + 0.9, 1.1), (EYES, 0.3), (L(4), 0.35), (NOTHING, 0.4), (NOTHING + 1.2, 0.7), (PRIZE, 0.6),
              (WHERE, 0.4), (L(8), 0.35), (AJAX, 0.12), (LEAN, 0.1), (LEAN + 0.5, 1.2), (WHAT, 0.35), (CATTLE, 0.15), (DOG, 0.05), (FACE, 0), (HOME, 0), (AWAY + 0.4, 0.25), (RUN, 0.3), (OTHERS, 0.35), (OTHERS + 1.0, 0.9), (ZEUS, 0.3), (BUT, 0.2), (HUT, 0.05), (YOUR, 0), (999, 0)))
s.sea(*camp((0, 0.3), (3, 0.8), (EYES, 0.5), (DOG, 0.4), (RUN, 0.5), (YOUR, 0.3), (GREATER, 0.3), (STILL, 0.5), (999, 0.6)))

# the night goes: fires, and one after another they are out
s.fire(1.5, 0, 3.3)
for i in range(9):
    s.add(puff(500, 3200, 0.42, 0.08, 2.0), 0.012, 0.8 - 0.19 * i, 0.55 + 0.30 * i)
s.steps(0.2, 2.8, 0.36, 0.8, 0.7, 0.2, 4)
for i, t in enumerate((1.7, 1.9, 2.1, 2.35, 2.65, 2.9, 3.15)):                                    # they sit; shields on the ground
    s.shield(t, 0.8, 0.7 if i < 3 else -0.6)

scratch(SEER + 1.6, 1.25, 1.0, -0.2)                                                             # what he knows: a bow

# ---------------------------------------------------------------- the coal: swallowed, waiting, up
s.bed(noise(60, 230), 0.010, (0, 0), (SWALLOW, 0), (SWALLOW + 0.8, 1.0), (BACK, 0.35), (PLAGUE, 0.3), (PLAGUE + 0.4, 0), (RISE - 0.2, 0.4), (EYES + 0.6, 1.8), (UP, 0.5), (PRIZE, 0.4), (PRIZE + 0.5, 0), (999, 0))
s.add(thud(64, 0.5), 0.13, 0.1, SWALLOW + 0.55)
s.add(puff(250, 1900, 0.6, 0.15), 0.013, 0.1, SWALLOW - 0.3)
breath(MEAN - 0.05, 0.9)
s.staff(MEAN + 0.75, 0.75)
s.add(puff(200, 1100, 0.4, 0.6), 0.018, 0.3, RISE + 0.05)                                       # the chair, and he is up
s.staff(RISE + 1.15, 1.15)
for t in rng.uniform(RISE + 0.7, RISE + 1.5, 9):
    s.add(puff(80, 460, 0.12), 0.015 * rng.uniform(0.6, 1.1), rng.uniform(-0.8, 0.8), float(t))
s.add(puff(180, 2600, 0.9, 0.5, 1.4), 0.024, 0, EYES - 0.05)                                      # the flame goes up into his eyes

# the plague: arrows over her head, and each feeds the fires
s.turn(PLAGUE, 1.8)
s.fire(0.9, PLAGUE + 0.9, RISE + 0.1, 0.5)
for i in range(6):
    t = PLAGUE + 0.4 + 1.25 * i
    s.add(ring(0.5, (196, 1, 0.10), (392, 0.5, 0.06)), 0.016, -0.8, t)
    s.add(puff(900, 5200, 0.85, 0.55, 1.2), 0.012, -0.1, t + 0.05)
    if t + 0.95 < RISE:
        s.add(thud(92, 0.25), 0.075, 0.6, t + 0.95)
        s.add(puff(200, 1500, 0.6, 0.12), 0.014, 0.6, t + 0.95)

# ---------------------------------------------------------------- the bargaining
s.add(puff(300, 2100, 0.5, 0.4, 1.3), 0.013, 0.05, GIRL + 0.2)                                    # his sleeve: a hand before her, over her, and away from her
s.add(puff(300, 2100, 0.6, 0.5, 1.3), 0.015, 0.05, WIFE + 0.15)
s.add(puff(260, 1700, 0.6, 0.4, 1.3), 0.012, 0.05, GIVE + 0.5)
s.add(puff(700, 3000, 0.7, 0.6, 1.2), 0.006, -0.1, GIVE + 1.0)                                    # she looks up, and breathes
for i in range(8):
    scratch(NOTHING + 0.1 + 0.1 * i, 0.42, 0.75, -0.7 if i < 4 else 0.7)
s.turn(PRIZE, 1.4)
s.steps(PRIZE + 0.7, PRIZE + 2.2, 0.46, 0.7, 0.3, -0.05)                                          # a man of the ranks brings her
s.add(puff(300, 2100, 0.5, 0.4, 1.3), 0.014, -0.1, PRIZE + 1.9)                                   # she stands before the king
s.shout(PRIZE + 2.6, 1.5, 0.75)


def spears(t, gain=1.0):
    """Four spears strike the ground, not quite together."""
    for _ in range(4):
        s.add(thud(rng.uniform(85, 115), 0.18), 0.026 * gain, rng.uniform(-0.8, 0.8), t + rng.uniform(0, 0.05))


for i in range(6):                                                                                # the army says what he is worth
    if PRIZE + 2.7 + 0.604 * i < LOSE - 0.3:
        spears(PRIZE + 2.7 + 0.604 * i)
s.add(puff(300, 2100, 0.6, 0.4, 1.3), 0.014, -0.1, LOSE + 0.2)                                    # the same man leads her away; no spears now
s.steps(LOSE + 0.7, WHERE - 0.3, 0.46, 0.7, -0.1, -0.7)
s.steps(LOSE + 1.2, LOSE + 3.4, 0.30, 0.45, 0.7, 0.95)                                            # the ranks turn their backs on him, on both sides
s.steps(LOSE + 1.05, LOSE + 3.2, 0.31, 0.45, -0.75, -0.95)
s.shore((0, 0), (LOSE + 1.6, 0), (LOSE + 3.2, 0.5), (WHERE - 0.25, 0.5), (WHERE, 0), (999, 0))    # and round him there is only the sea
for i, t in enumerate((THREE - 0.5, THREE - 0.15, THREE + 0.2, FOUR)):
    scratch(t, 0.5, 1.1, -0.4)
s.add(puff(300, 2000, 0.7, 0.7), 0.018, 0.2, COME + 0.7)                                         # the staff comes down
for t, f, p in ((AJAX + 0.38, 372, -0.3), (ODY + 0.42, 0, -0.1)):
    s.add(puff(400, 2600, 0.32, 0.7, 1.0), 0.020, p, t - 0.34)
    s.add(ring(0.9, (f, 1, 0.18), (f * 2.3, 0.6, 0.12), (f * 4.1, 0.3, 0.06)) if f else puff(120, 800, 0.16, 0.08), 0.022, p, t)
s.turn(YOURS - 0.05, 0.7, 0.9)
s.add(puff(400, 2600, 0.42, 0.7, 1.0), 0.022, 0.4, YOURS + 0.25)
s.add(thud(150, 0.12), 0.07, 0.1, YOURS + 0.68)                                                   # and it knocks at the door
s.add(ring(0.09, (620, 1, 0.014), (1430, 0.7, 0.009), (2600, 0.35, 0.005)), 0.05, 0.1, YOURS + 0.68)
s.fire(0.4, YOURS + 0.15, LEAN, -0.1)
breath(LEAN - 0.1, 1.3)
for t in rng.uniform(LEAN + 0.2, LEAN + 1.7, 22):                                                 # the ring leans back
    s.add(puff(80, 460, 0.12), 0.019 * rng.uniform(0.6, 1.1), rng.uniform(-0.85, 0.85), float(t))
for t in (LEAN + 0.4, LEAN + 0.75, LEAN + 1.2):
    s.shield(t, 0.6, rng.uniform(-0.7, 0.7))

# ---------------------------------------------------------------- his speech: far away it is loud, and near him there is nothing
s.turn(CATTLE, 1.0)
for t in (0.15, 0.95, 1.4, 2.2, 2.55):
    s.add(ring(0.7, (640, 1, 0.12), (1510, 0.7, 0.09), (2380, 0.4, 0.05)), 0.014, -0.3 + 0.25 * t, CATTLE + t)
s.bed(noise(1500, 5200), 0.0024, (0, 0), (CATTLE, 0), (CATTLE + 0.4, 1), (HILLS, 1), (HILLS + 1.4, 0), (999, 0))      # wind in the corn
s.turn(HILLS, 3.4, 0.9)
s.wind(1.7, (0, 0), (HILLS, 0), (HILLS + 1.8, 1), (SEA, 0.9), (SEA + 1.2, 0.3), (DOG - 0.12, 0.3), (DOG + 0.05, 0), (999, 0))
s.bed(noise(36, 95), 0.022, (0, 0), (HILLS + 0.8, 0), (SEA, 1), (DOG - 0.12, 0.8), (DOG + 0.05, 0), (999, 0))
s.shore((0, 0), (SEA - 0.8, 0), (SEA + 0.9, 1.5), (DOG - 0.12, 1.7), (DOG + 0.05, 0), (999, 0))       # and all of it is cut off
s.add(puff(120, 2400, 1.8, 0.6, 1.2), 0.040, 0, SEA)
scratch(FACE, 0.75, 1.5, 0.1)
s.steps(DOG + 0.32, DOG + 0.4, 1, 1.5, -0.1)                                                      # his foot, a step nearer to the king
s.add(puff(70, 260, 0.8, 0.3, 1.2) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 31 * np.arange(int(0.8 * SR)) / SR))), 0.026, 0.1, FACE + 0.35)        # very low, a dog
s.steps(FOUGHT + 0.5, GAVE + 0.2, 0.46, 0.6, 0.45, 0.25)                                          # the giving again, close: she is brought, the spears, once
s.add(puff(300, 2100, 0.5, 0.4, 1.3), 0.013, 0.0, GAVE - 0.05)
spears(GAVE + 0.95, 0.9)
s.add(thud(58, 0.7), 0.10, 0, HANDS + 0.4)                                                     # the blow, and the man of Troy on the ground with his shield
s.add(thud(82, 0.4), 0.060, 0.3, HANDS + 0.97)
s.add(ring(0.5, (1180, 1, 0.09), (2870, 0.5, 0.05)), 0.012, 0.3, HANDS + 0.99)
for i, f in enumerate((420, 0, 510, 0, 380, 455)):                                                # his prizes, one on another
    t = GREAT + 0.18 + 0.16 * i
    s.add(ring(1.2, (f, 1, 0.20), (f * 2.3, 0.6, 0.14), (f * 4.1, 0.3, 0.07)) if f else puff(90, 700, 0.18, 0.08), 0.018, -0.3 + 0.1 * i, t)
s.shore((0, 0), (SMALL - 0.1, 0), (SMALL + 0.3, 0.45), (HOME - 0.3, 0.45), (HOME, 0), (999, 0))
s.steps(SMALL + 0.2, HOME - 0.2, 0.70, 0.8, -0.3, 0.1)
s.steps(AWAY + 0.40, AWAY + 1.3, 0.45, 1.0, 0.0, -0.3)

# ---------------------------------------------------------------- the king, and the space he has
s.steps(RUN + 0.3, OTHERS - 0.5, 0.72, 0.7, 0.35, 0.1)
s.staff(OTHERS - 0.3, 0.6)
for t in rng.uniform(OTHERS + 0.2, OTHERS + 1.3, 12):
    s.add(puff(80, 460, 0.14), 0.014 * rng.uniform(0.6, 1.1), rng.uniform(-0.85, 0.85), float(t))
scratch(ZEUS - 0.05, 0.85, 1.2, -0.1)
s.add(puff(40, 160, 1.6, 0.3, 1.4), 0.032, 0, ZEUS + 0.35)                                       # thunder, very far
for t in np.arange(SHIPS + 0.1, BUT - 0.2, 0.085):                                                # tiny feet
    s.add(puff(1500, 5200, 0.03, 0.1), 0.0055 * rng.uniform(0.5, 1), rng.uniform(-0.4, 0.1), float(t))
s.add(thud(70, 0.5), 0.11, -0.15, BUT + 0.38)                                                     # the god sets down his foot between them, and his bow hums, as it did over the plague
s.add(ring(2.6, (196, 1, 0.75), (392, 0.5, 0.40), (588, 0.18, 0.22)), 0.013, -0.1, BUT + 0.42)
s.steps(BUT + 0.1, HUT - 0.2, 0.42, 0.35, -0.45, -0.9)                                            # and she goes home
s.add(puff(200, 1100, 0.35, 0.3), 0.014, 0.25, BUT + 2.65)                                        # his fist
s.turn(HUT - 0.05, 1.0, 0.8)
s.fire(0.55, HUT + 0.1, YOUR, -0.1)
s.bed(noise(38, 105), 0.026, (0, 0), (HUT + 0.4, 0), (TAKE + 0.7, 1), (YOUR - 0.05, 1), (YOUR + 0.05, 0), (999, 0))      # the shadow
s.add(puff(100, 700, 0.5, 0.2), 0.022, 0, TAKE + 0.75)

t = YOUR + 0.35                                                                                   # and then his heart, as in scene 1
while t < END - 0.2:
    s.add(thud(52, 0.24), 0.070, 0, t)
    s.add(thud(60, 0.18), 0.042, 0, t + 0.20)
    t += 0.92
s.add(ring(1.2, (2790, 1, 0.4), (4110, 0.35, 0.25)), 0.0042, -0.1, STILL + 1.25)                  # his hand is on the bronze

s.write()
OUT = os.path.join(S.R, "..", "assembly")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s6.wav"), os.path.join(OUT, "assembly_sound_mix.wav"))
