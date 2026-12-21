"""The cast: Hector, Andromache, the nurse and Astyanax, each a rigged stylised 3D character.

Import and call build_cast() from a scene script, or run directly for a lineup render:
    blender -b --factory-startup -P scripts/cast/cast.py -- [--turn] [--samples N]
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, lib, face, hand, strands
importlib.reload(lib)
importlib.reload(face)
importlib.reload(hand)
importlib.reload(strands)
from lib import *

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ---------------------------------------------------------------- skeletons
def adult(H, R, sh=0.19, hip=0.1, r=None, arm_out=0.06):
    """Node graph for a standing adult of height H with head radius R, in a relaxed A-pose."""
    r = dict(dict(pelvis=0.13, spine=0.11, belly=0.12, chest=0.13, neck=0.045, shoulder=0.052, upper=0.045,
                  elbow=0.036, fore=0.033, wrist=0.027, palm=0.03, finger=0.0095, thumb=0.011,
                  hip=0.08, thigh=0.075, knee=0.052, calf=0.055, ankle=0.036, heel=0.034, toe=0.032), **(r or {}))
    head_c = H - 1.06 * R
    neck_top = head_c - 0.45 * R          # well inside the head, so no seam shows under the chin
    z = lambda f: f * H
    n = {
        "pelvis": (0, 0.0, z(0.52), r["pelvis"]),
        "belly": (0, -0.01, z(0.60), r["belly"]),
        "spine": (0, 0.0, z(0.66), r["spine"]),
        "chest": (0, -0.005, z(0.73), r["chest"]),
        "neck": (0, 0.01, z(0.79), r["neck"] * 1.45),
        "neck_top": (0, 0.012, neck_top, r["neck"] * 1.2),
        "L_clav": (sh * 0.55, 0.005, z(0.775), r["chest"] * 0.75),
        "L_shoulder": (sh, 0.01, z(0.765), r["shoulder"]),
        "L_upper": (sh + arm_out * 0.4, 0.015, z(0.70), r["upper"]),
        "L_elbow": (sh + arm_out * 0.8, 0.02, z(0.625), r["elbow"]),
        "L_fore": (sh + arm_out * 1.05, 0.01, z(0.565), r["fore"]),
        "L_wrist": (sh + arm_out * 1.3, 0.0, z(0.495), r["wrist"]),
        "L_palm": (sh + arm_out * 1.38, -0.004, z(0.465), r["palm"]),
        "L_hip": (hip, 0.0, z(0.50), r["hip"]),
        "L_thigh": (hip + 0.005, -0.008, z(0.40), r["thigh"]),
        "L_knee": (hip + 0.01, -0.015, z(0.28), r["knee"]),
        "L_calf": (hip + 0.01, 0.012, z(0.19), r["calf"]),
        "L_ankle": (hip + 0.012, 0.02, z(0.05), r["ankle"]),
        "L_heel": (hip + 0.012, 0.035, z(0.025), r["heel"]),
        "L_toe": (hip + 0.02, -0.11, z(0.02), r["toe"]),
    }
    # the arm ends at the wrist; the hands are their own meshes (hand.py), and the palm node only places the rig
    e = [("pelvis", "belly"), ("belly", "spine"), ("spine", "chest"), ("chest", "neck"), ("neck", "neck_top"),
         ("chest", "L_clav"), ("L_clav", "L_shoulder"), ("L_shoulder", "L_upper"), ("L_upper", "L_elbow"),
         ("L_elbow", "L_fore"), ("L_fore", "L_wrist"),
         ("pelvis", "L_hip"), ("L_hip", "L_thigh"), ("L_thigh", "L_knee"), ("L_knee", "L_calf"),
         ("L_calf", "L_ankle"), ("L_ankle", "L_heel"), ("L_ankle", "L_toe")]
    body = Body(n, e).mirror()
    body.H = H
    torso_lo, torso_hi = z(0.47), z(0.79)
    limb_x = sh * 0.8

    def shape(co):
        # oval torso: flatter front to back, shoulders squared, the chest a little forward
        if torso_lo < co.z < torso_hi + 0.03 and abs(co.x) < limb_x:
            k = smooth((co.z - torso_lo) / 0.06) * smooth((torso_hi + 0.03 - co.z) / 0.06)
            co.y *= 1 - 0.24 * k
            chest = math.exp(-((co.z - z(0.72)) / (0.07 * H)) ** 2)
            if co.y < 0:
                co.y -= 0.012 * chest * k * (H / 1.7)
        # limbs a little oval too, and calves fuller at the back
        if co.z < z(0.26) and co.y > 0.0:
            co.y *= 1 + 0.15 * math.exp(-((co.z - z(0.19)) / (0.05 * H)) ** 2)
        return co
    body.shape = shape
    return body, head_c


def bones_for(nodes, head_c, R):
    b = [("pelvis", "pelvis", "spine", None), ("spine", "spine", "chest", "pelvis"),
         ("chest", "chest", "neck", "spine"), ("neck", "neck", "neck_top", "chest"),
         ("head", "neck_top", (0, 0, head_c + 1.1 * R), "neck")]
    for s in "LR":
        b += [(f"{s}_clav", "chest", f"{s}_shoulder", "chest"),
              (f"{s}_upperarm", f"{s}_shoulder", f"{s}_elbow", f"{s}_clav"),
              (f"{s}_forearm", f"{s}_elbow", f"{s}_wrist", f"{s}_upperarm"),
              (f"{s}_hand", f"{s}_wrist", f"{s}_palm", f"{s}_forearm"),
              (f"{s}_thigh", f"{s}_hip", f"{s}_knee", "pelvis"),
              (f"{s}_shin", f"{s}_knee", f"{s}_ankle", f"{s}_thigh"),
              (f"{s}_foot", f"{s}_ankle", f"{s}_toe", f"{s}_shin")]
    return b


def finish_character(name, body, mats, F, head_c, extra=(), x=0.0, hand_len=None, cuff=None):
    """Build the head, rig everything, attach head parts, move into place. Returns a dict.
    hand_len: wrist to middle fingertip, metres (default 0.105 of the height). cuff: wrist band (hand._cuff)."""
    rig = build_rig(name, body.nodes, bones_for(body.nodes, head_c, F.R))
    bmesh_body = body.build(name + "_body", body.mat_for, mats)
    skin_to_rig(bmesh_body, rig)
    hand_axes, hand_obs = hand.build_hands(name + "_", rig, body.nodes, mats["skin"], hand_len or 0.105 * body.H,
                                           skin_hex=F.skin, cuff=cuff)
    head = build_head(name + "_", F, mats, center=(0, 0, head_c))
    face.rig_face(name + "_", F, head, (0, 0, head_c))
    for s in "LR":
        set_lids(head, s)
    objs = {"body": bmesh_body, **{k: v for k, v in head.items() if k != "head_bm"}}
    for k, ob in objs.items():
        if k == "body":
            ob.parent = rig
        else:
            attach(ob, rig, "head")
    for ob, bones in extra:
        if bones == "head":
            attach(ob, rig, "head")
        else:
            skin_to_rig(ob, rig, only=bones, falloff=2.5)
            ob.parent = rig
        objs[ob.name] = ob
    for ob in hand_obs:
        objs[ob.name] = ob
    # the caller attaches hair, helmets and props at the origin, then moves the rig to x
    return {"rig": rig, "objs": objs, "head": head, "F": F, "head_c": head_c, "hand_axes": hand_axes}


# ---------------------------------------------------------------- palette
PAL = dict(
    skin_h="#c98a63", skin_a="#e3a986", skin_n="#b97a58", skin_b="#efb898",
    bronze="#b07a3a", crimson="#8e1f24", leather="#5b3520", plume="#a3191f",
    indigo="#23365c", gold="#c9963a", veil="#d9c9a8", hair_a="#22160f",
    olive="#6b6a3e", ochre="#b8843e", linen="#e8dcc2", hair_n="#8d8378", hair_b="#9a6a3a", hair_h="#33221a",
)


def gold_border(mat_name, base, band, z0, z1):
    """A dress material with a gold border band between world heights z0 and z1 (local to the rig)."""
    m = principled(mat_name, base, rough=0.75, sheen=0.6)
    nt = m.node_tree
    if "border" in nt.nodes:
        return m
    N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    sep.name = "border"
    L.new(tc.outputs["Object"], sep.inputs[0])
    lo = N.new("ShaderNodeMath"); lo.operation = "GREATER_THAN"; lo.inputs[1].default_value = z0
    hi = N.new("ShaderNodeMath"); hi.operation = "LESS_THAN"; hi.inputs[1].default_value = z1
    L.new(sep.outputs[2], lo.inputs[0]); L.new(sep.outputs[2], hi.inputs[0])
    both = N.new("ShaderNodeMath"); both.operation = "MULTIPLY"
    L.new(lo.outputs[0], both.inputs[0]); L.new(hi.outputs[0], both.inputs[1])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs[6].default_value = lin(base); mix.inputs[7].default_value = lin(band)
    L.new(both.outputs[0], mix.inputs[0])
    b = N["Principled BSDF"]
    L.new(mix.outputs[2], b.inputs["Base Color"])
    rmix = N.new("ShaderNodeMapRange")
    rmix.inputs["To Min"].default_value, rmix.inputs["To Max"].default_value = 0.75, 0.35
    L.new(both.outputs[0], rmix.inputs["Value"])
    L.new(rmix.outputs[0], b.inputs["Roughness"])
    return m


def resample(prof, step):
    """Insert rings so that consecutive (rx, ry, z) rings are at most `step` apart in z."""
    out = [prof[0]]
    for a, b in zip(prof, prof[1:]):
        n = max(1, int(abs(a[2] - b[2]) / step + 0.5))
        for i in range(1, n + 1):
            f = smooth(i / n) * 0.3 + (i / n) * 0.7
            out.append(tuple(a[k] + (b[k] - a[k]) * f for k in range(3)))
    return out


def seat_on(ob, target, select, gap=0.006):
    """Move vertices chosen by select(co) up until they rest on target's surface (ray from above)."""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    tree = BVHTree.FromObject(target, dg)
    for v in ob.data.vertices:
        if select(v.co):
            loc, *_ = tree.ray_cast(Vector((v.co.x, v.co.y, v.co.z + 0.5)), Vector((0, 0, -1)))
            if loc is not None and loc.z + gap > v.co.z:
                v.co.z = loc.z + gap


