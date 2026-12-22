"""Hair, brows, lashes, jewellery, veil and dress for the sculpted Andromache (sculpt.py). Same units: centimetres
from the point between her eyes, converted to the film's rest space on output."""
import bpy, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import sculpt as S

SK, SR = np.array((0, 0.8, 3.3)), np.array((7.1, 8.9, 8.0))       # the skull, as in sculpt.head


def mat(name, color, rough=0.5, metal=0.0, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*S.srgb(color), 1)
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = rough, metal
    for k, v in kw.items():
        b.inputs[k.replace("_", " ")].default_value = v
    return m, b


def curves(name, pos, radius, material, taper=0.3):
    """pos: (n, k, 3) in centimetres; radius in metres."""
    n, k, _ = pos.shape
    hc = bpy.data.hair_curves.new(name)
    hc.add_curves([k] * n)
    hc.position_data.foreach_set("vector", S.to_world(pos.reshape(-1, 3)).reshape(-1).astype(np.float32))
    rad = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    u = np.linspace(0, 1, k)
    prof = np.where(u > 0.6, 1 - (1 - taper) * (u - 0.6) / 0.4, 1.0) * np.minimum(1, 0.5 + u * 5)
    rad.data.foreach_set("value", (np.tile(prof, n) * np.repeat(np.broadcast_to(radius, n), k)).astype(np.float32))
    hc.materials.append(material)
    ob = bpy.data.objects.new(name, hc)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def hair_material(name, root, tip, rough=0.36, spec=0.35):
    m, b = mat(name, root, rough)
    N, L = m.node_tree.nodes, m.node_tree.links
    hi = N.new("ShaderNodeHairInfo")
    rp = N.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*S.srgb(root), 1), (*S.srgb(tip), 1)
    ad = N.new("ShaderNodeMath")
    ad.operation = "MULTIPLY_ADD"
    ad.inputs[1].default_value, ad.inputs[2].default_value = 0.75, 0.0
    L.new(hi.outputs["Random"], ad.inputs[0])
    L.new(ad.outputs[0], rp.inputs[0])
    L.new(rp.outputs[0], b.inputs["Base Color"])
    b.inputs["Specular IOR Level"].default_value = spec
    return m


# ---------------------------------------------------------------- hair

def scalp(D, lift):
    """Points over the skull in directions D (scaled space), lifted along the normal by `lift` cm."""
    D = D / np.linalg.norm(D, axis=-1, keepdims=True)
    nrm = D / SR
    nrm = nrm / np.linalg.norm(nrm, axis=-1, keepdims=True)
    return SK + D * SR + nrm * lift[..., None], nrm


def bez(C, u):
    """Cubic Bezier through control arrays C = 4 x (n, 3) at u (k,): (n, k, 3)."""
    a, b, c, d = (np.asarray(x)[:, None, :] for x in C)
    u = u[None, :, None]
    return a * (1 - u) ** 3 + 3 * b * u * (1 - u) ** 2 + 3 * c * u * u * (1 - u) + d * u ** 3


