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
import sculpt_hand
import sculpt_tunic



def _bone_attach(o, rig, bone):
    b = rig.data.bones[bone]
    basis = o.matrix_basis.copy()
    o.parent, o.parent_type, o.parent_bone = rig, "BONE", bone
    o.matrix_parent_inverse = (b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted()
    o.matrix_basis = basis


# heights (sculpt units) where the head gives way to the neck, and the neck to the body
JOINS = {"andx_": (-13.0, -7.5, -22.5, -15.0), "hecx_": (-14.0, -8.5, -19.5, -12.5), "astx_": (-11.0, -7.8, -12.5, -9.5)}


def _skin(o, rig, names, pre="andx_", head=True, damp=None):
    """Head above the jaw, neck, then the nearest bones below, blended so nothing creases. head=False: body only.
    damp: {part of a bone's name: how much of its pull to keep}."""
    bones = rig.data.bones
    me = o.data
    co = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    M = np.array(o.matrix_world)
    W = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    P = S.from_world(W, S.AT[pre])
    D = []
    for b in names:
        a, c = np.array(bones[b].head_local), np.array(bones[b].tail_local)
        t = np.clip(((W - a) @ (c - a)) / ((c - a) @ (c - a)), 0, 1)
        D.append(np.linalg.norm(W - a - t[:, None] * (c - a), axis=1))
    D = np.array(D).T
    inv = 1 / np.maximum(D, 1e-4) ** 4
    if pre != "astx_" and head:     # an arm moves only itself: not the side of the chest it hangs beside
        far = {"andx_": (0.09, 0.055), "hecx_": (0.115, 0.08)}[pre]
        for i, b in enumerate(names):
            if "arm" in b:
                inv[:, i] *= S.sstep(*far, D[:, i])
    if pre == "astx_":              # his arms lie against his sides at rest, so distance cannot tell them apart
        on = sculpt_tunic.arm_share(P)
        for i, b in enumerate(names):
            inv[:, i] *= np.maximum(on if "arm" in b or "hand" in b else 1 - on, 1e-6)
    for part, v in (damp or {}).items():
        inv *= np.array([v if part in b else 1.0 for b in names])
    if len(names) > 3:              # the three nearest, each fading out before a fourth takes its place (no creases)
        inv = np.maximum(inv - np.sort(inv, 1)[:, -4][:, None], 0)
    low = inv / inv.sum(1, keepdims=True)
    h0, h1, n0, n1 = JOINS[pre]
    h = S.sstep(h0, h1, P[:, 2] - 0.45 * np.clip(P[:, 1], -8, 8)) * head
    k = S.sstep(n0, n1, P[:, 2]) * (1 - h) * head
    if pre == "astx_":              # his shoulders come up nearly to his chin: only the middle is neck
        k = k * S.sstep(6.5, 4.5, np.abs(P[:, 0]))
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


def calm_hem(ob, grid=(144, 88), turns=260):
    """The veil's corners bunched into curls as it was draped, and its hem looked torn. Ease them out: the further a
    point is from the crown the more it is smoothed, the edges only along themselves so they stay edges."""
    n, k = grid
    if len(ob.data.vertices) != n * k:
        return
    P = np.empty(n * k * 3, np.float32)
    ob.data.vertices.foreach_get("co", P)
    P = P.reshape(n, k, 3).astype(float)
    a, b = np.meshgrid(np.linspace(-72, 72, n), np.linspace(0, 88, k), indexing="ij")
    far = np.hypot(np.maximum(np.abs(a) - 8, 0), np.maximum(b - 13, 0))
    w = (S.sstep(38, 72, far) * 0.5)[..., None]
    for _ in range(turns):
        # past its end each line of cloth goes on much as it was going, or it would shrink back from the hem (but not
        # quite as it was going: the corners stayed sharp as thorns)
        g = 0.93
        I = np.concatenate([P[:1] + g * (P[:1] - P[1:2]), P, P[-1:] + g * (P[-1:] - P[-2:-1])], 0)
        J = np.concatenate([P[:, :1] + g * (P[:, :1] - P[:, 1:2]), P, P[:, -1:] + g * (P[:, -1:] - P[:, -2:-1])], 1)
        P = P + w * ((I[:-2] + I[2:] + J[:, :-2] + J[:, 2:]) / 4 - P)
    ob.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
    ob.data.update()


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
    for name, o in new.items():
        if name.startswith("andx_bust"):
            _skin(o, rig, ["pelvis", "spine", "chest"] + ARMS)
        elif name.startswith("andx_veil"):
            calm_hem(o)
            _skin(o, rig, ["spine", "chest", "L_clav", "R_clav"])
            ease = o.modifiers.new("ease", "CORRECTIVE_SMOOTH")     # or it breaks across her nape when she looks up
            ease.factor, ease.iterations, ease.use_pin_boundary = 0.5, 24, False
            o.modifiers.move(len(o.modifiers) - 1, 1)
        elif name.startswith("andx_chiton"):
            # the bones of the body under it, and the legs, but not the arms: a raised arm lifted the dress's side
            # off her like a blade
            _skin(o, rig, ["pelvis", "spine", "chest", "L_clav", "R_clav", "L_thigh", "R_thigh", "L_shin", "R_shin"],
                  damp={"clav": 0.3})
        elif name.startswith("andx_pin"):
            _bone_attach(o, rig, "chest")
        else:
            _bone_attach(o, rig, "head")
    sculpt_hand.replace(rig, prefix, "andx_", "woman")
    bpy.context.view_layer.update()
    return new


def _append(path, pre):
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith(pre)]
    new = {o.name: o for o in dst.objects if o}
    for o in new.values():
        bpy.context.scene.collection.objects.link(o)
    import sculpt_dress
    sculpt_dress.no_fine_shadows(new.values())
    return new