def bronze_mat():
    """Polished bronze with a little hammered unevenness and darker patina in the hollows."""
    m = bpy.data.materials.get("bronze")
    if m:
        return m
    m = principled("bronze", "#a07a48", rough=0.34, metal=1.0)
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 60
    noise.inputs["Detail"].default_value = 6
    rr = N.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = 0.3, 0.52
    L.new(noise.outputs["Fac"], rr.inputs["Value"])
    L.new(rr.outputs[0], b.inputs["Roughness"])
    ao = N.new("ShaderNodeAmbientOcclusion")
    ao.inputs["Distance"].default_value = 0.05
    mix = N.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = lin("#3a2c1c")
    mix.inputs[7].default_value = lin("#a07a48")
    L.new(ao.outputs["AO"], mix.inputs[0])
    L.new(mix.outputs[2], b.inputs["Base Color"])
    bump = N.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    L.new(noise.outputs["Fac"], bump.inputs["Height"])
    L.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def pteryges(name, z0, rows, count, mat):
    """Rows of hanging leather strips: rows = [(radius, angle_offset_in_strips, length)]."""
    bm = bmesh.new()
    for r0, off, ln in rows:
        w = 2 * math.pi * r0 / count * 0.86
        for k in range(count):
            a = 2 * math.pi * (k + off) / count
            c, s = math.cos(a), math.sin(a)
            vs = []
            for j in range(5):
                z = z0 - ln * j / 4
                r = r0 + (z0 - z) * 0.32
                row = []
                for side in (-1, 1):
                    t = side * w / 2 / r
                    row.append(bm.verts.new((r * 0.86 * math.cos(a + t) * 1.0, r * 0.8 * math.sin(a + t), z)))
                vs.append(row)
            for A, B in zip(vs, vs[1:]):
                bm.faces.new((A[0], A[1], B[1], B[0]))
    ob = mesh_from_bm(name, bm, mat, subsurf=1)
    sol = ob.modifiers.new("solidify", "SOLIDIFY")
    sol.thickness = 0.006
    ob.modifiers.move(1, 0)
    return ob


def folds(n, amt):
    return lambda a, z: 1 + amt * math.sin(n * a) + amt * 0.4 * math.sin(n * 2.3 * a + 1.3)