def hair(E, seed=3):
    """Parted in the middle and drawn back in loose waves over the tops of the ears to a low knot under the veil."""
    rng = np.random.default_rng(seed)
    K = 26
    u = np.linspace(0, 1, K)
    m = hair_material("andx_hair", "#170d08", "#5b3419")
    out, total = [], []
    for sx in (1, -1):
        for fam, count, locks in (("part", 9000, 30), ("line", 8500, 26)):
            lk = rng.integers(0, locks, count)
            dv = (rng.random(count) - 0.5)
            ph, lo, am = rng.random(locks) * 1.6, rng.normal(0, 0.16, locks), 0.8 + 0.5 * rng.random(locks)
            # v runs along the parting (front to crown) or down the hairline (parting to ear); within a lock the
            # strands draw together as they leave the scalp
            close = 1 - 0.45 * S.sstep(0.0, 0.35, u)
            v = np.clip((lk[:, None] + 0.5 + dv[:, None] * 1.25 * close) / locks, 0, 1)
            if fam == "part":
                th = np.radians(29 + 88 * v)
                D0 = np.stack([0.004 + 0.012 * rng.random(count)[:, None] + 0 * v, -np.cos(th), np.sin(th)], -1)
                D1 = np.stack([0.62 + 0 * v, -0.95 + 0.95 * v, 0.86 + 0.1 * v], -1)
                D2 = np.stack([1.1 + 0 * v, -0.05 + 0.35 * v, -0.15 + 0.35 * v], -1)
            else:
                a = 0.04 + 1.5 * v
                # roots scattered unevenly across the hairline, a few strays well in front of it
                z = S.HAIR_Z(a) + (0.75 * rng.random(count) - 0.12 - 0.35 * (rng.random(count) < 0.12))[:, None]
                zs = np.clip((z - 3.3) / 8.0, -0.98, 0.98)
                hz = np.sqrt(1 - zs ** 2)
                D0 = np.stack([hz * np.sin(a), -hz * np.cos(a), zs], -1)
                D1 = D0 + np.stack([0.5 - 0.35 * v, 0.12 + 0.25 * v, 0.28 - 0.1 * v], -1)
                D2 = np.stack([1.15 + 0 * v, 0.2 + 0 * v, 0.1 - 0.5 * v], -1)
            D3 = np.stack([0.3 + 0 * v, 0.95 + 0 * v, -0.45 + 0.15 * v], -1)
            uu = u[None, :, None]
            D = D0 * (1 - uu) ** 3 + 3 * D1 * uu * (1 - uu) ** 2 + 3 * D2 * uu ** 2 * (1 - uu) + D3 * uu ** 3
            layer = rng.random(count)[:, None] ** 0.6
            rise = S.sstep(-0.03, 0.09 if fam == "part" else 0.17, u)[None]
            # rounded locks: strands at the edge of a lock lie lower than those along its middle
            crown = (1 - (2 * dv[:, None]) ** 2) * 0.38
            base = 0.3 if fam == "part" else 0.42
            lift = 0.02 + rise * (base + 0.62 * layer + lo[lk][:, None] + crown)
            wave = np.sin(2 * math.pi * (2.6 * u[None] + ph[lk][:, None] * 0.35) + 5.0 * v)
            env = S.sstep(0.04, 0.3, u)[None] * am[lk][:, None]
            lift = lift + 0.2 * wave * env
            P, nrm = scalp(D, lift)
            T = np.gradient(P, axis=1)
            side = np.cross(nrm, T)
            side /= np.maximum(np.linalg.norm(side, axis=-1, keepdims=True), 1e-9)
            P = P + side * (0.3 * np.cos(2 * math.pi * (2.6 * u[None] + ph[lk][:, None] * 0.35) + 5.0 * v) * env)[..., None]
            # flyaways
            fz = (rng.random(count) < 0.05)[:, None] * rise
            P = P + nrm * (fz * rng.random(count)[:, None] * 0.3)[..., None]
            # under the veil the hair is pressed down to the volume the veil was draped over
            vc, vr = np.array((0, 1.6, 3.7)), np.array((7.9, 8.9, 8.7))
            q = np.linalg.norm((P - vc) / vr, axis=-1)
            k = 1 + (1 / np.maximum(q, 1.0) - 1) * S.sstep(-1.5, 1.5, P[..., 1])
            P = vc + (P - vc) * k[..., None]
            P[..., 0] = np.maximum(P[..., 0], 0.015) * sx
            total.append(P)
    out.append(curves("andx_hair", np.concatenate(total), 0.00021, m))
    # loose wisps in front of the ears and at the nape
    W = []
    for sx in (1, -1):
        for j, (pts, n, r) in enumerate((
                ([(7.5, -0.6, 4.0), (7.35, -2.6, 1.2), (6.9, -3.6, -2.4), (6.3, -3.6, -5.4), (6.7, -3.3, -7.6)], 16, 0.13),
                ([(7.8, 0.4, 2.2), (7.8, -1.0, -1.6), (7.3, -1.5, -4.6), (6.9, -1.6, -6.4)], 9, 0.12))):
            g = S.curve(pts, K)
            off = rng.normal(0, r, (n, 1, 3)) * (0.35 + 0.65 * np.sin(math.pi * np.clip(u * 0.85 + 0.1, 0, 1)))[None, :, None]
            ang = 2 * math.pi * 1.7 * u + j * 2 + sx
            cl = np.stack([0.28 * np.cos(ang), 0.28 * np.sin(ang), 0 * u], 1) * S.sstep(0.1, 0.5, u)[:, None]
            p = g[None] + off + cl[None]
            p[..., 0] *= sx
            W.append(p)
    # baby hairs along the hairline, so it has no edge
    n = 1500
    a = rng.uniform(-1.45, 1.45, n)
    zs = np.clip((S.HAIR_Z(np.abs(a)) - 0.15 * rng.random(n) - 3.3) / 8.0, -0.98, 0.98)
    hz = np.sqrt(1 - zs ** 2)
    D0 = np.stack([hz * np.sin(a), -hz * np.cos(a), zs], -1)
    back = np.stack([np.sin(a) * 0.12 + np.sign(a) * 0.05, 0.1 + 0 * a, 0.1 + 0.06 * rng.random(n)], -1)
    w = np.linspace(0, 1, 7)[None, :, None] * (0.6 + 0.8 * rng.random((n, 1, 1)))
    out.append(curves("andx_babyhair", scalp(D0[:, None] + back[:, None] * w + rng.normal(0, 0.012, (n, 1, 3)) * w,
                                              0.12 * np.linspace(0, 1, 7)[None] + 0 * w[..., 0])[0], 0.0001, m, taper=0.1))
    out.append(curves("andx_wisps", np.concatenate(W), 0.00007, hair_material("andx_wisp", "#24150d", "#54321d", 0.6, 0.12),
                      taper=0.15))
    out.append(diadem())
    return out