def _keep_part(body, group, inside):
    """Show only the part of the old body where inside(rest point)."""
    vg = body.vertex_groups.new(name=group)
    vg.add([v.index for v in body.data.vertices if inside(v.co)], 1.0, "REPLACE")
    mk = body.modifiers.new(group, "MASK")
    mk.vertex_group = group


ARMS = [f"{s}_{b}" for s in "LR" for b in ("clav", "upperarm", "forearm")]


def _tuck(o):
    """Draw the skin that is always under the cuirass 1.5 cm inward: bending, it came through beside the collar."""
    keys = o.data.shape_keys.key_blocks if o.data.shape_keys else []
    X = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", X)
    P = S.from_world(X.reshape(-1, 3), S.AT["hecx_"])
    neck = np.linalg.norm((P - (0, -0.3, -15.6)) / (8.3, 9.0, 7.9), axis=1)
    k = S.sstep(1.02, 1.16, neck) * S.sstep(15.5, 13.5, np.abs(P[:, 0])) * (P[:, 2] < -17)
    mid = np.stack([P[:, 0] * 0.5, np.full(len(P), 3.4), np.minimum(P[:, 2], -30.0)], 1)
    d = mid - P
    d *= (1.5 * k / np.maximum(np.linalg.norm(d, axis=1), 1e-6))[:, None] * S.AT["hecx_"][2] / 100
    for data in [o.data.vertices] + [kb.data for kb in keys]:
        data.foreach_get("co", X)
        data.foreach_set("co", (X.reshape(-1, 3) + d).reshape(-1).astype(np.float32))
    o.data.update()


def install_hector(c, path):
    """Hector's sculpt on his old rig. His hands, bracers, skirt, cloak, helmet and arms are kept, and his old legs."""
    ch, O = c["hector"], bpy.data.objects
    rig = ch["rig"]
    keep = ("_hand", "hec_skirt", "hec_pteryges", "hec_cloak", "hec_helm", "hec_plume", "hec_shield", "hec_spear")
    for o in list(O):
        if o.name.startswith("hec_") and o.type != "ARMATURE" and not any(k in o.name for k in keep):
            o.hide_render = True
    body = O["hec_body"]
    # the cloak and skirt still fall on the old body, a little fuller to match the new bronze; it is never seen
    col = body.copy()
    col.data = body.data.copy()
    bpy.context.scene.collection.objects.link(col)
    col.name, col.hide_render = "hec_collide", True
    d = col.modifiers.new("fuller", "DISPLACE")
    d.strength, d.mid_level = 0.022, 0.0
    # the skirt rides on his hips and thighs: simulated, it slipped in between them
    ch["cloth"] = [(g, pin, [col]) for g, pin, _ in ch["cloth"] if g.name != "hec_skirt"]
    _keep_part(body, "legs", lambda p: p.z < 1.0 and abs(p.x) < 0.21)
    body.hide_render = False
    new = _append(path, "hecx_")
    for name, o in new.items():
        if name.startswith("hecx_bust"):
            _tuck(o)
            _skin(o, rig, ["pelvis", "spine", "chest"] + ARMS, "hecx_")
        elif name.startswith("hecx_cuirass"):
            _skin(o, rig, ["pelvis", "spine", "chest"], "hecx_", head=False)
        elif name.startswith("hecx_straps"):
            _skin(o, rig, ["chest", "L_clav", "R_clav", "L_upperarm", "R_upperarm"], "hecx_", head=False)
        elif name.startswith("hecx_bracer"):
            # opened a little toward the hand, so a bent wrist does not come through it
            a, w = (np.array(rig.data.bones[f"{name[-1]}_{q}"].head_local) for q in ("forearm", "hand"))
            X = np.empty(len(o.data.vertices) * 3, np.float32)
            o.data.vertices.foreach_get("co", X)
            X = X.reshape(-1, 3)
            t = (X - a) @ (w - a) / ((w - a) @ (w - a))
            r = X - a - t[:, None] * (w - a)
            X = X + r * (0.04 + 0.1 * S.sstep(0.75, 1.0, t))[:, None]
            # and ending well short of it: at full length it swallowed the wrist
            X = X - (t - 0.41)[:, None] * 0.24 * (w - a)
            o.data.vertices.foreach_set("co", X.reshape(-1).astype(np.float32))
            _bone_attach(o, rig, name[-1] + "_forearm")
        else:
            _bone_attach(o, rig, "head")
    # the old helmet was made for the cartoon's head, a third too big for this one (sculpt_helmet.py makes the new)
    for o in ch["helmet"]:
        o.hide_render = True
    ch["helmet"] = list(_append(os.path.join(os.path.dirname(path), "hector_helmet.blend"), "hecx_").values())
    for o in ch["helmet"]:
        _bone_attach(o, rig, "head")
    sculpt_hand.replace(rig, "hec_", "hecx_", "man")
    bpy.context.view_layer.update()
    ch["helmet_rest"] = {o.name: o.matrix_basis.copy() for o in ch["helmet"]}
    return new