# ---------------------------------------------------------------- characters
def make_andromache(x=0.0):
    H, R = 1.66, 0.138
    body, hc = adult(H, R, sh=0.165, hip=0.085,
                     r=dict(pelvis=0.12, chest=0.118, belly=0.105, spine=0.098, shoulder=0.046, upper=0.042,
                            elbow=0.031, fore=0.034, wrist=0.025, palm=0.026, finger=0.0082, thumb=0.0095,
                            thigh=0.07, knee=0.046, calf=0.048, ankle=0.03))
    mats = {"skin": skin_mat("and_skin", PAL["skin_a"], blush="#e08a80"),
            "dress": gold_border("and_dress", PAL["indigo"], PAL["gold"], 0.86, 0.9),
            "sandal": principled("and_sandal", PAL["leather"], rough=0.6)}
    arms = ("L_shoulder", "L_upper", "L_elbow", "L_fore", "L_wrist", "L_palm", "R_shoulder", "R_upper",
            "R_elbow", "R_fore", "R_wrist", "R_palm")

    def mat_for(a, b, t):
        # the simulated chiton covers the torso, so the body is skin apart from the sandals
        if b in ("L_toe", "R_toe", "L_heel", "R_heel") or a.endswith("ankle"):
            return "sandal"
        return "skin"
    body.mat_for = mat_for
    F = Face(R=R, width=0.88, jaw=0.32, chin=0.04, cheek=0.08, brow=0.03, eye=0.25, eye_x=0.335, eye_z=0.06,
             nose=(0.085, 0.12, 0.11), nose_z=-0.17, mouth_z=-0.47, mouth_w=0.2, ear=0.19,
             skin=PAL["skin_a"], iris="#5a3a1e", lip="#b5524f", brow_col="#24170f", brow_w=0.032,
             lashes=True, lower_lip=0.05, eye_in=0.75)
    WAIST = H * 0.635
    belt = tube("and_belt", [(0.136 * math.cos(a), 0.114 * math.sin(a), WAIST) for a in
                             [2 * math.pi * i / 16 for i in range(17)]], [1] * 17,
                principled("gold", PAL["gold"], rough=0.25, metal=1.0))
    belt.data.bevel_depth = 0.007
    belt.data.splines[0].use_cyclic_u = True
    belt = join([belt], "and_belt")
    hair_m = hair_mat("and_hair", PAL["hair_a"])
    veil_m = principled("and_veil", PAL["veil"], rough=0.8, sheen=0.8, sss=0.15)
    ch = finish_character("and", body, mats, F, hc, x=x, extra=[(belt, ["spine", "pelvis"])],
                          cuff=dict(down=0.018, up=0.016, thick=0.0025,
                                    mat=principled("and_cuff", PAL["gold"], rough=0.25, metal=1.0)))
    # the chiton: a tube of cloth hung from brooches on the shoulders, belted, with arm holes,
    # dropped onto the body by cloth simulation
    # the top ring is a lens pinned at the two shoulder brooches; its front and back edges bow out
    # so the slack falls into a draped neckline
    # below the girdle the skirt is cut close front to back and widens only toward the hem: cut as deep as
    # it was wide (0.17 m at the hips over a 0.12 m body), it stood out from the belly and read as pregnant
    # and above it the bodice narrows front to back toward the girdle, so its fullest part is at the bust
    # (as deep just above the girdle as at the chest, it bloused into a round mass sitting on the belt)
    prof = resample([(0.145, 0.17, H * 0.79), (0.205, 0.16, H * 0.745), (0.19, 0.14, H * 0.69),
                     (0.16, 0.122, H * 0.655), (0.133, 0.108, WAIST), (0.148, 0.115, H * 0.6),
                     (0.175, 0.135, H * 0.5), (0.21, 0.17, H * 0.33), (0.24, 0.215, H * 0.15),
                     (0.25, 0.235, 0.01)], 0.022)
    chiton = garment("and_chiton", prof, seg=80, wobble=folds(12, 0.03),
                     cut=lambda px, py, pz, a: H * 0.655 < pz < H * 0.762 and abs(math.cos(a)) > 0.86)
    seat_on(chiton, ch["objs"]["body"], lambda co: co.z > H * 0.785 and abs(co.x) < 0.19)
    simulate_cloth(chiton, lambda co: (co.z > H * 0.78 and abs(co.y) < 0.045) or abs(co.z - WAIST) < 0.006,
                   [ch["objs"]["body"]], frames=40, bend=0.25, mass=0.2)
    chiton.data.materials.append(gold_border("and_chitonmat", PAL["indigo"], PAL["gold"], 0.02, 0.05))
    # the upper back is always under the veil: leave it out, or it pushes through the veil's folds when she moves
    hid = chiton.vertex_groups.new(name="under_veil")
    hid.add([v.index for v in chiton.data.vertices if v.co.y > 0.04 and WAIST + 0.04 < v.co.z < H * 0.8], 1.0,
            "REPLACE")
    mask = chiton.modifiers.new("under_veil", "MASK")
    mask.vertex_group, mask.invert_vertex_group = "under_veil", True
    chiton.modifiers.move(len(chiton.modifiers) - 1, 0)
    sol = chiton.modifiers.new("solidify", "SOLIDIFY"); sol.thickness = 0.004
    ss = chiton.modifiers.new("subsurf", "SUBSURF"); ss.levels = ss.render_levels = 2
    skin_to_rig(chiton, ch["rig"], only=["spine", "chest", "pelvis", "L_thigh", "R_thigh", "L_clav", "R_clav"],
                falloff=2.5)
    chiton.parent = ch["rig"]
    # the bodice follows the body (free, it billows out through the veil); only the skirt below the girdle swings
    ch["cloth"] = [(chiton, lambda co: 1.0 if co.z > WAIST - 0.012 else 0.0, [ch["objs"]["body"]])]
    hair = hair_cap("and_", ch["head"], F, (0, 0, hc), hair_m,
                    lambda px, py, pz: pz > 0.55 or (py > -0.45 and pz > 0.2) or (py > -0.1 and pz > -0.3)
                    or (py > 0.3 and pz > -0.7),
                    offset=0.003, thickness=0.012)
    locks = []
    for sx in (1, -1):
        for k in range(8):
            u = k / 7
            start = (sx * 0.04, -0.66 + 0.9 * u, 0.75 + 0.25 * u)
            side = (sx * 0.97, -0.3 + 0.5 * u, 0.16 - 0.16 * u)
            back = (sx * 0.34, 0.95, 0.04)
            # each lock starts thin at the parting: blunt starts caught the light as a row of pale dashes (and
            # sharp points read as a row of spikes)
            locks.append(lock(f"and_lock{sx}{k}", F, (0, 0, hc), [start, side, back], hair_m,
                              width=0.019, lift=0.012, n=10, taper=(0.2, 1.0, 0.6)))
    bun = blob("and_bun", (0, R * 1.02, hc + R * 0.0), (R * 0.4, R * 0.36, R * 0.36), hair_m, 5,
               lambda q: q + q.normalized() * 0.06 * math.sin(7 * math.atan2(q.z, q.x)))
    hair_locks = join(locks, "and_locks")
    # the veil: pinned on the crown, open at the front, falling over hair and shoulders by simulation
    vc = R * 0.25
    # starts from a near-point at the crown, so there is no hole for the hair to show through
    vprof = resample([(R * 0.04, R * 0.04, hc + R * 1.27), (R * 0.45, R * 0.45, hc + R * 1.22),
                      (R * 0.95, R * 0.95, hc + R * 1.02),
                      (R * 1.32, R * 1.25, hc + R * 0.45), (R * 1.4, R * 1.3, hc - R * 0.3),
                      (0.205, 0.18, H * 0.78), (0.25, 0.2, H * 0.7), (0.26, 0.21, H * 0.55)], 0.02)
    veil = garment("and_veil", vprof, seg=56, center=(0, vc), wobble=folds(6, 0.02),
                   cut=lambda px, py, pz, a: math.sin(a) < -0.55)
    simulate_cloth(veil, lambda co: co.z > hc + R * 0.95,
                   [ch["objs"]["body"], chiton, ch["objs"]["head"], hair, hair_locks, bun],
                   frames=40, bend=0.15, mass=0.12, thickness=0.004)
    # stand the veil a little off the back and shoulders: when the arms swing, the dress (following the
    # collarbones) would push through a veil that only follows the chest and head
    for v in veil.data.vertices:
        k = smooth(clamp((hc - R * 0.6 - v.co.z) / (R * 0.9), 0.0, 1.0))
        out = Vector((v.co.x, v.co.y - vc, 0))
        if out.length > 1e-6:
            v.co += out.normalized() * 0.026 * k
    veil.data.materials.append(veil_m)
    sol = veil.modifiers.new("solidify", "SOLIDIFY"); sol.thickness = 0.003
    ss = veil.modifiers.new("subsurf", "SUBSURF"); ss.levels = ss.render_levels = 2
    skin_to_rig(veil, ch["rig"], only=["head", "neck", "chest"], falloff=2.0)
    veil.parent = ch["rig"]
    for ob in (hair, hair_locks, bun):
        attach(ob, ch["rig"], "head")
    # the veil was draped over the bun and always covers it; rendered, the bun poked through the back of the
    # veil as a dark blob whenever she bowed her head
    bun.hide_render = True
    # gold earrings
    gm = principled("gold", PAL["gold"], rough=0.25, metal=1.0)
    for sx in (1, -1):
        e = blob(f"and_ear{sx}", (sx * F.width * R * 0.97, 0.0, hc - R * 0.5), (0.007, 0.007, 0.011), gm, 3)
        attach(e, ch["rig"], "head")
    ch["rig"].location.x = x
    return ch