def diadem():
    """A narrow gold band over the crown of the hair, in front of the veil, with a row of beads."""
    gold, _ = mat("andx_gold", "#c48a35", 0.24, 1.0)
    phi = np.radians(np.linspace(-84, 84, 97))
    D = np.stack([np.sin(phi), -0.34 + 0.12 * np.abs(np.sin(phi)), np.cos(phi)], -1)
    P, nrm = scalp(D, np.full(len(phi), 1.22))
    back = np.gradient(P, axis=0)
    back = np.cross(nrm, back)
    back /= np.linalg.norm(back, axis=1, keepdims=True)
    h = 0.5 * (0.35 + 0.65 * np.cos(phi) ** 0.8)
    prof = [(-1, 0), (-1, 0.1), (-0.86, 0.17), (-0.7, 0.1), (0.7, 0.1), (0.86, 0.17), (1, 0.1), (1, 0)]
    V = np.stack([P + back * (h * a)[:, None] + nrm * b for a, b in prof], 1)
    n, k = V.shape[:2]
    i, j = np.meshgrid(np.arange(n - 1), np.arange(k), indexing="ij")
    F = np.stack([i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j], -1).reshape(-1, 4)
    ob = S.mesh("andx_diadem", V.reshape(-1, 3), F, gold)
    beads = []
    for q in np.linspace(4, n - 5, 41):
        q = int(q)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.0017 * (0.6 + 0.4 * math.cos(phi[q])),
                                             location=S.to_world((P[q] + nrm[q] * 0.13)[None])[0])
        b = bpy.context.object
        b.data.materials.append(gold)
        b.data.polygons.foreach_set("use_smooth", np.ones(len(b.data.polygons), bool))
        beads.append(b)
    with bpy.context.temp_override(active_object=ob, object=ob, selected_editable_objects=[ob] + beads,
                                   selected_objects=[ob] + beads):
        bpy.ops.object.join()
    return ob


BROW = dict(color=("#24150d", "#4a2d1b"), z=(2.05, 2.62, 2.72, 1.75), count=360, wide=1.0, radius=0.00009)
LASH = 1.0


