"""Chryses, priest of Apollo (Iliad 1): an old man with a golden staff bound in Apollo's wool fillets.

Built with the farewell film's cast kit (scripts/cast), in the same cartoon look: Hector's body plan made
thin and old, the nurse's long cloth robe, a grey version of Hector's beard grown long, strand hair. The red
band across the robe answers the red band of his figure on the vase. His hem is dark and wet from the shore.

    from chryses import make_chryses, finish_look
    ch = make_chryses()          # after lib.reset() or in a scene of your own
    finish_look(ch, scene)       # cartoon eyes and skin, surface detail, strand brows

Run directly for a lineup still (front, three-quarter, profile) in renders/iliad/chryses/:
    blender -b --factory-startup -P scripts/iliad/chryses.py -- [--samples N]
"""
import bpy, math, os, sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
CAST = os.path.join(os.path.dirname(HERE), "cast")
sys.path.insert(0, CAST)
import importlib, lib, cast, face, strands, toon, look
for m in (lib, cast, face, strands, toon, look):
    importlib.reload(m)
from lib import *
from cast import adult, finish_character, resample, seat_on, folds, PAL

ROOT = os.path.dirname(os.path.dirname(HERE))
P = "chr_"


def gold_mat(name):
    return principled(name, "#d1a24a", rough=0.28, metal=1.0)


def make_staff(H):
    """Apollo's golden staff: a gold rod with a knob, wool fillets wound below the top and two red woollen
    ribbons hanging from them. Built standing on the ground at the origin; returns (staff, ribbons)."""
    L = H * 1.06
    gold = gold_mat(P + "gold")
    rod = tube(P + "rod", [(0, 0, 0.0), (0, 0, L)], [1, 1], gold)
    rod.data.bevel_depth = 0.012
    knob = blob(P + "knob", (0, 0, L + 0.012), (0.024, 0.024, 0.03), gold, 4)
    wool = principled(P + "wool", "#efe7d6", rough=0.95, sheen=0.6)
    tufts = []
    for k in range(4):              # four soft rolls of white wool wound round the rod
        z = L - 0.07 - 0.045 * k
        tufts.append(blob(P + f"tuft{k}", (0, 0, z), (0.034, 0.034, 0.026), wool, 5,
                          lambda q, k=k: q * (1 + 0.12 * math.sin(7 * math.atan2(q.y, q.x) + k))))
    red = principled(P + "ribbon", "#9a2a22", rough=0.9, sheen=0.4)
    ribbons = []
    for k, (sx, sy, length) in enumerate(((0.03, -0.008, 0.34), (-0.026, 0.012, 0.3))):
        z0 = L - 0.15
        pts = [(sx * 0.7, sy, z0), (sx * 1.3, sy, z0 - length * 0.35), (sx * 1.1, sy, z0 - length * 0.7),
               (sx * 1.5, sy, z0 - length)]
        rb = tube(P + f"rib{k}", pts, [1, 1, 0.9, 0.7], red)
        rb.data.bevel_depth = 0.006
        rb.scale = (1, 0.35, 1)        # flat strips, not cords
        ribbons.append(rb)
    staff = join([rod, knob] + tufts, P + "staff")
    rib = join(ribbons, P + "ribbons")
    rib.parent = staff
    return staff, rib


def robe_follows_legs(robe, rig, H, most=0.55):
    """Below the hips the robe goes part of the way with the legs, so a stride swings it and the legs stay
    inside. Blended smoothly from his left side to his right, so it never parts between them like trousers;
    more toward the hem, none at the hips."""
    hip_z = (rig.matrix_world @ rig.data.bones["L_thigh"].head_local).z
    gl = robe.vertex_groups.get("L_thigh") or robe.vertex_groups.new(name="L_thigh")
    gr = robe.vertex_groups.get("R_thigh") or robe.vertex_groups.new(name="R_thigh")
    mw = robe.matrix_world
    for v in robe.data.vertices:
        p = mw @ v.co
        d = clamp((hip_z - 0.05 - p.z) / (hip_z - 0.05 - H * 0.04))
        s = most * d * d * (3 - 2 * d)
        if s <= 0:
            continue
        for g in v.groups:
            g.weight *= 1 - s
        t = clamp((p.x - rig.matrix_world.translation.x + 0.14) / 0.28)    # 0 his right side, 1 his left
        t = t * t * (3 - 2 * t)
        gl.add([v.index], s * t, "REPLACE")
        gr.add([v.index], s * (1 - t), "REPLACE")