def make_hector(x=0.0):
    H, R = 1.88, 0.142
    body, hc = adult(H, R, sh=0.215, hip=0.105, arm_out=0.075,
                     r=dict(pelvis=0.14, chest=0.16, belly=0.135, spine=0.13, neck=0.06, shoulder=0.07,
                            upper=0.068, elbow=0.05, fore=0.057, wrist=0.036, palm=0.037, finger=0.011,
                            thumb=0.013, thigh=0.098, knee=0.064, calf=0.073, ankle=0.042, toe=0.037))
    bronze = bronze_mat()
    mats = {"skin": skin_mat("hec_skin", PAL["skin_h"], blush="#b8604e"),
            "bronze": bronze,
            "sandal": principled("hec_sandal", PAL["leather"], rough=0.6),
            "chiton": principled("hec_chiton", "#6e1418", rough=0.85, sheen=0.12)}

    def mat_for(a, b, t):
        if a.endswith("calf") or (a.endswith("knee") and t > 0.5):
            return "bronze"                       # greaves
        if a.endswith("ankle") or b.endswith(("toe", "heel")):
            return "sandal"
        if b == "neck_top":
            return "skin"
        if a in ("chest", "spine", "belly", "neck") or a.endswith("clav") or (a == "pelvis" and not b.endswith("hip")):
            return "bronze"                       # cuirass
        if a.endswith("shoulder") and t < 0.4:
            return "chiton"                       # sleeves of the chiton under the shoulder guards
        return "skin"
    body.mat_for = mat_for
    # the cuirass ends at a rolled collar: skin above it
    nz = (body.nodes["chest"][2] + body.nodes["neck"][2]) * 0.5 + 0.035
    body.mat_pos = lambda c, k: "skin" if k == "bronze" and c.z > nz and c.x ** 2 + (c.y - 0.008) ** 2 < 0.085 ** 2 else k
    F = Face(R=R, width=0.95, jaw=0.14, chin=0.1, cheek=0.05, brow=0.09, eye=0.2, eye_x=0.34, eye_z=0.08,
             eye_in=0.77, nose=(0.12, 0.19, 0.16), nose_z=-0.13, mouth_z=-0.45, mouth_w=0.22, ear=0.2,
             skin=PAL["skin_h"], iris="#3b2716", lip="#8e4a3d", brow_col="#1a120c", brow_w=0.06)
    WAIST = H * 0.545
    # leather pteryges: two rows of hanging strips below the cuirass
    pter = pteryges("hec_pteryges", WAIST + 0.005, [(0.165, 0.0, 0.11), (0.175, 0.5, 0.15)], 20,
                    principled("hec_leather", "#5e3a22", rough=0.5, coat=0.25))
    rim = tube("hec_rim", [(0.158 * math.cos(a), 0.13 * math.sin(a), WAIST + 0.012) for a in
                           [2 * math.pi * i / 16 for i in range(17)]], [1] * 17, bronze)
    rim.data.bevel_depth = 0.012
    rim.data.splines[0].use_cyclic_u = True
    # a rolled collar at the neck hides where the bronze meets the skin
    collar = tube("hec_collar", [(0.085 * math.cos(a), 0.075 * math.sin(a) + 0.008, nz - 0.012 * math.sin(a))
                                 for a in [2 * math.pi * i / 16 for i in range(17)]], [1] * 17, bronze)
    collar.data.bevel_depth = 0.011
    collar.data.splines[0].use_cyclic_u = True
    rim = join([rim, collar], "hec_cuirassrim")
    guards = []
    for sx, side in ((1, "L"), (-1, "R")):
        # a curved bronze plate over each shoulder, sloping down and outward
        g = blob(f"hec_guard{side}", (sx * 0.17, 0.0, H * 0.79), (0.095, 0.085, 0.03), bronze, 5,
                 lambda q, sx=sx: Vector((q.x, q.y, q.z - 1.2 * sx * q.x - 0.8 * q.x * q.x - 0.5 * q.y * q.y)))
        guards.append((g, ["chest", f"{side}_clav", f"{side}_upperarm"]))
    ch = finish_character("hec", body, mats, F, hc, x=x,
                          extra=[(pter, ["pelvis", "L_thigh", "R_thigh"]), (rim, ["pelvis", "spine"])] + guards,
                          cuff=dict(down=0.024, up=0.075, thick=0.0045,     # leather bracers
                                    mat=principled("hec_bracer", PAL["leather"], rough=0.55, sheen=0.2)))
    guards = [g for g, _ in guards]
    bod = ch["objs"]["body"]
    # red chiton skirt below the cuirass, simulated
    skirt = garment("hec_skirt", resample([(0.15, 0.125, WAIST), (0.175, 0.15, H * 0.49), (0.205, 0.185, H * 0.42),
                                           (0.215, 0.195, H * 0.38)], 0.018), seg=72, wobble=folds(10, 0.04))
    simulate_cloth(skirt, lambda co: co.z > WAIST - 0.004, [bod], frames=30, bend=0.3, mass=0.2)
    skirt.data.materials.append(mats["chiton"])
    for m, v in (("SOLIDIFY", 0.004), ("SUBSURF", 2)):
        mod = skirt.modifiers.new(m.lower(), m)
        if m == "SOLIDIFY":
            mod.thickness = v
        else:
            mod.levels = mod.render_levels = v
    skin_to_rig(skirt, ch["rig"], only=["pelvis", "L_thigh", "R_thigh"], falloff=2.5)
    skirt.parent = ch["rig"]
    # the cloak: pinned across the shoulders, open at the front, falling to the calves
    cprof = resample([(0.25, 0.15, H * 0.8), (0.28, 0.19, H * 0.74), (0.3, 0.22, H * 0.6), (0.32, 0.25, H * 0.35),
                      (0.33, 0.26, H * 0.2)], 0.022)
    cloak = garment("hec_cloak", cprof, seg=64, center=(0, 0.035), wobble=folds(7, 0.03),
                    cut=lambda px, py, pz, a: math.sin(a) < -0.15)
    seat_on(cloak, bod, lambda co: co.z > H * 0.795, gap=0.035)
    simulate_cloth(cloak, lambda co: co.z > H * 0.79 and abs(co.x) < 0.26,
                   [bod, skirt, pter] + guards, frames=40, bend=0.4, mass=0.3)
    cloak.data.materials.append(principled("hec_cloakmat", "#5c1418", rough=0.85, sheen=0.15))
    for m, v in (("SOLIDIFY", 0.005), ("SUBSURF", 2)):
        mod = cloak.modifiers.new(m.lower(), m)
        if m == "SOLIDIFY":
            mod.thickness = v
        else:
            mod.levels = mod.render_levels = v
    skin_to_rig(cloak, ch["rig"], only=["chest", "spine", "L_clav", "R_clav"], falloff=2.0)
    cloak.parent = ch["rig"]
    ch["cloth"] = [(skirt, lambda co: 1.0 if co.z > WAIST - 0.01 else 0.0, [bod]),
                   (cloak, lambda co: 1.0 if co.z > H * 0.775 and abs(co.x) < 0.27 else 0.0, [bod])]
    hair_m = hair_mat("hec_hair", PAL["hair_h"])
    # the hairline sits high on the forehead and comes down at the temples to the ears
    hair = hair_cap("hec_", ch["head"], F, (0, 0, hc), hair_m,
                    lambda px, py, pz: (pz > 0.62 + 0.12 * max(0.0, -py - 0.5)) or (py > -0.45 and pz > 0.3)
                    or (py > -0.1 and pz > -0.3) or (py > 0.3 and pz > -0.65) or (py > 0.55 and pz > -0.85),
                    offset=0.005, thickness=0.013, curls=0.007)
    beard_m = principled("hec_beardmat", "#2a1b12", rough=0.55, sheen=0.1)
    # a trimmed beard along the jaw and chin; the cheeks stay clear
    beard = hair_cap("hec_b", ch["head"], F, (0, 0, hc), beard_m,
                     lambda px, py, pz: (pz < -0.58 and py < 0.3) or (abs(px) > 0.76 and -0.15 < py < 0.3 and -0.6 < pz < -0.05)
                     or (pz < -0.42 and abs(px) > 0.42 and py < 0.05),
                     offset=0.003, thickness=0.02, curls=0.005, taper=3)
    # locks flowing along the jaw down to a point under the chin
    blocks = []
    for sx in (1, -1):
        for k in range(5):
            u = k / 4
            top = (sx * (0.88 - 0.4 * u), -0.15 - 0.5 * u, -0.25 - 0.35 * u)
            mid = (sx * (0.7 - 0.45 * u), -0.6 - 0.2 * u, -0.6 - 0.15 * u)
            low = (sx * (0.25 - 0.18 * u), -0.62, -0.95)
            blocks.append(lock(f"hec_bl{sx}{k}", F, (0, 0, hc), [top, mid, low], beard_m, width=0.013,
                               lift=0.022, n=8, taper=(0.5, 1, 0.7)))
    beard = join([beard] + blocks, "hec_beard")
    face.add_jaw_keys([beard], F, (0, 0, hc), cheek=True)
    stache = tube("hec_stache", [(-R * 0.3, -R * 0.99, hc - R * 0.38), (0, -R * 1.06, hc - R * 0.32),
                                 (R * 0.3, -R * 0.99, hc - R * 0.38)], [0.012, 0.016, 0.012], beard_m)
    # short thick hair swept back from the brow in grooved locks, over the darker cap
    hlocks = []
    for sx in (1, -1):
        for k in range(6):
            u = k / 5
            start = (sx * (0.05 + 0.5 * u), -0.6 + 0.3 * u, 0.78 - 0.4 * u)
            mid = (sx * (0.12 + 0.62 * u), 0.15 + 0.15 * u, 0.98 - 0.4 * u)
            end = (sx * (0.1 + 0.42 * u), 0.97, -0.2 - 0.12 * u)
            hlocks.append(lock(f"hec_hl{sx}{k}", F, (0, 0, hc), [start, mid, end], hair_m, width=0.0125,
                               lift=0.01, n=10, taper=(0.45, 1.0, 0.55)))
        for k in range(3):
            start = (sx * 0.82, -0.42 + 0.22 * k, 0.42 - 0.04 * k)
            end = (sx * 0.72, 0.55 + 0.12 * k, -0.3)
            hlocks.append(lock(f"hec_hs{sx}{k}", F, (0, 0, hc), [start, end], hair_m, width=0.012,
                               lift=0.01, n=7, taper=(0.4, 1.0, 0.5)))
    hair_locks = join(hlocks, "hec_locks")
    # strands over the moulded masses: short, curly, combed back on the scalp and down off the jaw
    hc_w = (0, 0, hc)
    hmat = strands.strand_mat("hec_strandmat", "#140d08", "#3b2819", sheen=0.08)
    hair_s = strands.grow("hec_hairstrands", hair, hc_w, 12000, 0.03, strands.tangent_flow((0, 1, -0.45)),
                          hmat, radius=0.0007, curl=0.004, curl_turns=1.2, gravity=0.15, lift=0.25,
                          clump=0.9, clump_size=0.02, seed=11)
    bmat = strands.strand_mat("hec_beardstrandmat", "#100a06", "#33231a", sheen=0.06)
    beard_s = strands.grow("hec_beardstrands", beard, hc_w, 14000, 0.028, strands.tangent_flow((0, -0.3, -1)),
                           bmat, radius=0.0006, curl=0.0035, curl_turns=1.4, gravity=0.25, lift=0.3,
                           clump=0.9, clump_size=0.016, seed=12)
    stache_s = strands.grow("hec_stachestrands", stache, (0, -R * 0.9, hc - R * 0.36), 2500, 0.018,
                            lambda p, n: Vector((0.9 if p.x > 0 else -0.9, -0.15, -0.55)), bmat, radius=0.0005,
                            gravity=0.3, lift=0.2, clump=0.7, clump_size=0.01, outward=-1.0, seed=13,
                            keep=lambda p: abs(p.x) < R * 0.25)     # none from the tube's end caps
    strands.follow(beard_s, beard)          # the beard opens with the jaw
    # under the strands the moulded shells only read as depth: dark and matte, no plastic highlights
    for m, col in ((hair_m, "#120c08"), (beard_m, "#0e0906")):
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = lin(col)
        b.inputs["Roughness"].default_value = 0.85
        b.inputs["Specular IOR Level"].default_value = 0.15
    for ob in (hair, hair_locks, beard, stache, hair_s, beard_s, stache_s):
        attach(ob, ch["rig"], "head")
    ch["helmet"] = make_helmet("hec_", ch, F, hc, bronze)
    for ob in ch["helmet"]:
        attach(ob, ch["rig"], "head")
    # shield on the left forearm, spear in the right hand
    ch["shield"] = make_shield("hec_shield", bronze)
    ch["shield"].location = (0.33, -0.02, H * 0.5)
    ch["shield"].rotation_euler = (0, math.radians(90 - 12), 0)
    ch["spear"] = make_spear("hec_spear", bronze)
    ch["spear"].location = ch["rig"].matrix_world @ Vector(body.nodes["R_palm"][:3]) + Vector((0, -0.005, -1.0))
    attach(ch["shield"], ch["rig"], "L_forearm")
    attach(ch["spear"], ch["rig"], "R_hand")
    ch["rig"].location.x = x
    return ch


