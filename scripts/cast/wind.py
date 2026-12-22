"""The one wind of the evening. life.py moves cloth, leaves and dust with it and air_sound.py lets it be heard, so what is
seen and what is heard rise and fall together. Plain numpy: no Blender needed.
"""
import numpy as np

FPS = 24
# how hard it blows along each shot, as (frame, strength): it falls away when something is said or touched
BEATS = {4: ((1, 0.35), (40, 0.55), (70, 0.3), (112, 0.45), (140, 0.85), (156, 0.7)),
         10: ((1, 0.45), (40, 0.6), (74, 1.0), (104, 0.6), (140, 0.4), (170, 0.12), (216, 0.18))}


def gust(shot, f):
    """Strength of the wind, 0 to about 1.2, at frame f (a number or an array) of a shot."""
    f = np.asarray(f, float)
    k = np.array(BEATS.get(shot, ((1, 0.5),)), float)
    x = np.clip(np.searchsorted(k[:, 0], f) - 1, 0, max(len(k) - 2, 0))
    if len(k) > 1:
        u = np.clip((f - k[x, 0]) / (k[x + 1, 0] - k[x, 0]), 0, 1)
        g = k[x, 1] + (k[x + 1, 1] - k[x, 1]) * u * u * (3 - 2 * u)
    else:
        g = np.full(f.shape, k[0, 1])
    t = f / FPS + shot * 7.3
    wob = 0.5 * np.sin(2.1 * t) + 0.3 * np.sin(3.7 * t + 1.0) + 0.2 * np.sin(6.3 * t + 2.0)
    return np.maximum(g * (1 + 0.28 * wob), 0.0)


def phase(shot, f):
    """How far the ripples have run by each whole frame in f: they hurry in a gust. f must be consecutive."""
    w = 2.2 + 3.4 * gust(shot, f)
    return np.concatenate([[0], np.cumsum(w[:-1])]) / FPS