def hide_under_robe(body, H):
    """Thighs, knees and upper shins are never seen under an ankle-length robe: hide them, so a leg that
    swings further than the cloth does cannot show through it."""
    names = {g.index: g.name for g in body.vertex_groups}
    hid = body.vertex_groups.new(name="under_robe")
    keep_below = H * 0.19
    for v in body.data.vertices:
        if not v.groups:
            continue
        top = names[max(v.groups, key=lambda g: g.weight).group]
        if top.endswith(("_thigh", "_hip")) or (top.endswith("_shin") and (body.matrix_world @ v.co).z > keep_below):
            hid.add([v.index], 1.0, "REPLACE")
    m = body.modifiers.new("under_robe", "MASK")
    m.vertex_group, m.invert_vertex_group = "under_robe", True


def make_chryses(x=0.0):
    H, R = 1.72, 0.142
    body, hc = adult(H, R, sh=0.19, hip=0.1, arm_out=0.06,
                     r=dict(pelvis=0.13, chest=0.13, belly=0.12, spine=0.11, neck=0.048, shoulder=0.054,
                            upper=0.046, elbow=0.04, fore=0.04, wrist=0.03, palm=0.032, finger=0.0102,
                            thumb=0.012, thigh=0.08, knee=0.056, calf=0.056, ankle=0.036, toe=0.034))
    mats = {"skin": skin_mat(P + "skin", "#c98d6a", blush="#b0604f"),
            "sandal": principled(P + "sandal", PAL["leather"], rough=0.6)}

    def mat_for(a, b, t):
        if a.endswith("ankle") or b.endswith(("toe", "heel")):
            return "sandal"
        return "skin"
    body.mat_for = mat_for
    # older than Hector: a longer, bonier nose, deeper-set eyes under heavy grey brows, hollow cheeks
    F = Face(R=R, width=0.9, height=1.06, jaw=0.12, chin=0.06, cheek=0.02, brow=0.12, eye=0.18, eye_x=0.34,
             eye_z=0.07, eye_in=0.79, nose=(0.13, 0.22, 0.17), nose_z=-0.14, nose_tip=0.03, mouth_z=-0.46,
             mouth_w=0.2, ear=0.22, skin="#c98d6a", iris="#3a2a1c", lip="#8a4a40", brow_col="#9d978f",
             brow_w=0.048, lid_rest=0.12)
    ch = finish_character("chr", body, mats, F, hc, x=0.0,
                          cuff=dict(down=0.02, up=0.016, thick=0.003, mat=gold_mat(P + "bangle")))
    bod, rig = ch["objs"]["body"], ch["rig"]

    # the robe: an ankle-length linen chiton, sleeveless, with a dark wet band at the hem
    WAIST = H * 0.6
    prof = resample([(0.155, 0.13, H * 0.8), (0.235, 0.16, H * 0.765), (0.235, 0.17, H * 0.7),
                     (0.2, 0.165, H * 0.64), (0.185, 0.16, WAIST), (0.2, 0.18, H * 0.5), (0.215, 0.2, H * 0.35),
                     (0.235, 0.215, H * 0.15), (0.245, 0.225, 0.035)], 0.02)
    robe = garment(P + "robe", prof, seg=80, wobble=folds(12, 0.03), center=(0, -0.005),
                   cut=lambda px, py, pz, a: H * 0.64 < pz < H * 0.77 and abs(math.cos(a)) > 0.86)
    seat_on(robe, bod, lambda co: co.z > H * 0.785 and abs(co.x) < 0.2)
    simulate_cloth(robe, lambda co: (co.z > H * 0.78 and abs(co.y) < 0.05) or abs(co.z - WAIST) < 0.006,
                   [bod], frames=40, bend=0.3, mass=0.25)
    robe.data.materials.append(robe_mat(H))
    # a rolled red mantle crossing from the left shoulder to the right hip, as on the vase: a tilted loop
    # laid just outside the draped robe, found by casting rays in toward the body's axis. Where a ray slips
    # through an arm hole, the robe's outline before draping stands in.
    from mathutils.bvhtree import BVHTree
    def outline(z):
        for (rx0, ry0, z0), (rx1, ry1, z1) in zip(prof, prof[1:]):
            if z1 <= z <= z0:
                t = (z0 - z) / (z0 - z1)
                return rx0 + (rx1 - rx0) * t, ry0 + (ry1 - ry0) * t
        return prof[0][:2]
    bpy.context.view_layer.update()
    tree = BVHTree.FromObject(robe, bpy.context.evaluated_depsgraph_get())
    n, rs = 48, []
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        z = H * 0.655 + 0.11 * c
        rx, ry = outline(z)
        hit = tree.ray_cast(Vector((c, s - 0.005, z)), Vector((-c, -s, 0)), 1.0)[0]
        r = (hit.xy - Vector((0, -0.005))).length if hit else 0.0
        rs.append(r if r > 0.05 else math.hypot(rx * c, ry * s))        # no hit: an arm hole
    # lie across the folds, not into them: the outermost of the neighbours, then smoothed round the loop
    rs = [max(rs[(i + d) % n] for d in range(-3, 4)) for i in range(n)]
    for _ in range(4):
        rs = [(rs[i - 1] + 2 * rs[i] + rs[(i + 1) % n]) / 4 for i in range(n)]
    band = []
    for i, r in enumerate(rs):
        a = 2 * math.pi * i / n
        band.append(((r + 0.012) * math.cos(a), (r + 0.012) * math.sin(a) - 0.005, H * 0.655 + 0.11 * math.cos(a)))
    sash = tube(P + "sash", band, [1] * 48, principled(P + "sashmat", "#8e2420", rough=0.88, sheen=0.35))
    sash.data.bevel_depth = 0.012
    sash.data.splines[0].use_cyclic_u = True
    sash = join([sash], P + "sash")
    belt = tube(P + "belt", [(0.19 * math.cos(a), 0.17 * math.sin(a) - 0.005, WAIST) for a in
                             [2 * math.pi * i / 16 for i in range(17)]], [1] * 17,
                principled(P + "cord", "#5a3b22", rough=0.8))
    belt.data.bevel_depth = 0.007
    belt.data.splines[0].use_cyclic_u = True
    belt = join([belt], P + "belt")
    # the robe follows hips and torso only, swinging as one bell: weighted to the thighs it split between
    # his legs like trousers when he walked
    for ob, bones in ((robe, ["spine", "chest", "pelvis", "L_clav", "R_clav"]),
                      (sash, ["spine", "chest", "pelvis", "L_clav", "R_clav"]),
                      (belt, ["spine", "pelvis"])):
        if ob is robe:
            for m, v in (("SOLIDIFY", 0.004), ("SUBSURF", 2)):
                mod = ob.modifiers.new(m.lower(), m)
                if m == "SOLIDIFY":
                    mod.thickness = v
                else:
                    mod.levels = mod.render_levels = v
        skin_to_rig(ob, rig, only=bones, falloff=2.5)
        ob.parent = rig
        ch["objs"][ob.name] = ob
    robe_follows_legs(robe, rig, H)
    hide_under_robe(bod, H)
    ch["cloth"] = [(robe, lambda co: 1.0 if co.z > WAIST - 0.012 else 0.0, [bod])]

    # grey hair to the nape, thin at the crown; a long grey beard
    hair_m = hair_mat(P + "hair", "#a9a39b")
    hair = hair_cap(P, ch["head"], F, (0, 0, hc), hair_m,
                    lambda px, py, pz: (pz > 0.55 and py > -0.35) or (py > -0.1 and pz > -0.3) or
                    (py > 0.3 and pz > -0.75) or (py > 0.55 and pz > -0.95),
                    offset=0.004, thickness=0.014, curls=0.0)
    beard_m = principled(P + "beardmat", "#b9b3aa", rough=0.6, sheen=0.1)
    beard = hair_cap(P + "b", ch["head"], F, (0, 0, hc), beard_m,
                     lambda px, py, pz: (pz < -0.5 and py < 0.3) or (abs(px) > 0.74 and -0.15 < py < 0.3 and -0.6 < pz < -0.05)
                     or (pz < -0.38 and abs(px) > 0.4 and py < 0.05),
                     offset=0.003, thickness=0.022, curls=0.006, taper=3)
    blocks = []
    for sx in (1, -1):
        for k in range(6):
            u = k / 5
            top = (sx * (0.88 - 0.42 * u), -0.15 - 0.5 * u, -0.25 - 0.35 * u)
            mid = (sx * (0.62 - 0.4 * u), -0.72 - 0.1 * u, -0.85 - 0.1 * u)
            low = (sx * (0.16 - 0.1 * u), -0.62 + 0.05 * u, -1.55 - 0.1 * (1 - u))      # well down the chest
            blocks.append(lock(P + f"bl{sx}{k}", F, (0, 0, hc), [top, mid, low], beard_m, width=0.016,
                               lift=0.024, n=10, taper=(0.6, 1, 0.45)))
    beard = join([beard] + blocks, P + "beard")
    face.add_jaw_keys([beard], F, (0, 0, hc), cheek=True)
    stache = tube(P + "stache", [(-R * 0.34, -R * 0.98, hc - R * 0.42), (0, -R * 1.07, hc - R * 0.33),
                                 (R * 0.34, -R * 0.98, hc - R * 0.42)], [0.014, 0.018, 0.014], beard_m)
    hc_w = (0, 0, hc)
    # combed back and falling straight to the nape: grey with lighter tips, not a white halo or a fleece
    hmat = strands.strand_mat(P + "strandmat", "#6f6a64", "#bdb7ae", sheen=0.12)
    hair_s = strands.grow(P + "hairstrands", hair, hc_w, 14000, 0.06, strands.tangent_flow((0, 1, -1.2)),
                          hmat, radius=0.0006, curl=0.0, gravity=0.9, lift=0.02,
                          clump=0.9, clump_size=0.015, seed=51)
    bmat = strands.strand_mat(P + "beardstrandmat", "#837e77", "#d2ccc3", sheen=0.1)
    beard_s = strands.grow(P + "beardstrands", beard, hc_w, 16000, 0.032, strands.tangent_flow((0, -0.25, -1)),
                           bmat, radius=0.0006, curl=0.0025, curl_turns=1.3, gravity=0.5, lift=0.08,
                           clump=0.95, clump_size=0.018, seed=52)
    stache_s = strands.grow(P + "stachestrands", stache, (0, -R * 0.9, hc - R * 0.38), 2500, 0.022,
                            lambda p, n: Vector((0.9 if p.x > 0 else -0.9, -0.15, -0.6)), bmat, radius=0.0005,
                            gravity=0.3, lift=0.2, clump=0.7, clump_size=0.01, outward=-1.0, seed=53,
                            keep=lambda p: abs(p.x) < R * 0.28)
    strands.follow(beard_s, beard)
    for m, col in ((hair_m, "#7d7872"), (beard_m, "#8c877f")):
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = lin(col)
        b.inputs["Roughness"].default_value = 0.85
        b.inputs["Specular IOR Level"].default_value = 0.15
    for ob in (hair, beard, stache, hair_s, beard_s, stache_s):
        attach(ob, rig, "head")
        ch["objs"][ob.name] = ob

    staff, ribbons = make_staff(H)
    palm = Vector(body.nodes["R_palm"][:3])
    staff.location = palm + Vector((0, -0.005, -H * 0.47))
    bpy.context.view_layer.update()        # attach() keeps the world placement: it must see this one
    attach(staff, rig, "R_hand")
    ch["staff"], ch["ribbons"] = staff, ribbons
    ch["objs"][staff.name], ch["objs"][ribbons.name] = staff, ribbons
    rig.location.x = x
    return ch


