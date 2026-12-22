"""The baby's sleeveless linen tunic, cut from his own shape: the body of sculpt_baby.py (same units: BK, BZ) let out
by a finger's width, open at the neck and arms, with a skirt to the middle of his thighs. It is bound to the bones by
the same rule as his skin, so the two move together and the skin cannot come through.
"""
import numpy as np
import sculpt as S
from sculpt import chain, cone, ellipsoid, smin, sstep

BK, BZ = 0.909, 7.05
EASE, THICK = 0.7, 0.13
SHO = (11.0, 1.5, -22.8)


def units(P):
    return np.stack([np.abs(P[:, 0]) / BK, P[:, 1] / BK, (P[:, 2] - BZ) / BK], 1).astype(np.float32)


def torso(Q):
    d = cone(Q, (0, 1.6, -21.5), (9.0, 1.5, -22.6), 4.6, 3.6)
    d = smin(d, ellipsoid(Q, (0, 1.4, -30.0), (8.2, 6.8, 9.0)), 2.5)
    d = smin(d, ellipsoid(Q, (0, 0.3, -40.0), (9.7, 7.9, 8.6)), 2.5)
    d = smin(d, ellipsoid(Q, (0, 1.8, -48.5), (9.6, 7.8, 6.2)), 2.5)
    return smin(d, ellipsoid(Q, (4.6, 5.2, -50.0), (4.6, 4.4, 4.8)), 1.4)


def arm(Q):
    return chain(Q, [SHO, (12.8, 1.0, -30.0), (13.8, 0.4, -35.6), (14.6, 0.1, -41.5), (15.2, 0.0, -46.4)],
                 [3.6, 3.35, 2.9, 3.1, 2.2], 1.0)


def arm_share(P):
    """1 for the skin of his arms, 0 for his body's, even where they lie side by side."""
    Q = units(P)
    return sstep(-0.9, 0.9, torso(Q) - arm(Q)) * sstep(-21.0, -25.0, Q[:, 2] - 0.9 * (Q[:, 0] - 11.0))


def field(P):
    Q = units(P)
    x, y, z = Q.T
    d = torso(Q)
    d = smin(d, chain(Q, [(6.0, 1.5, -50.1), (6.7, 0.4, -56.5), (7.2, -0.1, -64.0)], [5.5, 5.8, 5.6], 1.2), 1.6)
    d = smin(d, cone(Q, (0, 0.9, -48.0), (0, 0.2, -64.0), 6.4, 6.0), 2.5) - EASE      # the cloth spans his legs
    a = np.arctan2(P[:, 0], -(y - 0.8))
    d = d - sstep(-34.0, -54.0, z) * (0.30 * np.sin(a * 11 + 0.8 * np.sin(a * 3)) + 0.16 * np.sin(a * 19 + 1.7))
    hem = -60.0 + 0.35 * np.sin(a * 5) - z
    neck = -ellipsoid(Q, (0, -0.6, -17.0), (7.0, 7.4, 5.2))
    hole = 0.55 - chain(Q, [(12.0, 1.5, -21.5), SHO, (12.6, 1.0, -28.0)], [3.6, 3.6, 3.35], 1.0)
    edge = np.maximum(np.maximum(hole, hem), neck)
    cloth = np.maximum(np.abs(d) - THICK, edge)
    roll = np.hypot(d, edge) - THICK * 1.9                                            # the turned hem
    return (BK * np.minimum(cloth, roll)).astype(np.float32)


def make(mat):
    P, F = S.nets(field, (-17, -13, -50), (17, 15, -5), 0.17)
    ob = S.mesh("astx_tunic", P, F, mat)
    W = S.to_world(P, S.AT["astx_"])
    ob.data.vertices.foreach_set("co", W.reshape(-1).astype(np.float32))
    ob.data.update()
    print(f"TUNIC {len(P)} verts", flush=True)
    return ob