def make_helmet(prefix, ch, F, hc, bronze):
    """An open-faced bronze helmet with cheek guards, a brow band, a raised crest and a horsehair plume."""
    R = F.R
    c = (0, 0, hc)
    shell_ob = hair_cap(prefix + "helm", ch["head"], F, c, bronze,
                        lambda px, py, pz: (pz > 0.3 or (py > -0.05 and pz > -0.8)
                                            or (abs(px) > 0.42 and py > -0.78 and pz > -0.78))
                        and not (abs(px) < 0.42 and py < -0.3 and pz < 0.3),
                        offset=0.032, thickness=0.009, taper=0)
    shell_ob.name = prefix + "helmet"
    # a taller, narrower dome than the skull, cheek guards curving in toward the chin,
    # and the neck guard flaring out
    def dome(co):
        h = co.z - hc
        if h > 0:
            co.z = hc + h * (1 + 0.12 * h / R)
        co.x *= 0.95 - 0.08 * smooth(-h / R - 0.2) * smooth(-co.y / R)
    for v in shell_ob.data.vertices:
        dome(v.co)
        d = (hc - 0.35 * R) - v.co.z
        if d > 0 and v.co.y > -0.02:
            v.co.y += 0.35 * d * smooth(v.co.y / (0.6 * R) + 0.5)
    band = lock(prefix + "brow", F, c, [(-0.62, -0.62, 0.42), (0, -0.88, 0.47), (0.62, -0.62, 0.42)], bronze,
                width=0.011, lift=0.055, n=9, taper=(1, 1, 1))
    ridge = lock(prefix + "ridge", F, c, [(0, -0.7, 0.72), (0, 0, 1), (0, 0.75, 0.62)], bronze,
                 width=0.014, lift=0.06, n=9, taper=(0.6, 1, 0.7))
    # the crest box on its stilt: a bronze fin along the midline that the horsehair grows from
    stilt = lock(prefix + "stilt", F, c, [(0, -0.45, 0.89), (0, 0.15, 1), (0, 0.6, 0.8)], bronze,
                 width=0.02, lift=0.1, n=9, taper=(0.8, 1, 0.8))
    plume_red = principled("plume", "#6e0b10", rough=0.6, spec=0.3)
    plume_dark = principled("plume_dark", "#1c0808", rough=0.6, spec=0.3)
    strands = []
    import random
    rnd = random.Random(7)
    n = 46
    for i in range(n):
        u = i / (n - 1)
        base = on_head(F, c, slerp_dirs([(0, -0.5, 0.86), (0, 0.15, 1), (0, 0.62, 0.78)], u), 0.11)
        for k in range(3):
            jx = rnd.uniform(-0.016, 0.016)
            up = 0.06 + 0.07 * math.sin(math.pi * min(1, u * 1.25)) + rnd.uniform(-0.01, 0.01)
            back = 0.06 + 0.22 * u ** 1.5
            fall = 0.02 + 0.5 * u ** 2.2
            p0 = base + Vector((jx * 0.4, 0, -0.01))
            p1 = base + Vector((jx, 0.01 + 0.04 * u, up))
            p2 = base + Vector((jx * 1.3, back * 0.7, up * 0.9 - fall * 0.2))
            p3 = base + Vector((jx * 1.6, back, up * 0.4 - fall))
            mat = plume_dark if (i // 3 + k) % 5 == 0 else plume_red
            strands.append(tube(f"{prefix}hair{i}_{k}", [tuple(p0), tuple(p1), tuple(p2), tuple(p3)],
                                [1.0, 1.1, 0.9, 0.35], mat, res=5, bevel_res=2))
            strands[-1].data.bevel_depth = 0.013
    plume = join(strands, prefix + "plume")
    bands = join([band, ridge, stilt], prefix + "helmbands")
    for ob in (plume, bands):
        for v in ob.data.vertices:
            dome(v.co)
    return [shell_ob, bands, plume]


def make_shield(name, bronze):
    """A round hoplite shield: dished bronze face, rolled rim, painted inner ring."""
    Rs, depth = 0.46, 0.09
    prof = [(0.001, depth)] + [(Rs * f, depth * (1 - f ** 2.2)) for f in (0.2, 0.4, 0.6, 0.8, 0.92)] + \
           [(Rs, 0.004), (Rs + 0.02, 0.0), (Rs + 0.025, -0.012), (Rs - 0.01, -0.016), (Rs * 0.7, -0.01)]
    ob = lathe(name, [(r, z) for r, z in prof], bronze, seg=64, subsurf=2)
    paint = principled(name + "_paint", "#1b1512", rough=0.6)
    ob.data.materials.append(paint)
    for p in ob.data.polygons:
        c = p.center
        rr = math.hypot(c.x, c.y)
        if 0.28 < rr < 0.36 and c.z > 0:
            p.material_index = 1
    return ob


def make_spear(name, bronze):
    wood = principled(name + "_wood", "#6b4a2e", rough=0.7)
    shaft = lathe(name, [(0.0, 0.0), (0.014, 0.0), (0.016, 1.2), (0.014, 2.35), (0.0, 2.36)], wood, seg=16, subsurf=1)
    tip = lathe(name + "_tip", [(0.018, 2.3), (0.03, 2.42), (0.022, 2.55), (0.0, 2.68)], bronze, seg=16, subsurf=1)
    tip.scale = (1, 0.35, 1)
    butt = lathe(name + "_butt", [(0.0, -0.08), (0.017, -0.02), (0.017, 0.06)], bronze, seg=16, subsurf=1)
    return join([shaft, tip, butt], name)


def make_nurse(x=0.0):
    H, R = 1.56, 0.14
    body, hc = adult(H, R, sh=0.175, hip=0.1,
                     r=dict(pelvis=0.165, belly=0.16, spine=0.135, chest=0.15, shoulder=0.054, upper=0.05,
                            elbow=0.04, fore=0.038, wrist=0.029, palm=0.032, finger=0.0098, thumb=0.011,
                            thigh=0.085, knee=0.056, calf=0.058, ankle=0.036))
    mats = {"skin": skin_mat("nur_skin", PAL["skin_n"], blush="#c06a5c"),
            "dress": principled("nur_dress", PAL["olive"], rough=0.85, sheen=0.5),
            "sandal": principled("nur_sandal", PAL["leather"], rough=0.6)}

    def mat_for(a, b, t):
        # the simulated dress covers the torso
        if a.endswith("ankle") or b.endswith(("toe", "heel")):
            return "sandal"
        return "skin"
    body.mat_for = mat_for
    F = Face(R=R, width=0.98, height=1.0, jaw=0.12, chin=0.04, cheek=0.13, eye=0.2, eye_x=0.33, eye_z=0.06, eye_in=0.77,
             nose=(0.14, 0.15, 0.14), nose_z=-0.13, mouth_z=-0.43, mouth_w=0.25, ear=0.2,
             skin=PAL["skin_n"], iris="#3d2a1a", lip="#9c5246", brow_col="#6f665c", brow_w=0.05)
    WAIST = H * 0.62
    belt = tube("nur_belt", [(0.19 * math.cos(a), 0.18 * math.sin(a) - 0.01, WAIST) for a in
                             [2 * math.pi * i / 16 for i in range(17)]], [1] * 17,
                principled("nur_cord", "#5a3b22", rough=0.8))
    belt.data.bevel_depth = 0.008
    belt.data.splines[0].use_cyclic_u = True
    belt = join([belt], "nur_belt")
    ch = finish_character("nur", body, mats, F, hc, x=x, extra=[(belt, ["spine", "pelvis"])],
                          cuff=dict(down=0.02, up=0.016, thick=0.003,
                                    mat=principled("nur_bangle", "#8a6a3a", rough=0.4, metal=1.0)))
    bod = ch["objs"]["body"]
    prof = resample([(0.15, 0.2, H * 0.79), (0.225, 0.2, H * 0.745), (0.225, 0.21, H * 0.69), (0.205, 0.2, H * 0.655),
                     (0.188, 0.172, WAIST), (0.212, 0.2, H * 0.55), (0.232, 0.222, H * 0.4), (0.252, 0.242, H * 0.2),
                     (0.262, 0.252, 0.01)], 0.02)
    dress = garment("nur_dress", prof, seg=80, wobble=folds(10, 0.03), center=(0, -0.01),
                    cut=lambda px, py, pz, a: H * 0.635 < pz < H * 0.762 and abs(math.cos(a)) > 0.86)
    seat_on(dress, bod, lambda co: co.z > H * 0.785 and abs(co.x) < 0.2)
    simulate_cloth(dress, lambda co: (co.z > H * 0.78 and abs(co.y + 0.01) < 0.05) or abs(co.z - WAIST) < 0.006,
                   [bod], frames=40, bend=0.3, mass=0.22)
    dress.data.materials.append(principled("nur_dressmat", PAL["olive"], rough=0.85, sheen=0.3))
    apron = garment("nur_apron", resample([(0.198, 0.182, WAIST - 0.01), (0.23, 0.21, H * 0.5), (0.255, 0.235, H * 0.3),
                                           (0.262, 0.245, H * 0.24)], 0.02), seg=72, center=(0, -0.01),
                    wobble=folds(6, 0.03), cut=lambda px, py, pz, a: math.sin(a) > -0.55)
    simulate_cloth(apron, lambda co: co.z > WAIST - 0.016, [bod, dress], frames=30, bend=0.35, mass=0.2)
    apron.data.materials.append(principled("nur_apronmat", PAL["ochre"], rough=0.85, sheen=0.2))
    for ob, bones in ((dress, ["spine", "chest", "pelvis", "L_thigh", "R_thigh", "L_clav", "R_clav"]),
                      (apron, ["spine", "pelvis", "L_thigh", "R_thigh"])):
        for m, v in (("SOLIDIFY", 0.004), ("SUBSURF", 2)):
            mod = ob.modifiers.new(m.lower(), m)
            if m == "SOLIDIFY":
                mod.thickness = v
            else:
                mod.levels = mod.render_levels = v
        skin_to_rig(ob, ch["rig"], only=bones, falloff=2.5)
        ob.parent = ch["rig"]
    # the apron is short and simply follows the body; only the dress is live cloth in shots
    ch["cloth"] = [(dress, lambda co: 1.0 if co.z > WAIST - 0.012 else 0.0, [bod])]
    apron.location.y -= 0.012
    # grey hair swept up from the hairline into a bun on the crown
    hair_m = hair_mat("nur_hair", PAL["hair_n"])
    hair = hair_cap("nur_", ch["head"], F, (0, 0, hc), hair_m,
                    lambda px, py, pz: pz > 0.5 or (py > -0.5 and pz > 0.15) or (py > -0.1 and pz > -0.35)
                    or (py > 0.3 and pz > -0.6), offset=0.003, thickness=0.012)
    locks = []
    for sx in (1, -1):
        for k in range(9):
            u = k / 8
            start = Vector((sx * 0.05, -0.78, 0.62)).lerp(Vector((sx * 0.8, 0.35, -0.35)), u)
            mid = (sx * (0.45 + 0.4 * math.sin(math.pi * u)), -0.2 + 0.5 * u, 0.55 + 0.1 * u)
            end = (sx * 0.12, 0.5, 0.86)
            locks.append(lock(f"nur_lock{sx}{k}", F, (0, 0, hc), [tuple(start), mid, end], hair_m,
                              width=0.018, lift=0.01, n=10, taper=(0.12, 1.0, 0.5)))
    bun_c = on_head(F, (0, 0, hc), Vector((0, 0.5, 0.86)), 0.05)
    bun = blob("nur_bun", tuple(bun_c), (R * 0.4, R * 0.38, R * 0.32), hair_m, 5,
               lambda q: q + q.normalized() * 0.07 * math.sin(6 * math.atan2(q.y, q.x)))
    for ob in (hair, join(locks, "nur_locks"), bun):
        attach(ob, ch["rig"], "head")
    ch["rig"].location.x = x
    return ch


def make_astyanax(x=0.0):
    H, R = 0.74, 0.112
    hc = H - 1.0 * R
    z = lambda f: f * H
    n = {"pelvis": (0, 0, z(0.36), 0.085), "belly": (0, -0.012, z(0.45), 0.095), "chest": (0, -0.005, z(0.58), 0.088),
         "neck": (0, 0.0, z(0.665), 0.056), "neck_top": (0, 0.008, hc - 0.45 * R, 0.05),
         "L_clav": (0.045, 0, z(0.635), 0.058), "L_shoulder": (0.088, 0.0, z(0.625), 0.037),
         "L_upper": (0.1, -0.005, z(0.54), 0.034), "L_elbow": (0.112, -0.01, z(0.47), 0.03),
         "L_fore": (0.118, -0.012, z(0.42), 0.031), "L_wrist": (0.122, -0.012, z(0.37), 0.024),
         "L_palm": (0.124, -0.014, z(0.345), 0.026),
         "L_hip": (0.048, 0, z(0.33), 0.055), "L_thigh": (0.055, -0.01, z(0.25), 0.056), "L_knee": (0.058, -0.015, z(0.17), 0.04),
         "L_calf": (0.058, 0.0, z(0.11), 0.042), "L_ankle": (0.058, 0.005, z(0.04), 0.028), "L_heel": (0.058, 0.015, z(0.02), 0.026),
         "L_toe": (0.062, -0.06, z(0.02), 0.026)}
    e = [("L_fore", "L_wrist"), ("pelvis", "belly"), ("belly", "chest"), ("chest", "neck"), ("neck", "neck_top"), ("chest", "L_clav"),
         ("L_clav", "L_shoulder"), ("L_shoulder", "L_upper"), ("L_upper", "L_elbow"), ("L_elbow", "L_fore"),
         ("pelvis", "L_hip"), ("L_hip", "L_thigh"),
         ("L_thigh", "L_knee"), ("L_knee", "L_calf"), ("L_calf", "L_ankle"), ("L_ankle", "L_heel"),
         ("L_ankle", "L_toe")]
    body = Body(n, e).mirror()
    body.nodes["spine"] = body.nodes["belly"]
    mats = {"skin": skin_mat("ast_skin", PAL["skin_b"], blush="#f0857a"),
            "tunic": principled("ast_tunic", PAL["linen"], rough=0.85, sheen=0.7)}
    body.mat_for = lambda a, b, t: "skin"
    # big eyes set low under a large forehead, round cheeks, a button nose and a small mouth
    F = Face(R=R, width=1.0, height=1.0, depth=0.98, jaw=0.1, chin=0.0, cheek=0.2, brow=0.015, eye=0.27,
             eye_x=0.36, eye_z=-0.1, eye_in=0.8, nose=(0.11, 0.09, 0.085), nose_z=-0.3, mouth_z=-0.52,
             mouth_w=0.13, ear=0.21, crown=0.1, skin=PAL["skin_b"], iris="#4a6f93", lip="#d07a72",
             brow_col="#b08550", brow_w=0.026, lower_lip=0.035)
    bones = [("pelvis", "pelvis", "belly", None), ("spine", "belly", "chest", "pelvis"),
             ("chest", "chest", "neck", "spine"), ("neck", "neck", "neck_top", "chest"),
             ("head", "neck_top", (0, 0, hc + 1.1 * R), "neck")]
    for s in "LR":
        bones += [(f"{s}_clav", "chest", f"{s}_shoulder", "chest"),
                  (f"{s}_upperarm", f"{s}_shoulder", f"{s}_elbow", f"{s}_clav"),
                  (f"{s}_forearm", f"{s}_elbow", f"{s}_wrist", f"{s}_upperarm"),
                  (f"{s}_hand", f"{s}_wrist", f"{s}_palm", f"{s}_forearm"),
                  (f"{s}_thigh", f"{s}_hip", f"{s}_knee", "pelvis"),
                  (f"{s}_shin", f"{s}_knee", f"{s}_ankle", f"{s}_thigh"),
                  (f"{s}_foot", f"{s}_ankle", f"{s}_toe", f"{s}_shin")]
    rig = build_rig("ast", body.nodes, bones)
    bo = body.build("ast_body", body.mat_for, mats)
    skin_to_rig(bo, rig)
    bo.parent = rig
    hand_axes, hand_obs = hand.build_hands("ast_", rig, body.nodes, mats["skin"], 0.088, style="baby",
                                           skin_hex=PAL["skin_b"])
    head = build_head("ast_", F, mats, center=(0, 0, hc))
    face.rig_face("ast_", F, head, (0, 0, hc))
    for s in "LR":
        set_lids(head, s)
    for k, ob in head.items():
        if k != "head_bm":
            attach(ob, rig, "head")
    hair_m = hair_mat("ast_hair", PAL["hair_b"])
    keep = lambda px, py, pz: pz > 0.55 or (py > -0.2 and pz > 0.15) or (py > 0.4 and pz > -0.35)
    hair = hair_cap("ast_", head, F, (0, 0, hc), hair_m, keep, offset=0.002, thickness=0.008)
    # soft curls: overlapping puffs, flattened against the scalp, a few tumbling onto the forehead
    import random, bmesh
    from mathutils import Matrix
    rnd = random.Random(3)
    cbm = bmesh.new()
    n_puffs, tries = 0, 0
    while n_puffs < 170 and tries < 8000:
        tries += 1
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.4, 1))).normalized()
        q = F.shape(d)
        if not keep(q.x, q.y, q.z) and not (q.y < -0.5 and 0.42 < q.z < 0.6 and abs(q.x) < 0.4):
            continue
        r = rnd.uniform(0.011, 0.016)
        p = on_head(F, (0, 0, hc), d, 0.004 + r * 0.35)
        nrm = (p - Vector((0, 0, hc))).normalized()
        rot = Vector((0, 0, 1)).rotation_difference(nrm).to_matrix().to_4x4()
        spin = Matrix.Rotation(rnd.uniform(0, 6.28), 4, "Z")
        M = Matrix.Translation(p) @ rot @ spin @ Matrix.Diagonal((1.0, 0.8, 0.62, 1.0))
        bmesh.ops.create_icosphere(cbm, subdivisions=2, radius=r, matrix=M)
        n_puffs += 1
    curl_ob = mesh_from_bm("ast_curls", cbm, hair_m, subsurf=1)
    attach(hair, rig, "head")
    attach(curl_ob, rig, "head")
    # a short linen tunic, simulated
    tun = garment("ast_tunic", resample([(0.072, 0.088, z(0.65)), (0.108, 0.094, z(0.61)), (0.112, 0.1, z(0.52)),
                                         (0.115, 0.105, z(0.42)), (0.12, 0.11, z(0.33)), (0.125, 0.115, z(0.27))],
                                        0.012), seg=48, wobble=folds(7, 0.03),
                  cut=lambda px, py, pz, a: z(0.55) < pz < z(0.635) and abs(math.cos(a)) > 0.85)
    seat_on(tun, bo, lambda co: co.z > z(0.645), gap=0.004)
    simulate_cloth(tun, lambda co: co.z > z(0.635) and abs(co.y) < 0.04, [bo], frames=30, bend=0.3, mass=0.08,
                   thickness=0.004)
    tun.data.materials.append(mats["tunic"])
    for m, v in (("SOLIDIFY", 0.003), ("SUBSURF", 2)):
        mod = tun.modifiers.new(m.lower(), m)
        if m == "SOLIDIFY":
            mod.thickness = v
        else:
            mod.levels = mod.render_levels = v
    skin_to_rig(tun, rig, only=["spine", "chest", "pelvis", "L_thigh", "R_thigh", "L_clav", "R_clav"], falloff=2.5)
    tun.parent = rig
    rig.location.x = x
    return {"rig": rig, "objs": {"body": bo, **{ob.name: ob for ob in hand_obs}}, "head": head, "F": F,
            "head_c": hc, "hand_axes": hand_axes,
            "cloth": [(tun, lambda co: 1.0 if co.z > z(0.63) and abs(co.y) < 0.05 else 0.0, [bo])]}