def robe_mat(H):
    """Undyed linen, darker and glossier where the sea has soaked the hem."""
    m = principled(P + "robemat", "#e2d6bf", rough=0.85, sheen=0.3)
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N["Principled BSDF"]
    geo = N.new("ShaderNodeNewGeometry")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(geo.outputs["Position"], sep.inputs[0])
    wet = N.new("ShaderNodeMapRange")          # 1 at the hem, 0 above 22 cm, with a soft ragged edge
    wet.inputs["From Min"].default_value, wet.inputs["From Max"].default_value = 0.22, 0.12
    noise = N.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 9.0
    add = N.new("ShaderNodeMath"); add.operation = "ADD"
    k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = 0.06
    L.new(noise.outputs["Fac"], k.inputs[0])
    L.new(sep.outputs[2], add.inputs[0]); L.new(k.outputs[0], add.inputs[1])
    L.new(add.outputs[0], wet.inputs["Value"])
    col = N.new("ShaderNodeMix"); col.data_type = "RGBA"
    col.inputs[6].default_value = lin("#e2d6bf"); col.inputs[7].default_value = lin("#8f8574")
    L.new(wet.outputs[0], col.inputs[0])
    L.new(col.outputs[2], b.inputs["Base Color"])
    rough = N.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = 0.85, 0.45
    L.new(wet.outputs[0], rough.inputs["Value"])
    L.new(rough.outputs[0], b.inputs["Roughness"])
    m["wet_hem"] = True       # world-space height: valid while he stands on z = 0
    return m


