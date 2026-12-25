"""The sound of "The daughter" (Episode 1, scene 11), made with numpy, no recordings. The sea of scene 10 goes on, now under Odysseus' ship.
The staff that was held against the king in scene 3 falls to the ground, because the old man needs both arms. The prayer goes over the vase as
a breath. The god lets his string go slack without a note, and his arrow is heard only as it goes back among the others. Then the fires go
out one after the other, and for a moment there is nothing. At the end the noise of battle comes, and stops at its loudest: it was only longed for.
The times are those of iliad/test/daughter/daughter.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/daughter_sound.py        # renders/iliad/daughter/daughter_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import SR, band, noise, puff, ring, rng, thud

s = S.Scene(11)
s.music = []
END = s.end
# as in daughter.js
TURN, COMES, PUTS, GOES, ARMS, LIFTS, PRAYS, SMOKE, HEARS, BACK, OVER, STILL, ON, SITS, EATS, LONGS = 0.95, 5.12, 5.84, 6.37, 7.53, 10.62, 11.91, 12.41, 14.09, 14.96, 16.31, 19.0, 20.07, 23.12, 25.23, 26.87
(TURN, COMES, PUTS, GOES, ARMS, LIFTS, PRAYS, SMOKE, HEARS, BACK, OVER, STILL, ON, SITS, EATS, LONGS) = s.now(TURN, COMES, PUTS, GOES, ARMS, LIFTS, PRAYS, SMOKE, HEARS, BACK, OVER, STILL, ON, SITS, EATS, LONGS)
GONE = END - 0.66                                                                                  # the battle is not there any more


def cloth(t, dur=0.45, gain=1.0, pan=0.0):
    s.add(puff(300, 2100, dur, 0.4, 1.3), 0.012 * gain, pan, t)


def wood(t, gain=1.0, pan=0.0, f=900):                                                             # light dry wood, knocking on wood
    s.add(ring(0.09, (f, 1, 0.011), (f * 2.31, 0.75, 0.007), (f * 4.1, 0.4, 0.004)), 0.05 * gain, pan, t)


def creak(t, dur, f0, f1, gain=1.0, pan=0.0):                                                      # wood that bends
    x = t
    while x < t + dur:
        f = f0 + (f1 - f0) * (x - t) / dur
        s.add(ring(0.06, (f, 1, 0.012), (f * 2.7, 0.5, 0.008), (f * 5.2, 0.25, 0.004)), 0.020 * gain * rng.uniform(0.4, 1), pan, x)
        x += rng.uniform(0.035, 0.085)


def croak(t, gain=1.0, pan=0.0, f=34):
    n = int(0.34 * SR)
    u = np.arange(n) / n
    s.add(band(rng.normal(0, 1, n) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * f * u * 0.34))), 480, 1900) * np.sin(np.pi * u) ** 0.6, 0.040 * gain, pan, t)


# ---------------------------------------------------------------- the shore becomes a picture, and its sea carries a ship
s.shore((0, 1.0), (0.3, 0.9), (1.3, 0.25), (2.2, 0), (999, 0))
s.sea((0, 0.6), (TURN, 1.1), (2.2, 1.9), (4.2, 1.6), (5.5, 0.5), (ARMS, 0.22), (LIFTS, 0.15), (ON + 0.4, 0), (SITS - 0.7, 0.3), (SITS + 0.6, 1.5), (LONGS, 1.2), (LONGS + 0.8, 0.5), (GONE - 0.1, 0.3), (GONE + 0.15, 1.5), (999, 1.5))
s.add(puff(600, 3800, 0.75, 0.35, 1.2), 0.013, 0.1, 0.12)                                          # the brush
s.turn(TURN - 0.05, 1.9, 1.3)
for x in (1.44, 3.04, 4.64):                                                                       # the oars go in every 1.6 s
    near = float(np.interp(x, (1.3, 2.6, 4.64), (0.8, 1.2, 0.5)))
    for p in (-0.45, 0.35):
        s.add(puff(250, 1700, 0.55, 0.3), 0.021 * near, p, float(x) + 0.1 * (p > 0))
        s.add(ring(0.12, (240, 1, 0.03), (610, 0.5, 0.02)), 0.026 * near, p, float(x) + 0.1 * (p > 0))
    creak(float(x) + 0.35, 0.45, 210, 290, 0.8 * near, 0.1)
s.turn(4.05, 1.4, 1.1)
s.add(puff(70, 700, 0.8, 0.12, 1.6), 0.040, -0.5, 4.7)                                             # the keel runs up the sand
s.add(puff(900, 5200, 0.7, 0.2, 1.6), 0.011, -0.5, 4.7)

# ---------------------------------------------------------------- her father
s.steps(COMES, GOES + 0.4, 0.45, 1.0, -0.6, -0.25)
u = np.arange(COMES, ARMS, 0.002)                                                                  # she walks, and then she runs: her feet come down when they do so in the picture (gown() in daughter.js)
r = np.clip((u - GOES) / (ARMS - GOES), 0, 1)
way = 165 * (np.minimum(u, GOES) - COMES) / 150 + (190 * r + 147 * r * r) / 262
for t in u[1:][np.diff(np.floor(2 * way - 0.5)) > 0]:
    s.steps(float(t), float(t) + 0.01, 0.5, 1.25 if t > GOES else 0.55, float(np.interp(t, (COMES, ARMS), (-0.5, 0.0))))
s.add(puff(500, 2800, ARMS - GOES, 0.7, 1.2), 0.012, -0.1, GOES)                                   # and her dress
cloth(PUTS, 0.5, 1.6, 0.25)
s.add(puff(400, 2300, 0.42, 0.85, 1.0), 0.015, 0.1, PUTS + 0.14)                                   # his staff
s.staff(PUTS + 0.58, 0.75, -0.05)
for k, (d, g) in enumerate(((0.58, 1.3), (0.70, 0.8), (0.79, 0.5), (0.85, 0.3))):
    wood(PUTS + d, g, -0.1, 620 + 90 * k)
    s.add(ring(0.5, (1240 + 60 * k, 1, 0.10), (2870, 0.5, 0.06)), 0.009 * g, -0.15, PUTS + d)      # and the gold on it
s.add(thud(92, 0.22), 0.085, 0.05, ARMS)                                                           # she is there
cloth(ARMS - 0.05, 0.6, 2.8, 0.05)
s.add(puff(350, 1500, 0.9, 0.3, 1.6), 0.0085, 0.05, ARMS + 0.35)                                   # and he breathes out
s.add(puff(500, 2300, 0.8, 0.5, 1.6), 0.0060, -0.05, ARMS + 1.35)                                  # and she
cloth(LIFTS - 0.25, 0.6, 1.8, 0.1)
cloth(LIFTS + 0.5, 0.9, 1.4, 0.15)

# ---------------------------------------------------------------- the prayer goes over to the god
s.fire(0.42, 5.0, ON, 0.35)
s.add(puff(120, 900, 0.9, 0.3, 1.4), 0.030, 0.3, PRAYS - 0.05)                                     # the fire on the altar stands up
for k in range(6):                                                                                 # the smoke: a breath that goes to the right
    s.add(puff(500 + 120 * k, 2200 + 300 * k, 0.7, 0.5, 1.2), 0.0085, -0.1 + 0.15 * k, SMOKE + 0.27 * k)
s.turn(HEARS - 1.0, 1.3, 1.1)
s.fire(1.15, HEARS - 1.05, OVER + 1.35, 0.45)                                                      # the pyres
s.fire(0.9, HEARS - 0.85, OVER + 1.5, 0.7)
s.bed(noise(38, 130), 0.026, (0, 0), (HEARS - 1.2, 0), (HEARS, 1), (OVER, 0.9), (OVER + 2.1, 0), (999, 0))
cloth(HEARS + 0.05, 0.35, 0.9, 0.0)
creak(HEARS + 0.44, 0.42, 330, 180, 1.2, 0.05)                                                     # the bow unbends
s.add(puff(1200, 5200, 0.42, 0.7, 1.0), 0.011, -0.05, BACK + 0.14)                                 # the arrow, and the others move for it
for k in range(11):
    d = 0.60 + abs(rng.normal(0, 0.09))
    wood(BACK + d, 1.7 * rng.uniform(0.35, 1) * np.exp(-(d - 0.6) * 5), -0.15 + rng.uniform(-0.1, 0.1), rng.uniform(820, 1500))
s.add(thud(150, 0.10), 0.045, -0.1, BACK + 0.61)

# ---------------------------------------------------------------- "The plague is over": the night is wiped off, and its fires go with it
for k, a in enumerate((0, 0.5, 1.05, 1.6)):
    s.add(puff(500, 4200, 0.62, 0.45, 1.1), 0.020, -0.2 + 0.25 * k, OVER + a)
    s.add(puff(120, 700, 0.62, 0.45, 1.1), 0.015, -0.2 + 0.25 * k, OVER + a)
for at, p in ((1.23, 0.4), (1.38, 0.65)):
    s.add(puff(1500, 7500, 0.85, 0.08, 1.8), 0.011, p, OVER + at)
s.steps(OVER + 0.25, OVER + 2.2, 0.52, 0.6, -0.4, -0.85)                                           # Odysseus goes back to his ship
cloth(OVER + 0.35, 0.6, 1.4, 0.05)
s.add(puff(300, 1300, 1.0, 0.4, 1.5), 0.0060, 0.0, STILL + 0.05)                                   # they breathe

# ---------------------------------------------------------------- where the assembly was
s.turn(ON - 0.05, 1.5, 1.4)
s.wind(1.0, (0, 0), (OVER + 1, 0), (STILL, 0.35), (ON + 0.4, 0.9), (ON + 1.6, 1.3), (SITS, 0.8), (EATS, 0.45), (LONGS, 0.3), (GONE, 0), (GONE + 0.2, 0.7), (999, 0.7))
croak(ON + 1.28, 1.15, 0.12)
croak(ON + 1.74, 0.8, 0.12, 31)
s.turn(SITS - 0.55, 1.5, 1.3)

# ---------------------------------------------------------------- Achilles
for k in range(3):                                                                                 # his heart, as his hand feels it
    t = EATS + 0.19 + 0.766 * k
    g = min(1, 0.7 + 0.2 * k)
    s.add(thud(52, 0.24), 0.105 * g, 0, t)
    s.add(thud(60, 0.18), 0.062 * g, 0, t + 0.20)

# the noise of battle: from far off, all at once near, and cut off
rise = ((0, 0), (LONGS - 0.5, 0), (LONGS + 0.3, 0.35), (LONGS + 1.0, 1.0), (GONE - 0.04, 1.5), (GONE + 0.02, 0), (999, 0))
s.crowd(*[(t, 2.0 * v) for t, v in rise])
s.bed(noise(30, 120), 0.040, *rise)
s.bed(noise(500, 2400), 0.0065, *rise)
s.shout(LONGS + 0.35, GONE - LONGS - 0.35, 0.55)
for late, over, p in ((0, 0, -0.1), (0.22, 0, 0.1), (0.05, 1.6, 0.3), (0.3, 0, 0.55)):            # when the four strike
    t = LONGS + 0.7 + late + (np.pi / 2 - over) / 5.4
    while t < GONE - 0.05:
        g = float(np.interp(t, (LONGS + 0.6, GONE), (0.7, 1.3)))
        s.shield(t, 1.5 * g, p)
        s.add(ring(0.5, (rng.uniform(1900, 2500), 1, 0.09), (rng.uniform(3900, 4700), 0.6, 0.05)), 0.010 * g, p, t)
        t += 2 * np.pi / 5.4
for t in np.sort(rng.uniform(LONGS + 0.3, GONE - 0.1, 26)):                                        # and many more behind them
    s.shield(float(t), 0.5 * float(np.interp(t, (LONGS + 0.3, GONE), (0.4, 1.4))), float(rng.uniform(-0.8, 0.8)))
s.add(puff(300, 1500, 0.55, 0.25, 1.5), 0.011, 0.0, GONE + 0.12)                                   # he sinks down again

s.write()
OUT = os.path.join(S.R, "..", "daughter")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s11.wav"), os.path.join(OUT, "daughter_sound_mix.wav"))