def build_cast(xs=(-1.35, -0.45, 0.35, 1.1)):
    c = {"nurse": make_nurse(xs[0]), "astyanax": make_astyanax(xs[1]),
         "andromache": make_andromache(xs[2]), "hector": make_hector(xs[3])}
    groom(c)
    return c


def _matte(ob, col):
    """A moulded hair shell under strands reads only as depth: dark, rough, no plastic highlight."""
    for m in ob.data.materials:
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = lin(col)
        b.inputs["Roughness"].default_value = 0.85
        b.inputs["Specular IOR Level"].default_value = 0.15


def groom(c):
    """Strands over the moulded hair of the nurse, the baby and Andromache, and on everyone's brows.
    (Hector's hair and beard are groomed in make_hector.) Runs on the finished, placed cast."""
    O = bpy.data.objects
    bpy.context.view_layer.update()
    for name, ch in c.items():
        head = ch["head"]["head"]
        hcw = sum((head.matrix_world @ Vector(b) for b in head.bound_box), Vector()) / 8
        rig, made = ch["rig"], []
        F = ch["F"]
        bmat = strands.strand_mat(name[:3] + "_browstrand", F.brow_col, F.brow_col, sheen=0.05)
        for s, sx in (("L", 1), ("R", -1)):
            brow = ch["head"]["brow" + s]
            ob = strands.grow(f"{name[:3]}_brow{s}strands", brow, hcw, 1600, 0.008,
                              strands.tangent_flow((sx, 0, 0.3)), bmat, radius=0.0003, gravity=0.0,
                              lift=0.25, clump=0.4, clump_size=0.004, length_jitter=0.4, outward=0.0,
                              seed=20 + sx)
            strands.follow(ob, brow)
            made.append(ob)
        _matte(ch["head"]["browL"], F.brow_col)     # both brows share the material
        if name == "nurse":
            bun = O["nur_bun"]
            bc = sum((bun.matrix_world @ Vector(b) for b in bun.bound_box), Vector()) / 8
            mat = strands.strand_mat("nur_strandmat", "#8f8a84", "#d8d3cc", sheen=0.15)
            for src, n in (("nur_hair", 9000), ("nur_locks", 5000)):
                made.append(strands.grow(src + "strands", O[src], hcw, n, 0.03,
                                         lambda p, nn, bc=bc: bc - p, mat, radius=0.00055, points=10,
                                         curl=0.0008, gravity=0.0, lift=0.04, clump=0.25, clump_size=0.02,
                                         hug=0.0015, seed=31))
            made.append(strands.grow("nur_bunstrands", bun, bc, 5000, 0.035,
                                     lambda p, nn, bc=bc: (p - bc).cross(Vector((0, 0, 1))) + Vector((0, 0, 0.001)),
                                     mat, radius=0.0005, points=10, gravity=0.0, lift=0.03, clump=0.2,
                                     hug=0.001, seed=32))
            for src in ("nur_hair", "nur_locks", "nur_bun"):
                _matte(O[src], "#a29d97")
        elif name == "astyanax":
            mat = strands.strand_mat("ast_strandmat", "#6b3d1c", "#c98a4e", sheen=0.2)
            for src, n in (("ast_hair", 4000), ("ast_curls", 7000)):
                made.append(strands.grow(src + "strands", O[src], hcw, n, 0.016,
                                         strands.tangent_flow((0, 0.4, -1)), mat, radius=0.0005,
                                         curl=0.003, curl_turns=1.8, gravity=0.1, lift=0.35, clump=0.8,
                                         clump_size=0.01, seed=41))
            for src in ("ast_hair", "ast_curls"):
                _matte(O[src], "#5a3418")
        # Andromache's hair stays sleek and moulded under the veil: strands there only added glitter
        for ob in made:
            attach(ob, rig, "head")


