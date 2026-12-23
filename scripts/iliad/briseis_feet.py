"""Scene 9's walks in numbers, before anyone looks at them: do the feet slide, do legs come through the cloth, do people pass
through each other? No picture is made.

    scripts/iliad/gpu.sh blender -b --factory-startup -P scripts/iliad/briseis_feet.py -- --frames 1189:1261      (the last shot)
    ... --frames 880:955 (the porch), --frames 547:618 (over the sill)

SLIDE: while a foot stands, how far the skin that touches the ground moves over it (cm from landing to leaving, and the
fastest mm in one frame). SINKS: the soles of a standing foot against the real ground, lumps and all. HEM: points of the lower
leg, above the hem, that no cloth covers from outside. NEAR: how close two of them come, cloth to cloth. OVER: how far a foot
clears the sill. Placed as briseis_shot.py's stand() places them.
"""
import bpy, math, os, sys
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import briseis
import briseis_cut as cut
import yard

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
A, B = (int(v) for v in (argv[argv.index("--frames") + 1] if "--frames" in argv else "1189:1261").split(":"))
FILES = {w: cut.baked(w, A)[0] for w in ("hera", "bris", "herb", "patr") if cut.baked(w, A)}
bpy.ops.wm.read_factory_settings(use_empty=True)
people = {w: briseis.Woman(os.path.join(briseis.ROOT, "renders", "cache", f + ".blend")) for w, f in FILES.items()}
M = yard.hall_matrix()
WAY = {w: cut._COME[w][1:3] if f.endswith("_come") else (cut.HALL(3.12, 3.15), cut.STEP) for w, f in FILES.items()}      # the line each one's ground was taken along
FOOTING = {w: yard.footing(*WAY[w]) for w in people if "level" in people[w].d}


def under(w, X):
    """The height of the ground its bake gave a foot (points X)."""
    if w not in FOOTING:
        return None
    (f0, r0), (f1, r1) = WAY[w]
    f, r = yard.places(X[:, 0], X[:, 1])
    return FOOTING[w](float(np.median(((f - f0) * (f1 - f0) + (r - r0) * (r1 - r0)) / math.dist(*WAY[w]))))


def points(o, dg=None):
    m = o.evaluated_get(dg).data if dg else o.data
    P = np.empty(len(m.vertices) * 3, np.float32)
    m.vertices.foreach_get("co", P)
    M = np.array(o.matrix_world)
    return P.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


feet, near, over, bare = {w: [] for w in people}, {}, {}, {w: [] for w in people}
sole = {}
for n in range(A, B + 1):
    t, cloth = cut.time(n), {}
    for w, q in people.items():
        f, r, turn, _ = cut.where(w, t)
        k = cut.baked(w, n)[1]
        hip = q.d["hip"][q.frames.index(k)] * q.size
        x, y = yard.on(f, r)
        q.pose(k, Matrix.Translation((x, y, float(q.d["level"]) if "level" in q.d else yard.slope(x, y))) @ Matrix.Rotation(math.pi / 2 - yard.YAW - math.radians(turn), 4, "Z") @ Matrix.Translation((-float(hip[0]), 0, 0)))
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        body = next(o for o in q.objs if o.type == "MESH" and o.name.split(".")[0].endswith("bust"))
        P = points(body, dg)
        if w not in sole:                                              # the skin of each foot, once and for all
            R = np.empty(len(body.data.vertices) * 3, np.float32)
            body.data.vertices.foreach_get("co", R)
            R = R.reshape(-1, 3)
            low = R[:, 2] - R[:, 2].min()
            sole[w] = [np.nonzero((low < 0.10) & (R[:, 0] * s > 0.01))[0] for s in (1, -1)], np.nonzero((low > 0.10) & (low < 0.42))[0][::9]
        ground = np.array([yard.slope(*p) for p in ((x, y), (x + 1, y), (x, y + 1))])
        up = lambda X: X[:, 2] - (ground[0] + (X[:, 0] - x) * (ground[1] - ground[0]) + (X[:, 1] - y) * (ground[2] - ground[0]))
        level = lambda X: X[:, 2] - under(w, X) if w in FOOTING else up(X)
        feet[w].append([(P[i], level(P[i])) for i in sole[w][0]])
        if FILES[w].endswith("_come"):                                 # (the sill's top: hall.sill)
            for i in sole[w][0]:
                fa, ra = yard.places(P[i][:, 0], P[i][:, 1])
                m = np.abs(fa - cut.GATE[0][0]) < 0.105
                if m.any():
                    over.setdefault(w, []).append((float((up(P[i][m])).min()) - 0.077, n))
        robes = [o for o in q.objs if o.get("follows") == "baked" and not o.name.split(".")[0].endswith(("belt", "roll"))]
        C = [points(o) for o in robes]
        cloth[w] = np.concatenate(C)
        trees = [BVHTree.FromPolygons(c.tolist(), [tuple(p.vertices) for p in o.data.polygons]) for c, o in zip(C, robes)] if (n - A) % 6 == 0 else None
        if trees:
            L = P[sole[w][1]]
            mid, hem, out = np.array((x, y)), up(np.concatenate(C)).min(), 0
            L = L[up(L) > hem + 0.06]
            for p in L:
                d = Vector((*(p[:2] - mid), 0)).normalized()
                hit = lambda low: any(T.ray_cast(Vector(p) - d * 0.004 - Vector((0, 0, low)), d, 1.0)[0] is not None for T in trees)
                if not hit(0.0) and any(hit(v) for v in (0.04, 0.08, 0.12)):        # bare, though there is cloth lower down on that side (the hem isn't level)
                    out += 1
            bare[w].append((n, out, len(L)))
    if (n - A) % 3 == 0:
        W = list(people)
        for a in range(len(W) - 1):
            kd = KDTree(len(cloth[W[a]][::3]))
            for i, p in enumerate(cloth[W[a]][::3]):
                kd.insert(p, i)
            kd.balance()
            for b in range(a + 1, len(W)):
                d = min(kd.find(p)[2] for p in cloth[W[b]][::7])
                near.setdefault((W[a], W[b]), []).append((d, n))