def brows_lashes(skin, E, seed=5):
    rng = np.random.default_rng(seed)
    tree = BVHTree.FromObject(skin, bpy.context.evaluated_depsgraph_get())

    def on_skin(x, z):
        o = Vector(S.to_world(np.array([(x, -20.0, z)]))[0])
        loc, nr, *_ = tree.ray_cast(o, Vector((0, 1, 0)))
        return S.from_world([loc])[0], np.array(nr)
    dark = hair_material(S.PRE + "brow", *BROW["color"], 0.6, 0.15)
    bi, bu = E["brow_in"], E["brow_up"]
    zs = BROW["z"]
    line = S.curve([(1.25, 0, zs[0] + 0.6 * bi + 0.5 * bu), (2.7, 0, zs[1] + 0.28 * bi + 0.6 * bu),
                    (4.1, 0, zs[2] + 0.5 * bu - 0.1 * bi), (5.5, 0, zs[3] + 0.3 * bu - 0.15 * bi)], 60)
    B, K = [], 6
    for sx in (1, -1):
        for _ in range(BROW["count"]):
            t = rng.random() ** 0.9
            i = int(t * 58)
            p, q = line[i], line[i + 1]
            tg = (q - p) / np.linalg.norm(q - p)
            wide = BROW["wide"] * np.interp(t, [0, 0.12, 0.45, 0.8, 1], [0.14, 0.25, 0.23, 0.13, 0.04])
            s =np.clip(rng.normal(0, 0.5), -1, 1)
            x, z = p[0] - tg[2] * s * wide, p[2] + tg[0] * s * wide
            lean = np.interp(t, [0, 0.2, 0.5, 1], [1.2, 0.65, 0.2, 0.0]) - 0.35 * s * (t > 0.2)
            d = np.array([tg[0] * math.cos(lean) - tg[2] * math.sin(lean), 0,
                          tg[2] * math.cos(lean) + tg[0] * math.sin(lean)])
            ln = np.interp(t, [0, 0.3, 1], [0.32, 0.55, 0.4]) * (0.7 + 0.5 * rng.random())
            pts = []
            for k in range(K):
                f = k / (K - 1)
                c, nn = on_skin(sx * (x + d[0] * ln * f), z + d[2] * ln * f - 0.05 * f * f)
                pts.append(c + nn * (0.01 + 0.055 * math.sin(math.pi * min(f + 0.15, 1))))
            B.append(pts)
    out = [curves(S.PRE + "brows", np.array(B), BROW["radius"], dark, taper=0.2)]
    # lashes: rooted on the outer edge of each lid margin, fanning outward, tips gathered in points
    black = hair_material(S.PRE + "lash", "#080504", "#140b07", 0.4, 0.3)
    A, K = [], 8
    for sx in (1, -1):
        for lid, n, sgn in ((0, 230, 1), (1, 60, -1)):
            for _ in range(n):
                t = -0.9 + 1.86 * rng.random()
                tip = round(t * 17 + rng.normal(0, 0.25)) / 17
                uu = t * S.EW
                z = float(S.lid_lines(np.array([uu]), E)[lid][0])
                r = S.ER + S.LID - 0.05
                y = -math.sqrt(max(r * r - uu * uu - z * z, 0.2))
                o = np.array([uu, y, z])
                nn = o / np.linalg.norm(o)
                ln = ((0.4 + 0.34 * np.clip(t, -0.5, 1)) if lid == 0 else 0.15) * (0.65 + 0.5 * rng.random()) * LASH
                d0 = nn * 0.9 + np.array([0.75 * tip + 0.25 * (tip - t) * 4, 0, -0.16 * sgn])
                d1 = nn * 0.7 + np.array([0.75 * tip, 0, 0.85 * sgn])
                p = o.copy()
                pts = [p.copy()]
                for k in range(1, K):
                    f = k / (K - 1)
                    d = d0 * (1 - f) + d1 * f
                    p = p + d / np.linalg.norm(d) * ln / (K - 1)
                    pts.append(p.copy())
                q = np.array(pts) + np.array((S.EX, S.EY, S.EZ))
                q[:, 0] *= sx
                A.append(q)
    out.append(curves(S.PRE + "lashes", np.array(A), 0.0001 * LASH, black, taper=0.1))
    if S.PRE == "andx_":
        out += tears(on_skin, E)
    return out


