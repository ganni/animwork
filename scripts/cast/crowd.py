"""Bake the people of Troy who are only ever seen far off, out of the old cast: a guard walking his round and one
standing watch, a woman walking with a water jar on her head, two women talking.

Each comes out as one mesh holding every phase of its movement, the phase marked on the faces; life.py shows one phase
at a time. The old faces and cloth are plenty at twenty metres and more.
    blender -b --factory-startup -P scripts/cast/crowd.py            (writes crowd.blend, about a minute)
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Matrix, Vector
import anim, cast, hand, lib, mocap, shots

FPS = 24
OUT = os.path.join(anim.ROOT, "crowd.blend")


def lighten(objs, target):
    """No smoothing, and thin out the heavy ones before they are posed."""
    for o in objs:
        for m in list(o.modifiers):
            if m.type in ("SUBSURF", "SOLIDIFY", "BEVEL", "NODES"):
                o.modifiers.remove(m)
        n = len(o.data.vertices)
        if n > target:
            if o.data.shape_keys:
                o.shape_key_clear()
            m = o.modifiers.new("thin", "DECIMATE")
            m.ratio = target / n
            o.modifiers.move(len(o.modifiers) - 1, 0)


def bake(name, rig, objs, frames, travel=0.0, pose=None):
    """One mesh of all the frames, standing at the origin and facing -y; travel is how far it walks per frame."""
    V, F, M, P, mats, base = [], [], [], [], [], 0
    scene = bpy.context.scene
    for k, f in enumerate(frames):
        scene.frame_set(f)
        if pose:
            pose(f)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        inv = Matrix.Translation((0, travel * (f - frames[0]), 0)) @ rig.matrix_world.inverted()
        for o in objs:
            ev = o.evaluated_get(dg)
            me = ev.to_mesh()
            co = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", co)
            X = np.array(inv @ ev.matrix_world)
            V.append(co.reshape(-1, 3) @ X[:3, :3].T + X[:3, 3])
            slot = []
            for s in o.material_slots:
                if s.material not in mats:
                    mats.append(s.material)
                slot.append(mats.index(s.material))
            for p in me.polygons:
                F.append([base + v for v in p.vertices])
                M.append(slot[min(p.material_index, len(slot) - 1)] if slot else 0)
                P.append(k)
            base += len(me.vertices)
            ev.to_mesh_clear()
    V = np.concatenate(V)
    me = bpy.data.meshes.new(name)
    me.from_pydata(V.tolist(), [], F)
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", M)
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    me.attributes.new("phase", "INT", "FACE").data.foreach_set("value", np.array(P, np.int32))
    ob = bpy.data.objects.new(name, me)
    ob["phases"], ob["travel"] = len(frames), travel
    ob.use_fake_user = True
    print(f"BAKED {name}: {len(frames)} phases, {len(V) // len(frames)} points each, {travel * FPS:.2f} m/s, "
          f"height {V[:, 2].max() - V[:, 2].min():.2f}, lowest {V[:, 2].min():.3f}", flush=True)
    return ob


def cycle(ch, name):
    """Key one loop of a walking clip. Returns its length in film frames and how far it goes in one frame."""
    c = mocap.load(shots.CLIP[name])
    n = round((len(c["frames"]) - 1) / c["fps"] * FPS)
    ch["rig"].animation_data_clear()
    mocap.apply(ch["rig"], shots.CLIP[name], 1, n + 1, speed=(len(c["frames"]) - 1) / c["fps"] * FPS / n)
    s = bpy.context.scene
    s.frame_set(1)
    a = shots.wpos(ch, "pelvis")
    s.frame_set(n + 1)
    b = shots.wpos(ch, "pelvis")
    print("CYCLE", name, n, "frames, goes", tuple(round(v, 2) for v in b - a), flush=True)
    return n, -(b - a).y / n


def parts(prefix, skip=()):
    return [o for o in bpy.data.objects if o.name.startswith(prefix) and o.type == "MESH" and not o.hide_render
            and not any(k in o.name for k in skip)]


def main():
    lib.reset()
    c = cast.build_cast(xs=(0, 0, 0, 0))
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVES") and ("strand" in o.name or "lash" in o.name):
            o.hide_render = True
    shots.upd()
    done = []

    h = c["hector"]
    H = parts("hec_")
    lighten(H, 700)
    n, step = cycle(h, "walk")
    done.append(bake("crowd_guard_walk", h["rig"], H, range(1, n + 1), step))
    h["rig"].animation_data_clear()
    mocap.apply(h["rig"], shots.CLIP["idle"], 1, 73, seg=(3.0, 7.0), loop=False)
    done.append(bake("crowd_guard_stand", h["rig"], H, range(1, 73, 3)))

    w = c["nurse"]
    W = parts("nur_")
    lighten(W, 700)
    top = max((o.matrix_world @ Vector(b)).z for o in W for b in o.bound_box)
    prof = [(0.0, 0), (0.09, 0.0), (0.17, 0.12), (0.185, 0.22), (0.15, 0.32), (0.075, 0.38), (0.065, 0.42), (0.09, 0.45)]
    seg = 16
    V = [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for r, z in prof for i in range(seg)]
    F = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i)
         for j in range(len(prof) - 1) for i in range(seg)]
    me = bpy.data.meshes.new("crowd_jar")
    me.from_pydata(V, [], F)
    me.materials.append(lib.principled("crowd_clay", "#a4623d", rough=0.75))
    jar = lib.link(bpy.data.objects.new("crowd_jar", me))
    n, step = cycle(w, "walk")

    def carry(f):
        hp = shots.wpos(w, "head", tail=True)
        jar.matrix_world = Matrix.Translation((hp.x, hp.y, hp.z + (top - rest_top)))
        side = anim.left(w) * -1
        shots.reach(w, "R", jar.matrix_world.translation + side * 0.2 + Vector((0, 0, 0.16)), pole_world=side + Vector((0, 0, -0.5)),
                    hand_dir=(-side + Vector((0, 0, 1.2))).normalized())
    rest_top = (w["rig"].matrix_world @ w["rig"].data.bones["head"].tail_local).z
    done.append(bake("crowd_jar_walk", w["rig"], W + [jar], range(1, n + 1), step, carry))
    w["rig"].animation_data_clear()
    mocap.apply(w["rig"], shots.CLIP["idle"], 1, 73, seg=(5.0, 9.0), loop=False)
    done.append(bake("crowd_nurse_stand", w["rig"], W, range(1, 73, 3)))

    a = c["andromache"]
    A = parts("and_")
    lighten(A, 700)
    mocap.apply(a["rig"], shots.CLIP["idle"], 1, 73, seg=(9.0, 13.0), loop=False)
    done.append(bake("crowd_woman_stand", a["rig"], A, range(1, 73, 3)))

    for m in {m for o in done for m in o.data.materials if m}:
        m.name = "crowd_" + m.name.replace("crowd_", "")
    bpy.data.libraries.write(OUT, set(done), fake_user=True)
    print("WROTE", OUT, os.path.getsize(OUT) // 1000, "kB", flush=True)


if __name__ == "__main__":
    main()