for w in people:
    for s, side in enumerate(("left", "right")):
        steps, run, deep = [], [], []
        for i in range(len(feet[w]) - 1):
            (P, h), (Q, g) = feet[w][i][s], feet[w][i + 1][s]
            floor = min(min(x[s][1].min() for x in feet[w]), 0.01)
            on = (h < floor + 0.012) & (g < floor + 0.012)               # skin that touches the ground in both frames
            if on.sum() >= 12:
                run.append((Q[on] - P[on])[:, :2].mean(0) * 1000)
                if len(run) == 8:                                        # flat on the ground by now
                    deep.append(float(np.mean(P[on][:, 2] - yard.lay(P[on][:, 0], P[on][:, 1], M)[0])) * 100)
            elif run:
                steps.append(run)
                run = []
        steps += [run] if run else []
        steps = [np.array(r) for r in steps if len(r) >= 4]
        mm = lambda r: np.linalg.norm(r, axis=1)
        print(f"SLIDE {w} {side}: " + ("; ".join(f"{len(r)} frames on the ground: landing {mm(r)[0]:.0f} mm, standing {np.linalg.norm(r[1:-1].sum(0)) / 10:.1f} cm in all and at most {mm(r[1:-1]).max():.1f} mm a frame, leaving {mm(r)[-1]:.0f} mm" for r in steps) or "never stands long enough"), flush=True)
        print("   SINKS: soles above the real ground, cm: " + ", ".join(f"{v:+.1f}" for v in deep))
        print("   mm a frame: " + " | ".join(" ".join(f"{v:.0f}" for v in mm(r)) for r in steps), flush=True)
    print(f"LOWEST {w}: {min(x[s][1].min() for x in feet[w] for s in (0, 1)) * 100:+.1f} cm; per frame the lowest foot between "
          f"{min(min(x[0][1].min(), x[1][1].min()) for x in feet[w]) * 100:+.1f} and {max(min(x[0][1].min(), x[1][1].min()) for x in feet[w]) * 100:+.1f} cm from the ground")
    n, o, k = max(bare[w], key=lambda v: v[1])
    print(f"HEM {w}: at worst {o} of {k} points of the lower leg uncovered, frame {n}")
for w, v in over.items():
    print(f"OVER {w}: the lowest skin above the sill's top, crossing it: {min(v)[0] * 100:+.1f} cm at frame {min(v)[1]}")
for (a, b), v in near.items():
    print(f"NEAR {a} and {b}: {min(v)[0] * 100:.1f} cm at frame {min(v)[1]}")