def finish_look(ch, scene):
    """The farewell film's finishing passes, for him: cartoon eyes, mouth and skin, surface detail, brows."""
    toon.eyes(ch, P)
    toon.mouth(P)
    toon.skin(P, sat=1.05, rim=0.4)
    look.enrich_materials([o for o in ch["objs"].values() if o.name != P + "robe"])
    bpy.context.view_layer.update()
    head = ch["head"]["head"]
    hcw = sum((head.matrix_world @ Vector(b) for b in head.bound_box), Vector()) / 8
    F = ch["F"]
    # new shape keys start at 1 in this Blender, which leaves the jaw open: every face key to 0
    for ob in bpy.data.objects:
        if ob.parent == ch["rig"] and ob.type == "MESH" and ob.data.shape_keys:
            for kb in ob.data.shape_keys.key_blocks[1:]:
                kb.value = 0.0
    bmat = strands.strand_mat(P + "browstrand", F.brow_col, "#cfc9c0", sheen=0.05)
    for s, sx in (("L", 1), ("R", -1)):
        brow = ch["head"]["brow" + s]
        ob = strands.grow(P + f"brow{s}strands", brow, hcw, 1400, 0.009, strands.tangent_flow((sx, 0, 0.1)), bmat,
                          radius=0.00035, gravity=0.3, lift=0.15, clump=0.5, clump_size=0.004, length_jitter=0.5,
                          outward=0.0, seed=60 + sx)
        strands.follow(ob, brow)
        attach(ob, ch["rig"], "head")
        ob.visible_shadow = False          # fine strands cast no shadow (the farewell film's lesson)
    cast._matte(ch["head"]["browL"], F.brow_col)
    for k in ("hairstrands", "beardstrands", "stachestrands"):
        o = bpy.data.objects.get(P + k)
        if o:
            o.visible_shadow = False