def soft_brows(skin, E, count, color, wide=1.0, radius=0.00004, long=1.0, xs=(1.2, 2.5, 3.75, 4.95)):
    """In place of the brows brows_lashes() made, finer ones: short hairs lying flat, upright at the inner end and
    thinning to nothing at the outer one."""
    old = bpy.data.objects.get(S.PRE + "brows")
    if old:
        bpy.data.objects.remove(old)
    rng = np.random.default_rng(5)
    tree = BVHTree.FromObject(skin, bpy.context.evaluated_depsgraph_get())
    zs, bi, bu = BROW["z"], E["brow_in"], E["brow_up"]
    line = S.curve([(xs[0], 0, zs[0] + 0.6 * bi + 0.5 * bu), (xs[1], 0, zs[1] + 0.28 * bi + 0.6 * bu),
                    (xs[2], 0, zs[2] + 0.5 * bu - 0.1 * bi), (xs[3], 0, zs[3] + 0.3 * bu - 0.15 * bi)], 60)
    B, K = [], 6
    for sx in (1, -1):
        for _ in range(count):
            t = rng.random() ** 0.85
            if rng.random() < 0.55 * S.sstep(0.14, 0.0, t) + 0.3 * S.sstep(0.7, 1.0, t):
                continue
            p, q = line[int(t * 58)], line[int(t * 58) + 1]
            tg = (q - p) / np.linalg.norm(q - p)
            w = wide * np.interp(t, [0, 0.2, 0.55, 0.85, 1], [0.2, 0.24, 0.19, 0.09, 0.03])
            s = np.clip(rng.normal(0, 0.55), -1.2, 1.2)
            x, z = p[0] - tg[2] * s * w, p[2] + tg[0] * s * w
            lean = np.interp(t, [0, 0.15, 0.45, 1], [1.25, 0.75, 0.25, 0.0]) - 0.4 * s * (t > 0.2) + rng.normal(0, 0.12)
            d = (tg[0] * math.cos(lean) - tg[2] * math.sin(lean), tg[2] * math.cos(lean) + tg[0] * math.sin(lean))
            ln = long * np.interp(t, [0, 0.3, 1], [0.36, 0.5, 0.32]) * rng.uniform(0.65, 1.15)
            pts = []
            for k in range(K):
                f = k / (K - 1)
                o = Vector(S.to_world(np.array([(sx * (x + d[0] * ln * f), -20.0, z + d[1] * ln * f - 0.06 * f * f)]))[0])
                loc, nr, *_ = tree.ray_cast(o, Vector((0, 1, 0)))
                pts.append(S.from_world([loc])[0] + np.array(nr) * (0.004 + 0.03 * long * math.sin(math.pi * min(f + 0.1, 1))))
            B.append(pts)
    m = hair_material(S.PRE + "browhair", *color, 0.7, 0.08)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Alpha"].default_value = 0.6           # a strand is never drawn thinner than a pixel, so thin it this way
    m.surface_render_method = "DITHERED"
    return curves(S.PRE + "brows", np.array(B), radius, m, taper=0.15)


def tears(on_skin, E):
    """Water brimming along the lower lids, and one tear on her left cheek."""
    # mostly see-through with a sharp glint; no transmission, which cost more than the rest of her together
    m, b = mat("andx_tear", "#e2b295", 0.03, 0.0)
    b.inputs["Alpha"].default_value = 0.35
    b.inputs["Specular IOR Level"].default_value = 0.8
    m.surface_render_method = "DITHERED"
    # as short hair curves, so each piece can ride on the lid or cheek it sits on as the face moves
    segs = []
    for s, sx in (("L", 1), ("R", -1)):
        uu = np.linspace(-0.85, 0.85, 25) * S.EW
        z = S.lid_lines(uu, E)[1] + 0.045
        r = S.ER + 0.05
        y = -np.sqrt(np.maximum(r * r - uu ** 2 - z ** 2, 0.1))
        line = np.stack([sx * (uu + S.EX), y + S.EY, z], 1)
        segs += [line[i:i + 4] for i in range(0, 22, 3)]
    rim = curves("andx_brim", np.array(segs), 0.00045, m, taper=0.4)
    pts = []
    for z in np.linspace(-3.75, -4.3, 12):
        c, nn = on_skin(float(np.interp(-z, [2.9, 4.2], [3.85, 3.6])), z)
        pts.append(c)
    drop = curves("andx_tear", np.array([pts]), 0.0011, m, taper=0.35)
    rad = drop.data.attributes["radius"]
    rad.data.foreach_set("value", (np.interp(np.linspace(0, 1, 12), [0, 0.45, 0.75, 1], [0.02, 0.08, 0.11, 0.04])
                                   / 100).astype(np.float32))
    return [rim, drop]


def ride(skin, objs):
    """Pin each strand object to the skin, so it moves with the face's shape keys (strands.follow)."""
    import strands
    for kb in skin.data.shape_keys.key_blocks:     # pinned on the neutral face
        kb.value = 0.0
    bpy.context.view_layer.update()
    for o in objs:
        if o.type == "CURVES" and o.name[5:].startswith(("brow", "lash", "brim", "tear", "baby", "beard", "stache")):
            strands.follow(o, skin, fold=0.0046 if o.name[5:].startswith("lash") else 0.0)
    no_fine_shadows(objs)


FINE = tuple(p + k for p in ("andx_", "hecx_", "astx_") for k in ("brow", "lash", "brim", "tear", "baby", "wisp", "hair", "beard", "stache"))