def install_baby(c, path):
    ch, O = c["astyanax"], bpy.data.objects
    rig = ch["rig"]
    for o in list(O):
        if o.name.startswith("ast_") and o.type != "ARMATURE" and not any(k in o.name for k in ("_hand", "ast_tunic")):
            o.hide_render = True
    new = _append(path, "astx_")
    for name, o in new.items():
        if name.startswith("astx_bust"):
            _skin(o, rig, ["pelvis", "spine", "chest"] + ARMS + [f"{s}_{b}" for s in "LR" for b in ("thigh", "shin", "foot")],
                  "astx_")
        else:
            _bone_attach(o, rig, "head")
    # a loose gown, live: in the fitted tunic every joint showed, and he looked like a jointed doll
    import sculpt_dress
    O["ast_tunic"].hide_render = True
    linen = sculpt_dress.cloth_material("astx_linen", "#d9cbb0", "#b8a688", [(1.0, 1.7, "#8c3b2e"), (2.2, 2.5, "#8c3b2e")],
                                        rough=0.85, through=0.12)
    new["astx_gown"] = g = sculpt_tunic.gown(rig, linen)
    col = sculpt_tunic.dummy()
    _skin(col, rig, ["pelvis", "spine", "chest"] + ARMS + [f"{s}_{b}" for s in "LR" for b in ("thigh", "shin", "foot")], "astx_")
    # his mother's arm, for the skirt to fall over
    hers = c["andromache"]["rig"]
    rods = []
    for b, r in (("L_forearm", 0.036), ("L_upperarm", 0.046)):
        bone = hers.data.bones[b]
        bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=r, depth=bone.length)
        o = bpy.context.object
        o.name, o.hide_render = "astx_rod_" + b, True
        o.matrix_world = bone.matrix_local @ Matrix.Translation((0, bone.length / 2, 0)) @ Matrix.Rotation(math.pi / 2, 4, "X")
        _bone_attach(o, hers, b)
        rods.append(o)
    ch["cloth"] = [(g, lambda co: 0.0, [col] + rods)]
    ch["cloth_kw"] = dict(mass=0.12, bend=0.06, tension=9.0, thickness=0.005, quality=6, hits=2, alone=True)
    for k in ("hector", "andromache"):               # and nobody else's cloth feels him
        c[k]["cloth_kw"] = dict(alone=True)
    sculpt_hand.replace(rig, "ast_", "astx_", "baby")
    bpy.context.view_layer.update()
    return new


def head_matrix(rig):
    """Rest space to posed world space, for anything riding on the head."""
    return rig.matrix_world @ rig.pose.bones["head"].matrix @ rig.data.bones["head"].matrix_local.inverted()


def aim_eyes(rig, new, target, limit=26.0, pre="andx_"):
    """Turn the eyeballs toward a world point. Returns how far below level they look, degrees."""
    H = head_matrix(rig)
    pitch = 0.0
    ex, ey, ez = S.SOCKET.get(pre, (S.EX, S.EY, S.EZ))
    for s, sx in (("L", 1), ("R", -1)):
        e = new[pre + "eye" + s]
        c = Vector(S.to_world(np.array([(sx * ex, ey, ez)], float), S.AT[pre])[0])
        want = (H.inverted() @ Vector(target)) - c
        q = Vector((0, -1, 0)).rotation_difference(want)
        q.angle = min(q.angle, math.radians(limit))
        e.rotation_euler = q.to_euler()
        d = q @ Vector((0, -1, 0))
        pitch = math.degrees(math.asin(max(-1.0, min(1.0, -d.z))))
    return pitch


def face_point(rig, x, y, z, pre="andx_"):
    return head_matrix(rig) @ Vector(S.to_world(np.array([(x, y, z)], float), S.AT[pre])[0])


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