# ---------------------------------------------------------------- lineup
def lineup(samples=32):
    scene = reset()
    ch = make_chryses()
    finish_look(ch, scene)
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = lin("#4a4440")
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    scene.world = world
    blob("floor", (0, 0, -1.0), (8, 8, 1.0), principled("floor", "#8d8379", rough=0.9), 3, subsurf=0)
    for name, loc, power, size, col in (("key", (-2.5, -3.0, 3.0), 900, 2.0, (1, 0.85, 0.7)),
                                        ("fill", (3.0, -2.0, 1.5), 250, 3.0, (0.7, 0.8, 1)),
                                        ("rim", (1.0, 3.0, 2.6), 600, 1.5, (1, 0.9, 0.8))):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = power, size, col
        ob = link(bpy.data.objects.new(name, ld))
        ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 1)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cd = bpy.data.cameras.new("cam"); cd.lens = 60
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = samples
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.resolution_x, scene.render.resolution_y = 720, 960
    out = os.path.join(ROOT, "renders", "iliad", "chryses")
    os.makedirs(out, exist_ok=True)
    for tag, ang, dist, z, aim in (("front", 0, 4.6, 1.1, 0.95), ("three", 35, 4.6, 1.1, 0.95),
                                   ("profile", 90, 4.6, 1.1, 0.95), ("face", 25, 1.3, 1.55, 1.5)):
        a = math.radians(ang)
        cam.location = (dist * math.sin(a), -dist * math.cos(a), z)
        cam.rotation_euler = (Vector((0, 0, aim)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(out, tag + ".png")
        bpy.ops.render.render(write_still=True)
    return ch


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    lineup(int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 32)