def no_fine_shadows(objs):
    """Brows, lashes, baby hairs, wisps and tears cast no shadow. Their shadows can't be seen, but such fine strands
    overflow Eevee's shadow maps: in shot 10 they took a frame from 7.5 s to 68 s. Nor do hair and beards: side by
    side the picture is the same without, and a 1080p frame takes 8.5 s in place of 12.7."""
    for o in objs:
        if o.name.startswith(FINE):
            o.visible_shadow = False


# ---------------------------------------------------------------- cloth

def collider(E, arms):
    """A coarse body to drape cloth on, with the volume of the hair and the knot at the nape."""
    def f(P):
        d = S.field(P, E, arms)
        d = S.smin(d, S.ellipsoid(P, (0, 1.6, 3.7), (8.3, 9.2, 9.0)), 0.8)
        d = S.smin(d, S.ball(P, (0, 9.8, -1.5), 3.0), 1.5)
        # hips and legs for the skirt to hang on (the sculpt itself stops at the waist)
        Q = P.copy()
        Q[:, 0] = np.abs(Q[:, 0])
        d = S.smin(d, S.ellipsoid(Q, (0, 3.0, -68.0), (14.5, 10.5, 11.0)), 3.0)
        return S.smin(d, S.chain(Q, [(7.5, 3.0, -72.0), (8.5, 2.0, -110.0), (9.0, 4.0, -150.0)], [7.0, 5.0, 4.0]), 3.0)
    P, F = S.nets(f, (-28, -14, -155), (28, 18, 15), 0.7, polish=2)
    ob = S.mesh("andx_collide", P, F)
    md = ob.modifiers.new("collision", "COLLISION")
    ob.collision.thickness_outer, ob.collision.cloth_friction = 0.004, 30.0
    ob.hide_render = True
    return ob


def drape(ob, pin, frames, mass, bend, quality=7, self_col=True, tension=15.0):
    vg = ob.vertex_groups.new(name="pin")
    vg.add([int(i) for i in np.nonzero(pin)[0]], 1.0, "REPLACE")
    cl = ob.modifiers.new("cloth", "CLOTH")
    s = cl.settings
    s.quality, s.mass, s.air_damping = quality, mass, 3.0
    s.tension_stiffness = s.compression_stiffness = tension
    s.shear_stiffness, s.bending_stiffness = tension * 0.35, bend
    s.vertex_group_mass = "pin"
    c = cl.collision_settings
    c.distance_min, c.collision_quality = 0.004, 4
    c.use_self_collision, c.self_distance_min = self_col, 0.003
    cl.point_cache.frame_start, cl.point_cache.frame_end = 1, frames
    for f in range(1, frames + 1):
        bpy.context.scene.frame_set(f)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    ob.modifiers.clear()
    ob.data = me
    ob.vertex_groups.clear()
    bpy.context.scene.frame_set(1)
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    return ob


def sheet(name, G):
    """A grid mesh from points G (n, k, 3) in centimetres, with UVs in centimetres of cloth (first axis, second)."""
    n, k, _ = G.shape
    i, j = np.meshgrid(np.arange(n - 1), np.arange(k - 1), indexing="ij")
    F = np.stack([i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1], -1).reshape(-1, 4)
    return S.mesh(name, G.reshape(-1, 3), F), F


def cloth_uv(ob, uv):
    me = ob.data
    lay = me.uv_layers.new(name="cloth")
    vi = np.zeros(len(me.loops), np.int32)
    me.loops.foreach_get("vertex_index", vi)
    lay.data.foreach_set("uv", uv[vi].reshape(-1).astype(np.float32))