# ---------------------------------------------------------------- lineup render
def lineup(turn=False, samples=48):
    scene = reset()
    cast = build_cast()
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = lin("#4a4440")
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.35
    scene.world = world
    floor = blob("floor", (0, 0.6, -1.0), (8, 8, 1.0), principled("floor", "#8d8379", rough=0.9), 3, subsurf=0)
    floor.location.z = 0.0
    for name, loc, power, size, col in (("key", (-2.6, -3.6, 3.6), 900, 2.5, (1, 0.9, 0.78)),
                                        ("fill", (3.5, -3.0, 1.5), 260, 4.0, (0.75, 0.82, 1)),
                                        ("rim", (1.5, 3.5, 3.0), 700, 2.0, (1, 0.93, 0.85))):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size, ld.color = power, size, col
        ob = link(bpy.data.objects.new(name, ld))
        ob.location = loc
        ob.rotation_euler = (Vector((0, 0, 1)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cd = bpy.data.cameras.new("cam")
    cd.lens = 50
    cam = link(bpy.data.objects.new("cam", cd))
    cam.location = (0.05, -6.2, 1.15)
    cam.rotation_euler = (math.radians(89), 0, 0)
    scene.camera = cam
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = samples
    scene.eevee.use_raytracing = True
    scene.view_settings.view_transform = "AgX"
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    out = os.path.join(ROOT, "renders", "cast")
    os.makedirs(out, exist_ok=True)
    angles = (0, 35, 90, 180) if turn else (0, 30)
    for ang in angles:
        for ch in cast.values():
            ch["rig"].rotation_euler.z = math.radians(ang)
        scene.render.filepath = os.path.join(out, f"lineup_{ang:03d}.png")
        bpy.ops.render.render(write_still=True)
    # close-ups of the faces
    cd.lens = 85
    scene.render.resolution_x, scene.render.resolution_y = 1080, 1080
    for name, ch in cast.items():
        rig = ch["rig"]
        rig.rotation_euler.z = math.radians(25)
        bpy.context.view_layer.update()
        hc = rig.matrix_world @ Vector((0, 0, ch["head_c"]))
        cam.location = hc + Vector((0.05, -1.25 - ch["F"].R * 3, 0.03))
        cam.rotation_euler = (math.radians(90), 0, 0)
        scene.render.filepath = os.path.join(out, f"face_{name}.png")
        bpy.ops.render.render(write_still=True)
        rig.rotation_euler.z = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "cast.blend"))


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 48
    lineup(turn="--turn" in argv, samples=s)
