"""Put the redesigned Andromache (andromache_redesign.blend) on the old one's rig.

install() appends her, binds the bust, veil and dress to the rig's bones and the rest to the head, hides the old
body and head (the old hands stay, in her skin colour). Run directly, it renders one still of a shot already
animated in anim.blend (which it never saves):
    blender -b anim.blend -P scripts/cast/sculpt_shot.py -- --bust file.blend [--frame 155] [--tag shot]
        [--res 1920x1080] [--samples 64] [--nudge x,y,z] [--cam x,y,z,dist,lens]
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Matrix, Vector
import sculpt as S

SKIN_TINT = np.array((0.74, 0.69, 0.66))


def _bone_attach(o, rig, bone):
    b = rig.data.bones[bone]
    basis = o.matrix_basis.copy()
    o.parent, o.parent_type, o.parent_bone = rig, "BONE", bone
    o.matrix_parent_inverse = (b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted()
    o.matrix_basis = basis


def _skin(o, rig, names):
    """Head above the jaw, neck, then the nearest bones below, blended so nothing creases."""
    bones = rig.data.bones
    me = o.data
    co = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    M = np.array(o.matrix_world)
    W = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    P = np.stack([W[:, 0] * 100, (W[:, 1] - S.EYE_Y) * 100, (W[:, 2] - S.EYE_Z) * 100], 1)
    D = []
    for b in names:
        a, c = np.array(bones[b].head_local), np.array(bones[b].tail_local)
        t = np.clip(((W - a) @ (c - a)) / ((c - a) @ (c - a)), 0, 1)
        D.append(np.linalg.norm(W - a - t[:, None] * (c - a), axis=1))
    D = np.array(D).T
    inv = 1 / np.maximum(D, 1e-4) ** 4
    cut = np.sort(inv, 1)[:, -min(3, len(names))][:, None]
    inv = np.where(inv >= cut, inv, 0)
    low = inv / inv.sum(1, keepdims=True)
    h = S.sstep(-13.0, -7.5, P[:, 2] - 0.45 * np.clip(P[:, 1], -8, 8))
    k = S.sstep(-22.5, -15.0, P[:, 2]) * (1 - h)
    g = {"head": h, "neck": k}
    for i, b in enumerate(names):
        g[b] = g.get(b, 0) + low[:, i] * (1 - h - k)
    for b, w in g.items():
        vg = o.vertex_groups.new(name=b)
        q = np.round(w * 4000).astype(int)          # coarser steps show as ridges on the bent neck
        order = np.argsort(q, kind="stable")
        vals, first = np.unique(q[order], return_index=True)
        for v, idx in zip(vals, np.split(order, first[1:])):
            if v:
                vg.add(idx.tolist(), float(v) / 4000, "REPLACE")
    o.parent = rig
    md = o.modifiers.new("rig", "ARMATURE")
    md.object = rig
    o.modifiers.move(len(o.modifiers) - 1, 0)


def install(rig, path, prefix="and_"):
    """Append her from path and bind her to rig (in its rest pose). Returns {name: object}."""
    scene = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.startswith(prefix) and o.type != "ARMATURE" and not any(k in o.name for k in ("_hand", "_cuff")):
            o.hide_render = True
    # the old body stays for its feet and sandals, below the new dress's hem
    body = bpy.data.objects.get(prefix + "body")
    if body:
        vg = body.vertex_groups.new(name="feet")
        vg.add([v.index for v in body.data.vertices if v.co.z < 0.13], 1.0, "REPLACE")
        mk = body.modifiers.new("feet_only", "MASK")
        mk.vertex_group = "feet"
        body.hide_render = False
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("andx_")]
    new = {o.name: o for o in dst.objects if o}
    for o in new.values():
        scene.collection.objects.link(o)
    import sculpt_dress
    sculpt_dress.no_fine_shadows(new.values())
    arms = [f"{s}_{b}" for s in "LR" for b in ("clav", "upperarm", "forearm")]
    for name, o in new.items():
        if name.startswith("andx_bust"):
            _skin(o, rig, ["pelvis", "spine", "chest"] + arms)
        elif name.startswith("andx_veil"):
            _skin(o, rig, ["spine", "chest", "L_clav", "R_clav"])
        elif name.startswith("andx_chiton"):
            # the same bones as the body under it (so the arms can't push through at the armholes), and the legs
            _skin(o, rig, ["pelvis", "spine", "chest"] + arms + ["L_thigh", "R_thigh", "L_shin", "R_shin"])
        elif name.startswith("andx_pin"):
            _bone_attach(o, rig, "chest")
        else:
            _bone_attach(o, rig, "head")
    m = bpy.data.materials.new("andx_handskin")
    m.use_nodes = True
    b = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*(S.srgb("#d79f7c") * SKIN_TINT), 1)
    b.inputs["Subsurface Weight"].default_value, b.inputs["Subsurface Scale"].default_value = 0.3, 0.006
    for s in "LR":
        o = bpy.data.objects.get(f"{prefix}{s}_hand")
        if o:
            for sl in o.material_slots:
                sl.material = m
    bpy.context.view_layer.update()
    return new


def head_matrix(rig):
    """Rest space to posed world space, for anything riding on the head."""
    return rig.matrix_world @ rig.pose.bones["head"].matrix @ rig.data.bones["head"].matrix_local.inverted()


def aim_eyes(rig, new, target, limit=26.0):
    """Turn the eyeballs toward a world point. Returns how far below level they look, degrees."""
    H = head_matrix(rig)
    pitch = 0.0
    for s, sx in (("L", 1), ("R", -1)):
        e = new["andx_eye" + s]
        c = Vector(S.to_world(np.array([(sx * S.EX, S.EY, S.EZ)], float))[0])
        want = (H.inverted() @ Vector(target)) - c
        q = Vector((0, -1, 0)).rotation_difference(want)
        q.angle = min(q.angle, math.radians(limit))
        e.rotation_euler = q.to_euler()
        d = q @ Vector((0, -1, 0))
        pitch = math.degrees(math.asin(max(-1.0, min(1.0, -d.z))))
    return pitch


def face_point(rig, x, y, z):
    return head_matrix(rig) @ Vector(S.to_world(np.array([(x, y, z)], float))[0])


def main():
    import shots
    argv = sys.argv[sys.argv.index("--") + 1:]

    def opt(k, d):
        return argv[argv.index(k) + 1] if k in argv else d
    scene = bpy.context.scene
    scene.frame_set(int(opt("--frame", "155")))
    O = bpy.data.objects
    rig = O["and_rig"]
    hec = O["hector_rig"] if "hector_rig" in O else O["hec_rig"]
    # freeze every rig at this frame, so poses can be adjusted without the keys taking over again
    for r in [o for o in O if o.type == "ARMATURE"]:
        keep, mw = {p.name: p.matrix_basis.copy() for p in r.pose.bones}, r.matrix_world.copy()
        r.animation_data_clear()
        r.matrix_world = mw
        for p in r.pose.bones:
            p.matrix_basis = keep[p.name]
    bpy.context.view_layer.update()
    new = install(rig, opt("--bust", ""))
    his_eyes = (hec.matrix_world @ hec.pose.bones["head"].head).lerp(hec.matrix_world @ hec.pose.bones["head"].tail, 0.55)
    aim_eyes(rig, new, his_eyes)
    if "--noreach" not in argv:
        # her face is narrower than the old one, so his hand comes in to meet the cheek
        nx, ny, nz = (float(v) for v in opt("--nudge", "0,0,0").split(","))
        H = head_matrix(rig)
        up = (H.to_3x3() @ Vector((0.1, 0.25, 1.0))).normalized()
        shots.reach({"rig": hec}, "L", face_point(rig, -7.4 + nx, -3.4 + ny, -5.0 + nz), pole_world=Vector((0, 0, -1)),
                    hand_dir=up)
        bpy.context.view_layer.update()
    scene.render.resolution_x, scene.render.resolution_y = (int(v) for v in opt("--res", "960x540").split("x"))
    scene.eevee.taa_render_samples = int(opt("--samples", "24"))
    scene.render.image_settings.file_format = "PNG"
    cam = scene.camera
    if "--cam" in argv:         # an extra camera: direction in her head's space, distance in metres, lens
        x, y, z, dist, lens = (float(v) for v in opt("--cam", "").split(","))
        cam.animation_data_clear()
        cam.data.animation_data_clear()
        at = face_point(rig, 0, -4, -4)
        d = (head_matrix(rig).to_3x3() @ Vector((x, y, z))).normalized()
        cam.matrix_world = Matrix.Translation(at + d * dist) @ (-d).to_track_quat("-Z", "Y").to_matrix().to_4x4()
        cam.data.lens = lens
        cam.data.dof.focus_distance = dist - 0.05
    scene.render.filepath = os.path.join(shots.ROOT, "renders", "redesign", opt("--tag", "shot") + ".png")
    bpy.ops.render.render(write_still=True)
    print("SHOT DONE", flush=True)


if __name__ == "__main__":
    main()
