"""The sound of "The one who stayed" (Episode 1, scene 15), made with numpy, no recordings but the duduk. It takes over the two armies where
scene 14 left them, and the vase turns away from them: they thin out to the right, one last man, and then only the sea. Horses tear at clover,
one breathes out. The ships make no sound at all. A discus flies twice. Then the waves come up the sand, as in the picture, and a man
breathes. After "Soon" the duduk begins the phrase of the title and doesn't finish it.
The times are those of iliad/test/stayed/stayed.js; the tools are those of iliad/ep1/sound.py.

    <Blender's python> scripts/iliad/stayed_sound.py        # renders/iliad/stayed/stayed_sound_mix.wav, with the voice in it
"""
import os, shutil, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "iliad", "ep1"))
import sound as S
from sound import SR, noise, puff, ring, rng, thud

s = S.Scene(15)
s.music = []
END = s.end
# as in stayed.js
SNORT, FLY, FOOT, STRIDE = 6.15, 1.05, 120, 177
FIRST, SECOND, SHIPS, SHORE, TO_HIM, STOP, ACHILLES = s.now(10.95, 14.15, 7.1, 10.8, 15.65, 18.2, 18.62)


def foot(t, gain, pan):                                                                            # (as in ships_sound.py)
    s.add(puff(70, 440, 0.13), 0.034 * gain * rng.uniform(0.75, 1.15), pan, t)
    s.add(puff(900, 3600, 0.12, 0.35), 0.0050 * gain, pan, t + 0.03)
    if rng.random() < 0.22:
        s.add(ring(0.16, (rng.uniform(1500, 2600), 1, 0.022), (rng.uniform(3000, 4600), 0.5, 0.014)), 0.0034 * gain, pan, t + rng.uniform(0.02, 0.10))


# ---------------------------------------------------------------- the armies, and then not the armies
for k in range(26):                                                                                # each man goes out of hearing when the vase has turned past him: the last one last
    late, off, size, side = (k / 25) ** 0.8, rng.uniform(0, STRIDE), rng.uniform(0.93, 1.03), rng.uniform(-0.6, 0.6)
    gone = 1.0 + 2.5 * late
    for n in range(12):
        t = ((n + 0.5) * STRIDE / 2 - off) * size / FOOT
        if 0 <= t < gone:
            foot(t, 0.62 * (1 - t / gone) ** 0.7, float(np.clip(side + 0.45 * t, -0.8, 0.9)))
s.bed(noise(28, 85), 0.028, (0, 1.25), (0.5, 0.8), (1.9, 0), (999, 0))                             # the ground, as it hummed at the end of scene 14
s.bed(noise(50, 160), 0.013, (0, 1.2), (0.5, 0.7), (1.9, 0), (999, 0))
for t, dur, gain in ((0.1, 2.3, 1.7), (3.0, 1.9, 0.9), (SHIPS, 1.6, 0.9), (SHORE, 1.6, 0.9), (TO_HIM, 2.7, 1.1)):
    s.turn(t, dur, gain)

# ---------------------------------------------------------------- the sea, first far and then near
s.sea((0, 0.35), (1.5, 0.5), (3.4, 1.2), (TO_HIM + 0.15, 1.25), (STOP, 1.0), (END, 1.0))
for k, top in enumerate((14.35, 19.55, 24.75, 29.95)):                                             # (no reading moves them) the waves run up the sand when they do so in the picture
    g = (0.35, 1.0, 0.95, 1.15)[k]
    s.add(puff(90, 700, 3.2, 0.42, 1.8), 0.026 * g, -0.45, top - 1.5)
    s.add(puff(600, 3400, 2.8, 0.50, 1.8), 0.0085 * g, -0.35, top - 1.3)
    s.add(puff(2200, 8800, 2.6, 0.30, 1.7), 0.0042 * g, -0.25, top - 0.4)                          # and it hisses as the water goes back

# ---------------------------------------------------------------- the horses
t = 3.7
while t < 7.9:
    near, pan = float(np.interp(t, (3.7, 4.6, 7.0, 7.9), (0.4, 1, 1, 0.2))), rng.choice((-0.45, 0.4))
    s.add(puff(1300, 6200, rng.uniform(0.06, 0.13), 0.7, 0.8), 0.011 * near * rng.uniform(0.6, 1.1), pan, t)                # a tuft is torn off
    for k in range(int(rng.integers(2, 4))):
        s.add(puff(260, 1300, 0.09, 0.4), 0.0085 * near * rng.uniform(0.6, 1.0), pan, t + 0.28 + 0.31 * k)                  # and chewed
    t += rng.uniform(0.42, 0.75)
flutter = puff(180, 1500, 0.75, 0.12, 1.3)
s.add(flutter * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 23 * np.arange(len(flutter)) / SR))), 0.034, -0.4, SNORT)       # one breathes out, with loose lips
s.add(puff(700, 3200, 0.6, 0.15), 0.008, -0.45, SNORT + 0.05)

# ---------------------------------------------------------------- the discus: it goes, it is in the air, it is in the sand
for at, near, a, b in ((FIRST, 0.5, -0.7, 0.1), (SECOND, 1.0, -0.4, 0.5)):
    s.add(puff(500, 3000, 0.34, 0.75, 1.2), 0.022 * near, a, at - 0.27)
    n = int(FLY * SR)
    u = np.arange(n) / SR
    s.add(noise(420, 1500, n) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * u)) * np.sin(np.pi * np.minimum(1, u / FLY * 0.9 + 0.1)), 0.0062 * near, (a + b) / 2, at)
    s.add(thud(98, 0.26), 0.075 * near, b, at + FLY)
    s.add(puff(500, 3800, 0.22, 0.05), 0.020 * near, b, at + FLY)
    s.add(puff(1600, 6000, 0.45, 0.2), 0.0055 * near, b, at + FLY + 0.05)                          # the sand falls back
s.add(puff(80, 420, 0.13), 0.022, -0.35, SECOND + 0.72)                                            # his other foot comes down

# ---------------------------------------------------------------- he breathes: out as his back sinks
for k, at in enumerate((ACHILLES + 1.45, ACHILLES + 5.85, ACHILLES + 10.25)):
    s.add(puff(320, 1900, 1.7, 0.22, 1.5), (0.0150, 0.0105, 0.0095)[k], 0.0, at)
    s.add(puff(900, 3600, 1.1, 0.55, 1.4), (0.0030, 0.0024, 0.0022)[k], 0.0, at - 1.35)

s.duduk(s.E(1) + 0.15, END - s.E(1) - 0.2, 0.9, 0.36)                                              # the phrase of the title, left unfinished
s.write()
OUT = os.path.join(S.R, "..", "stayed")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(S.R, "sound", "s15.wav"), os.path.join(OUT, "stayed_sound_mix.wav"))