def cloth_material(name, base, shade, bands, weave=14.0, rough=0.82, through=0.0, pleats=0.0):
    """Woven cloth: thread bump, slubs, uneven dye; bands = [(from, to, colour)] in cm from the edge (UV v)."""
    m, b = mat(name, base, rough)
    N, L = m.node_tree.nodes, m.node_tree.links
    uv = N.new("ShaderNodeUVMap")
    uv.uv_map = "cloth"
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(uv.outputs[0], sep.inputs[0])

    def op(kind, a, v):
        n = N.new("ShaderNodeMath")
        n.operation = kind
        for s, x in zip(n.inputs, (a, v)):
            if isinstance(x, (int, float)):
                s.default_value = x
            else:
                L.new(x, s)
        return n.outputs[0]
    ns = N.new("ShaderNodeTexNoise")
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 0.35, 5
    L.new(uv.outputs[0], ns.inputs["Vector"])
    mx = N.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.inputs[6].default_value, mx.inputs[7].default_value = (*S.srgb(base), 1), (*S.srgb(shade), 1)
    L.new(op("MULTIPLY", ns.outputs[0], 0.9), mx.inputs[0])
    col = mx.outputs[2]
    for lo, hi, c in bands:
        k = op("MULTIPLY", op("GREATER_THAN", sep.outputs[1], lo), op("LESS_THAN", sep.outputs[1], hi))
        bx = N.new("ShaderNodeMix")
        bx.data_type = "RGBA"
        L.new(k, bx.inputs[0])
        L.new(col, bx.inputs[6])
        bx.inputs[7].default_value = (*S.srgb(c), 1)
        col = bx.outputs[2]
    L.new(col, b.inputs["Base Color"])
    tw = 2 * math.pi * weave / 2
    warp = op("SINE", op("MULTIPLY", sep.outputs[0], tw), 0)
    weft = op("SINE", op("MULTIPLY", sep.outputs[1], tw), 0)
    h = op("ADD", op("MULTIPLY", op("MULTIPLY", warp, weft), 0.5), op("MULTIPLY", ns.outputs[0], 1.5))
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.25, 0.0006
    L.new(h, bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    if pleats:
        # fine pressed pleats running down the cloth, wandering a little
        wob = op("MULTIPLY", op("SINE", op("MULTIPLY", sep.outputs[1], 0.11), 0), 0.8)
        p = op("ABSOLUTE", op("SINE", op("ADD", op("MULTIPLY", sep.outputs[0], math.pi / pleats), wob), 0), 0)
        b2 = N.new("ShaderNodeBump")
        b2.inputs["Strength"].default_value, b2.inputs["Distance"].default_value = 0.6, 0.003
        L.new(p, b2.inputs["Height"])
        L.new(b2.outputs[0], bp.inputs["Normal"])
    b.inputs["Sheen Weight"].default_value, b.inputs["Sheen Roughness"].default_value = 0.25, 0.5
    b.inputs["Specular IOR Level"].default_value = 0.2
    if through:
        b.inputs["Subsurface Weight"].default_value = through
        b.inputs["Subsurface Scale"].default_value = 0.01
        b.inputs["Subsurface Radius"].default_value = (1, 0.8, 0.6)
    return m


def finish(ob, m, thick=0.0012, levels=2):
    ob.data.materials.append(m)
    so = ob.modifiers.new("solidify", "SOLIDIFY")
    so.thickness, so.offset = thick, 0.0
    ss = ob.modifiers.new("subsurf", "SUBSURF")
    ss.levels = ss.render_levels = levels
    return ob


def veil(E, frames=110):
    """A rectangle of fine wool laid over the crown behind the diadem, falling of its own weight."""
    col = collider(E, True)
    a, b = np.linspace(-72, 72, 144), np.linspace(0, 88, 88)
    A, B = np.meshgrid(a, b, indexing="ij")
    da, db = np.maximum(np.abs(A) - 8, 0), np.maximum(B - 13, 0)
    c60, s60 = math.cos(math.radians(71)), math.sin(math.radians(71))
    drop = np.sqrt((da * s60) ** 2 + (db * s60) ** 2)
    G = np.stack([np.sign(A) * (np.minimum(np.abs(A), 8) + da * c60), -2.2 + np.minimum(B, 13) + db * c60,
                  13.2 - drop - 0.045 * np.minimum(np.abs(A), 8) ** 2 - 0.012 * np.minimum(B, 13) ** 2], -1)
    # a little irregularity, so the folds do not come out mirrored
    far = S.sstep(0, 22, da)
    G[..., 1] += 0.5 * np.sin(A * 0.23 + 1.0) * (da > 0) + 0.3 * np.sin(A * 0.61)
    G[..., 0] += np.sign(A) * far * (1.5 + 1.5 * np.sin(B * 0.62 + 0.04 * A) + 0.5 * np.sin(B * 0.27 + A * 0.05))
    ob, _ = sheet("andx_veil", G)
    pin = ((np.abs(A) < 6.5) & (B < 9)).reshape(-1)
    drape(ob, pin, frames, 0.2, 0.04)
    cloth_uv(ob, np.stack([A.reshape(-1), B.reshape(-1)], 1))
    bpy.data.objects.remove(col)
    m = cloth_material("andx_veilmat", "#e6d8bd", "#c9b491", [(0.5, 2.0, "#7c2430"), (2.4, 2.7, "#b98a3c")], through=0.35)
    return finish(ob, m)


def chiton(E, frames=90):
    """Fine pleated wool hung from a brooch on each shoulder and caught in by a girdle, with slack at the neck."""
    col = collider(E, False)
    seg = 300
    ph = np.linspace(0, 2 * math.pi, seg, endpoint=False)
    rings = [(12.6, 7.0, -19.4), (14.2, 9.2, -25.0), (15.0, 10.6, -31.0), (15.0, 11.5, -38.0), (13.8, 10.5, -45.0),
             (11.0, 8.4, -52.0), (13.5, 10.5, -56.0), (17.0, 13.5, -66.0), (18.5, 14.5, -80.0),
             (20.0, 15.5, -110.0), (22.0, 17.0, -152.0)]          # to the ankles
    z = np.linspace(-19.4, -152.0, 170)
    rz = [-r[2] for r in rings]
    rx, ry = np.interp(-z, rz, [r[0] for r in rings]), np.interp(-z, rz, [r[1] for r in rings])
    cs, sn = np.cos(ph)[:, None], np.sin(ph)[:, None]
    pleat = 1 + 0.055 * np.sin(44 * ph + 0.7 * np.sin(3 * ph))[:, None]
    G = np.stack([rx[None] * cs * pleat, 2.6 + ry[None] * sn * pleat, np.broadcast_to(z, (seg, len(z)))], -1)
    G = np.concatenate([G, G[:1]], 0)
    phi = np.concatenate([ph, [2 * math.pi]])
    Z = np.broadcast_to(z, G.shape[:2])
    edge = np.abs(np.cos(phi))[:, None] + 0 * Z
    # the shoulders: gather the cloth beside each brooch onto the body
    top = (edge > 0.94) & (Z > -19.6)
    # drop the points that would be cut away at the armholes by simply not making those faces
    ob, F = sheet("andx_chiton", G)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    uvl = bm.verts.layers.float_vector.new("cuv")
    bm.verts.ensure_lookup_table()
    nk = G.shape[1]
    for i, v in enumerate(bm.verts):
        v[uvl] = (phi[i // nk] * 14.0, (i % nk) * (z[0] - z[1]), 0)
    dead = []
    for f in bm.faces:
        c = f.calc_center_median()
        cz = (c.z - S.EYE_Z) * 100
        if -33.5 < cz < -20.6 and abs(c.x) * 100 > 12.6:
            dead.append(f)
    bmesh.ops.delete(bm, geom=dead, context="FACES")
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    bm.to_mesh(ob.data)
    bm.free()
    me = ob.data
    co = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    zc, xc, yc = (co[:, 2] - S.EYE_Z) * 100, co[:, 0] * 100, (co[:, 1] - S.EYE_Y) * 100
    shoulder = (zc > -19.8) & (np.abs(xc) > 11.3)
    girdle = np.abs(zc + 52.0) < 0.5
    cuv = np.zeros(len(me.vertices) * 3, np.float32)
    me.attributes["cuv"].data.foreach_get("vector", cuv)
    drape(ob, shoulder | girdle, frames, 0.16, 0.08, self_col=False)
    cloth_uv(ob, cuv.reshape(-1, 3)[:, :2])
    bpy.data.objects.remove(col)
    m = cloth_material("andx_chitonmat", "#2b477a", "#14264a", [(0.5, 1.1, "#a07a42"), (1.4, 1.55, "#a07a42")],
                       rough=0.75, pleats=1.1)
    finish(ob, m)
    gold = bpy.data.materials.get("andx_gold") or mat("andx_gold", "#c48a35", 0.24, 1.0)[0]
    pins = []
    for sx in (1, -1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.011,
                                             location=S.to_world(np.array([(sx * 12.0, 0.6, -19.6)]))[0])
        o = bpy.context.object
        o.name, o.scale = f"andx_pin{sx}", (1, 0.45, 1)
        o.data.materials.append(gold)
        o.data.polygons.foreach_set("use_smooth", np.ones(len(o.data.polygons), bool))
        pins.append(o)
    return ob


def cloth(E):
    return [chiton(E), veil(E)]
