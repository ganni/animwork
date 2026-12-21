"""Pass 1: the black-figure frieze, Hector and Andromache at the Scaean Gate (Iliad 6).

A flat cut-out puppet scene rendered orthographically. The image wraps once around
the amphora in pass 2, so its width is the vase's full circumference.

  blender -b -P scripts/frieze.py -- --still 100,250,360   crop previews of frames
  blender -b -P scripts/frieze.py -- --full 360            whole frieze, half size
  blender -b -P scripts/frieze.py -- --anim                every frame, full size
"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    if name in argv:
        i = argv.index(name)
        if i + 1 < len(argv) and not argv[i + 1].startswith("--"):
            return argv[i + 1]
        return True
    return default


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, FRAMES = 24, 720
W, ZMIN, ZMAX = 7.2, -0.12, 1.48          # frieze extent in scene units
PX = 800                                    # pixels per unit at full size


def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


COL = dict(clay=lin("#c56a3d"), black=lin("#1d1714"), white=lin("#efe5cf"), red=lin("#8c3024"))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
ROT = (math.pi / 2, 0, 0)   # curve space XY -> scene XZ
_mats = {}


def material(c):
    if c not in _mats:
        m = bpy.data.materials.new(c)
        m.diffuse_color = COL[c]
        _mats[c] = m
    return _mats[c]


def _link(ob, parent, depth, x=0.0, z=0.0):
    scene.collection.objects.link(ob)
    if parent is not None:
        ob.parent = parent
    ob.location = (x, depth, z)
    ob.rotation_euler = ROT
    return ob


def shape(pts, color, parent=None, depth=0.0, name="shape", outline=False):
    """Filled closed shape. A point (x, z, 'c') is a sharp corner, others are smooth.
    outline incises the contour, as painters did where black overlaps black."""
    if outline:
        width = 0.004 if outline is True else outline
        line(pts, parent=parent, depth=depth - 0.0012, width=width, cyclic=True)
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.fill_mode, cu.resolution_u = "2D", "BOTH", 12
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    sp.use_cyclic_u = True
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = (p[0], p[1], 0)
        bp.handle_left_type = bp.handle_right_type = "VECTOR" if len(p) > 2 else "AUTO"
    ob = bpy.data.objects.new(name, cu)
    ob.data.materials.append(material(color))
    return _link(ob, parent, depth)


def line(pts, color="clay", parent=None, depth=-0.0015, width=0.0065, smooth=True,
         cyclic=False, name="line"):
    """Stroke of constant width: incisions (clay on black) or painted lines."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", width / 2, 1
    cu.resolution_u, cu.use_fill_caps = 10, True
    if smooth:
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(len(pts) - 1)
        for bp, p in zip(sp.bezier_points, pts):
            bp.co = (p[0], p[1], 0)
            bp.handle_left_type = bp.handle_right_type = "VECTOR" if len(p) > 2 else "AUTO"
    else:
        sp = cu.splines.new("POLY")
        sp.points.add(len(pts) - 1)
        for pt, p in zip(sp.points, pts):
            pt.co = (p[0], p[1], 0, 1)
    sp.use_cyclic_u = cyclic
    ob = bpy.data.objects.new(name, cu)
    ob.data.materials.append(material(color))
    _link(ob, parent, depth)
    ob.scale = (1, 1, 0.05)      # flatten the tube so it never pokes through other layers
    return ob


def circ(cx, cz, r, n=10, rz=None):
    rz = r if rz is None else rz
    return [(cx + r * math.cos(2 * math.pi * i / n), cz + rz * math.sin(2 * math.pi * i / n)) for i in range(n)]


def text(body, x, z, size, angle=0.0, depth=-0.001):
    cu = bpy.data.curves.new("txt", "FONT")
    cu.body, cu.size, cu.align_x, cu.space_character = body, size, "CENTER", 1.15
    ob = bpy.data.objects.new("txt", cu)
    ob.data.materials.append(material("black"))
    _link(ob, None, depth, x, z)
    ob.rotation_euler = (math.pi / 2, -math.radians(angle), 0)
    return ob


def lerp_poly(poly, s):
    """Point at fraction s along a polyline."""
    segs = [math.dist(a, b) for a, b in zip(poly, poly[1:])]
    d = s * sum(segs)
    for (a, b), L in zip(zip(poly, poly[1:]), segs):
        if d <= L:
            u = d / L
            return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        d -= L
    return poly[-1]


# ---------------------------------------------------------------- puppet parts
PARTS = {}


def part(name, depth, scale_x=1):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = 0.02
    scene.collection.objects.link(e)
    e.scale = (scale_x, 1, 1)
    PARTS[name] = dict(ob=e, depth=depth)
    return e


# Andromache, facing right. Authored coordinates face right; Hector is mirrored.
A_L1, A_LF, A_L2 = 0.14, 0.13, 0.165
H_L1, H_LF, H_L2 = 0.16, 0.15, 0.185


def build_andromache():
    legs = part("A_legs", -0.13)
    shape([(-0.105, 0.0, "c"), (0.095, 0.0, "c"), (0.09, 0.06), (0.078, 0.2), (0.075, 0.36),
           (0.07, 0.53), (-0.07, 0.53), (-0.08, 0.36), (-0.09, 0.2), (-0.10, 0.06)], "black", legs)
    shape([(0.07, 0.0, "c"), (0.142, 0.0, "c"), (0.136, 0.014), (0.10, 0.03), (0.07, 0.032)], "white", legs, 0.002)
    shape([(-0.105, 0.0, "c"), (0.095, 0.0, "c"), (0.093, 0.045, "c"), (-0.103, 0.045, "c")], "red", legs, -0.001)
    line([(-0.103, 0.05), (0.093, 0.05)], parent=legs, smooth=False)
    for i in range(7):                       # meander-ish hem: little squares
        x = -0.088 + i * 0.029
        line([(x, 0.012), (x, 0.033), (x + 0.014, 0.033), (x + 0.014, 0.012)], "black", legs, -0.002,
             0.004, smooth=False)
    for x0, x1 in ((-0.065, -0.05), (-0.035, -0.025), (0.0, 0.0), (0.035, 0.03), (0.062, 0.05)):
        line([(x0, 0.06), (x0 * 0.98, 0.25), (x1, 0.5)], parent=legs)
    for i, z in enumerate((0.13, 0.22, 0.31, 0.40)):    # rosettes of white dots
        for x in (-0.05, 0.015) if i % 2 else (-0.02, 0.045):
            for p in circ(x, z, 0.012, 4):
                shape(circ(p[0], p[1], 0.0045, 6), "white", legs, -0.002)

    torso = part("A_torso", -0.135)
    shape([(-0.072, 0.0), (0.072, 0.0), (0.068, 0.08), (0.075, 0.17), (0.07, 0.215), (0.045, 0.27),
           (0.02, 0.305), (-0.025, 0.305), (-0.055, 0.28), (-0.07, 0.2), (-0.075, 0.09)], "black", torso)
    shape([(-0.074, 0.05), (0.0, 0.11), (0.06, 0.2), (0.045, 0.262), (-0.03, 0.298), (-0.06, 0.27),
           (-0.077, 0.15)], "red", torso, -0.001)
    for k in range(4):
        line([(-0.07 + k * 0.01, 0.07 + k * 0.03), (0.0 + k * 0.01, 0.14 + k * 0.035),
              (0.04 + k * 0.005, 0.21 + k * 0.012)], parent=torso, depth=-0.002, width=0.004)
    line([(-0.072, 0.025), (0.072, 0.025)], parent=torso, smooth=False)

    head = part("A_head", -0.14)
    shape([(-0.025, -0.02), (0.026, -0.02), (0.03, 0.02), (0.045, 0.035), (0.05, 0.048), (0.056, 0.055),
           (0.053, 0.062), (0.069, 0.082, "c"), (0.056, 0.094), (0.053, 0.114), (0.03, 0.13), (-0.02, 0.12),
           (-0.03, 0.06)], "white", head)
    shape([(0.047, 0.117), (0.03, 0.143), (-0.01, 0.153), (-0.05, 0.137), (-0.07, 0.095), (-0.08, 0.03),
           (-0.088, -0.04), (-0.078, -0.08, "c"), (-0.05, -0.04), (-0.034, 0.02), (-0.018, 0.058),
           (0.0, 0.083), (0.022, 0.099), (0.04, 0.104)], "black", head, -0.001, outline=True)
    line([(0.045, 0.124), (0.0, 0.142), (-0.048, 0.13)], "red", head, -0.002, 0.008)
    for k in range(3):
        line([(-0.05 - k * 0.008, 0.1), (-0.062 - k * 0.008, 0.02), (-0.066 - k * 0.006, -0.05)],
             parent=head, depth=-0.002, width=0.0035)
    shape([(0.027, 0.088), (0.039, 0.094), (0.05, 0.089, "c"), (0.038, 0.084)], "black", head, -0.002)
    line([(0.029, 0.101), (0.052, 0.099)], "black", head, -0.002, 0.003)
    line([(0.044, 0.053), (0.054, 0.055)], "black", head, -0.002, 0.003)
    shape(circ(0.004, 0.062, 0.007, 8), "red", head, -0.003)

    for side, d in (("n", -0.16), ("f", -0.115)):
        ua = part(f"A_uarm_{side}", d)
        shape([(-0.02, 0.0), (0.0, 0.024), (0.07, 0.02), (0.14, 0.014), (0.152, 0.0), (0.14, -0.014),
               (0.07, -0.018), (0.0, -0.024)], "white", ua)
        shape([(-0.026, 0.0), (0.0, 0.029), (0.05, 0.027), (0.062, 0.0), (0.05, -0.027), (0.0, -0.029)],
              "black", ua, -0.001, outline=True)
        fa = part(f"A_farm_{side}", d - 0.002)
        shape([(-0.012, 0.0), (0.0, 0.014), (0.13, 0.010), (0.145, 0.016), (0.165, 0.017), (0.19, 0.008),
               (0.193, 0.0), (0.175, -0.009), (0.15, -0.011), (0.13, -0.009), (0.0, -0.014)], "white", fa)
        line([(0.128, 0.011), (0.128, -0.009)], "black", fa, -0.001, 0.0025, smooth=False)


def build_hector():
    legs = part("H_legs", -0.045, -1)
    shape([(0.08, 0.50), (0.105, 0.40), (0.11, 0.29), (0.13, 0.17), (0.15, 0.06), (0.18, 0.03),
           (0.225, 0.008, "c"), (0.225, 0.0, "c"), (0.12, 0.0, "c"), (0.11, 0.03), (0.115, 0.08), (0.10, 0.14),
           (0.07, 0.21), (0.065, 0.27), (0.035, 0.37), (-0.02, 0.47), (0.0, 0.52)], "black", legs, -0.008,
          outline=True)
    shape([(0.05, 0.50), (0.02, 0.40), (-0.015, 0.28), (-0.05, 0.17), (-0.085, 0.07), (-0.07, 0.035),
           (-0.025, 0.008, "c"), (-0.025, 0.0, "c"), (-0.13, 0.0, "c"), (-0.14, 0.03), (-0.125, 0.08),
           (-0.11, 0.15), (-0.095, 0.21), (-0.075, 0.27), (-0.06, 0.37), (-0.05, 0.47), (-0.03, 0.52)],
          "black", legs, 0.008)
    # greaves and knees
    line([(0.075, 0.305), (0.095, 0.285), (0.112, 0.295)], parent=legs, depth=-0.0095)
    line([(0.068, 0.24), (0.09, 0.15), (0.115, 0.075)], parent=legs, depth=-0.0095)
    line([(0.112, 0.07), (0.15, 0.065)], parent=legs, depth=-0.0095)
    line([(-0.07, 0.29), (-0.045, 0.27), (-0.02, 0.285)], parent=legs, depth=0.0065)
    line([(-0.085, 0.23), (-0.08, 0.15), (-0.11, 0.08)], parent=legs, depth=0.0065)

    torso = part("H_torso", -0.065, -1)
    shape([(-0.068, -0.02), (0.065, -0.02), (0.062, 0.05), (0.075, 0.14), (0.098, 0.235), (0.085, 0.29),
           (0.04, 0.335), (0.022, 0.36), (-0.025, 0.36), (-0.055, 0.32), (-0.075, 0.25), (-0.074, 0.13),
           (-0.063, 0.05)], "black", torso)
    shape([(-0.072, 0.01), (0.07, 0.01), (0.085, -0.08), (0.095, -0.13, "c"), (-0.095, -0.13, "c"),
           (-0.085, -0.07)], "red", torso, 0.004)
    for x in (-0.06, -0.03, 0.0, 0.03, 0.06):
        line([(x * 0.9, -0.02), (x * 1.15, -0.125)], parent=torso, depth=0.0035, smooth=False)
    line([(-0.07, -0.005), (0.0, -0.012), (0.066, -0.005)], parent=torso)
    line([(0.0, 0.2), (0.05, 0.25), (0.096, 0.235)], parent=torso)
    line([(-0.05, 0.325), (-0.005, 0.27), (0.04, 0.245)], parent=torso)
    line([(0.0, 0.06), (0.03, 0.12), (0.03, 0.19)], parent=torso)
    sp = [(0.045 + 0.022 * (1 - u) * math.cos(6 * u), 0.17 + 0.022 * (1 - u) * math.sin(6 * u))
          for u in [i / 14 for i in range(15)]]
    line(sp, parent=torso, width=0.005)
    # shield slung on his back (Il. 6.117: its rim struck his neck and ankles)
    shape(circ(-0.085, 0.14, 0.18, 24), "red", torso, 0.046)
    shape(circ(-0.085, 0.14, 0.158, 24), "black", torso, 0.045)
    line(circ(-0.085, 0.14, 0.14, 24), parent=torso, depth=0.0445, cyclic=True)
    shape(circ(-0.085, 0.14, 0.04, 12), "white", torso, 0.0445)
    line(circ(-0.085, 0.14, 0.022, 10), "black", torso, 0.0442, 0.004, cyclic=True)

    head = part("H_head", -0.075, -1)
    shape([(-0.035, -0.015), (0.03, -0.015), (0.04, 0.0), (0.072, 0.015, "c"), (0.06, 0.04), (0.064, 0.055),
           (0.06, 0.065), (0.079, 0.085, "c"), (0.06, 0.104), (0.055, 0.13), (0.02, 0.155), (-0.03, 0.152),
           (-0.06, 0.12), (-0.072, 0.05), (-0.075, -0.03, "c"), (-0.045, 0.0)], "black", head, outline=True)
    line([(0.028, 0.092), (0.04, 0.097), (0.052, 0.092), (0.04, 0.088)], parent=head, width=0.004, cyclic=True)
    line([(0.06, 0.066), (0.045, 0.062), (0.032, 0.075)], parent=head, width=0.004)
    line([(0.036, 0.075), (0.026, 0.035), (0.04, 0.008)], parent=head, width=0.004)
    line([(0.052, 0.128), (0.0, 0.112), (-0.04, 0.07), (-0.055, -0.01)], parent=head, width=0.004)
    line(circ(-0.008, 0.08, 0.012, 8), parent=head, width=0.004, cyclic=True)

    # once the helmet is on the altar its crest goes behind Hector, so it doesn't cover him
    helmet = part("helmet", -0.08, -1)
    shape([(-0.058, 0.015, "c"), (-0.074, 0.06), (-0.074, 0.11), (-0.042, 0.162), (0.01, 0.174),
           (0.052, 0.157), (0.073, 0.116), (0.075, 0.096), (0.09, 0.07, "c"), (0.074, 0.066), (0.071, 0.045),
           (0.079, 0.008, "c"), (0.035, -0.002), (0.012, 0.02), (-0.016, 0.052, "c"), (-0.032, 0.02)],
          "black", helmet, outline=True)
    shape([(0.024, 0.103), (0.048, 0.113), (0.07, 0.104, "c"), (0.048, 0.094)], "clay", helmet, -0.001)
    shape(circ(0.05, 0.103, 0.006, 8), "black", helmet, -0.002)
    line([(-0.07, 0.095), (0.0, 0.115), (0.07, 0.117)], parent=helmet)
    line([(0.07, 0.09), (0.045, 0.072), (0.03, 0.035), (0.04, 0.004)], parent=helmet)
    line([(-0.056, 0.02), (-0.03, 0.03), (-0.015, 0.06)], parent=helmet)
    shape([(-0.01, 0.165, "c"), (0.01, 0.165, "c"), (0.008, 0.192, "c"), (-0.008, 0.192, "c")], "black",
          helmet, 0.001)

    crest = part("crest", lambda t: -0.078 if t < OFFSET + 258 else -0.014, -1)
    outer = [(0.025, 0.0), (0.065, 0.05), (0.04, 0.11), (-0.03, 0.137), (-0.12, 0.112), (-0.2, 0.045),
             (-0.232, -0.025)]
    inner = [(-0.02, 0.0), (-0.01, 0.04), (-0.04, 0.07), (-0.10, 0.062), (-0.17, 0.022), (-0.232, -0.025)]
    shape([outer[0], outer[1], outer[2], outer[3], outer[4], outer[5], (*outer[6], "c")] + inner[::-1][1:],
          "red", crest)
    for i in range(1, 14):
        s = i / 14
        line([lerp_poly(inner, s), lerp_poly(outer, s)], "black", crest, -0.001, 0.005, smooth=False)
    line(outer[:-1], "black", crest, -0.0012, 0.006)

    for side, d in (("n", -0.2), ("f", -0.03)):
        ua = part(f"H_uarm_{side}", d, -1)
        shape([(-0.03, 0.0), (-0.01, 0.031), (0.08, 0.029), (0.16, 0.02), (0.176, 0.0), (0.16, -0.02),
               (0.08, -0.026), (0.0, -0.034)], "black", ua, outline=True)
        line([(0.03, 0.02), (0.1, 0.014)], parent=ua, width=0.004)
        fa = part(f"H_farm_{side}", d - 0.002, -1)
        shape([(-0.015, 0.0), (0.0, 0.022), (0.08, 0.022), (0.15, 0.014), (0.163, 0.02), (0.172, 0.031),
               (0.181, 0.022), (0.205, 0.016), (0.215, 0.004), (0.205, -0.012), (0.17, -0.016),
               (0.15, -0.013), (0.07, -0.02), (0.0, -0.02)], "black", fa, outline=True)
        line([(0.148, 0.013), (0.148, -0.012)], parent=fa, width=0.0035, smooth=False)


def build_child():
    body = part("child", -0.145)
    shape([(-0.03, 0.0), (0.02, -0.01), (0.065, -0.01), (0.075, -0.06), (0.085, -0.078), (0.116, -0.08, "c"),
           (0.112, -0.07), (0.095, -0.062), (0.098, 0.005), (0.08, 0.025), (0.045, 0.035), (0.048, 0.08),
           (0.04, 0.115), (0.03, 0.14), (0.045, 0.155), (0.055, 0.168), (0.061, 0.18, "c"), (0.05, 0.2),
           (0.02, 0.225), (-0.025, 0.205), (-0.025, 0.155), (-0.035, 0.12), (-0.038, 0.05)], "black", body,
          outline=0.0065)    # thicker, so he reads against his mother's black dress
    line([(0.03, 0.184), (0.04, 0.188), (0.046, 0.184)], parent=body, width=0.0035)
    line([(0.045, 0.205), (0.005, 0.2), (-0.018, 0.17)], parent=body, width=0.0035)
    line([(0.07, 0.025), (0.06, 0.0)], parent=body, width=0.0035)
    arm = part("child_arm", -0.147)
    shape([(-0.012, 0.0), (0.0, 0.014), (0.07, 0.01), (0.085, 0.013), (0.096, 0.0), (0.085, -0.01),
           (0.0, -0.013)], "black", arm, outline=0.0055)


def build_static():
    # bands: ground line, lower border, meander above
    line([(-W / 2, -0.004), (W / 2, -0.004)], "black", width=0.014, smooth=False, depth=-0.001)
    line([(-W / 2, -0.075), (W / 2, -0.075)], "black", width=0.008, smooth=False, depth=-0.001)
    for i in range(96):
        x = -W / 2 + (i + 0.5) * W / 96
        shape(circ(x, -0.04, 0.009, 8), "black", depth=-0.001)
    u, z0 = 0.03, 1.30
    cell = [(0, 0), (0, 4), (4, 4), (4, 1), (2, 1), (2, 2), (3, 2), (3, 3), (1, 3), (1, 0)]
    pts = []
    for i in range(48):
        x0 = -W / 2 + i * 5 * u
        pts += [(x0 + a * u, z0 + b * u) for a, b in cell]
    pts.append((W / 2, z0))
    line(pts, "black", width=0.009, smooth=False, depth=-0.001)
    line([(-W / 2, 1.285), (W / 2, 1.285)], "black", width=0.008, smooth=False, depth=-0.001)
    line([(-W / 2, 1.44), (W / 2, 1.44)], "black", width=0.008, smooth=False, depth=-0.001)

    # Scaean Gate
    x0, x1, top = -0.98, -0.52, 1.08
    tower = [(x0, 0.0, "c"), (x1, 0.0, "c"), (x1, top, "c")]
    mw, gap = 0.07, (x1 - x0 - 4 * 0.07) / 3
    x = x1
    for k in range(4):
        tower += [(x, top + 0.08, "c"), (x - mw, top + 0.08, "c")]
        x -= mw
        if k < 3:
            tower += [(x, top, "c"), (x - gap, top, "c")]
            x -= gap
    tower += [(x0, top, "c")]
    shape(tower, "black", depth=-0.002)
    line([(x0, 1.02), (x1, 1.02)], "red", depth=-0.003, width=0.022, smooth=False)
    for r, z in enumerate([0.09 * k for k in range(0, 11)]):
        if z > 0:
            line([(x0, z), (x1, z)], depth=-0.003, width=0.004, smooth=False)
        for k in range(5):
            xx = x0 + 0.05 + k * 0.1 + (0.05 if r % 2 else 0)
            if xx < x1 and z + 0.09 < 1.01:
                line([(xx, z), (xx, z + 0.09)], depth=-0.003, width=0.004, smooth=False)
    arch = [(-0.84, 0.0, "c"), (-0.64, 0.0, "c"), (-0.64, 0.56, "c")]
    arch += [(-0.74 + 0.1 * math.cos(a), 0.56 + 0.1 * math.sin(a)) for a in [math.pi * k / 6 for k in range(1, 6)]]
    arch += [(-0.84, 0.56, "c")]
    shape(arch, "clay", depth=-0.004)
    shape([(-0.84, 0.0, "c"), (-0.765, 0.03, "c"), (-0.765, 0.58, "c"), (-0.84, 0.56, "c")], "black", depth=-0.005)
    for z in (0.12, 0.3, 0.48):
        shape(circ(-0.79, z, 0.007, 6), "white", depth=-0.006)

    # altar where Hector lays down his helmet; it stands behind him so his legs stay readable
    ax = ALTAR_X - 0.03
    shape([(x + ax, z, "c") for x, z in [(-0.04, 0.0), (0.10, 0.0), (0.10, 0.39), (0.118, 0.39), (0.118, 0.44),
                                         (-0.058, 0.44), (-0.058, 0.39), (-0.04, 0.39)]], "black", depth=-0.01)
    line([(-0.056 + ax, 0.415), (0.116 + ax, 0.415)], "red", depth=-0.011, width=0.02, smooth=False)
    for z in (0.37, 0.03):
        line([(-0.04 + ax, z), (0.1 + ax, z)], depth=-0.011, width=0.004, smooth=False)
    for cx in (-0.04 + ax, 0.10 + ax):
        line([(cx + 0.012 * math.cos(a) * (1 - a / 12), 0.415 + 0.012 * math.sin(a) * (1 - a / 12))
              for a in [i * 0.6 for i in range(16)]], "black", depth=-0.012, width=0.004)

    # Hector's spear planted behind him
    line([(0.64, 0.0), (0.585, 1.17)], "black", width=0.011, smooth=False, depth=-0.012)
    shape([(0.585, 1.16), (0.6, 1.2), (0.582, 1.265, "c"), (0.568, 1.2)], "black", depth=-0.012)
    shape([(0.64, 0.0, "c"), (0.648, 0.04, "c"), (0.636, 0.04, "c")], "black", depth=-0.012)

    # inscriptions in the Attic alphabet, as painters labelled their figures
    text("ΗΕΚΤΟΡ", 0.50, 1.04, 0.055, angle=-90)
    text("ΑΝΔΡΟΜΑΧΕ", -0.40, 0.84, 0.05, angle=-90)

    # palmette-lotus chain on the rest of the circumference
    period = 0.535
    xs = [3.3325 - period * k for k in range(5)][::-1] + [3.8675 + period * k for k in range(5)]
    for k, x in enumerate(xs):
        xw = x - W if x > W / 2 else x
        (palmette if k % 2 == 0 else lotus)(xw)
    for a, b in zip(xs, xs[1:]):
        for off in ((0.0, -W) if a < W / 2 < b else ((-W,) if a > W / 2 else (0.0,))):
            line([(a + off, 0.27), ((a + b) / 2 + off, 0.12), (b + off, 0.27)], "black", width=0.007, depth=-0.001)


def palmette(x):
    b = (x, 0.30)
    n = 9
    for i in range(n):
        ang = math.radians(18 + 144 * i / (n - 1))
        L = 0.17 + 0.07 * math.sin(ang)
        d, nn = (math.cos(ang), math.sin(ang)), (-math.sin(ang), math.cos(ang))
        p = lambda s, w: (b[0] + d[0] * s + nn[0] * w, b[1] + d[1] * s + nn[1] * w)
        shape([(*p(0.045, 0), "c"), p(0.045 + 0.6 * L, 0.02), p(0.045 + L, 0), p(0.045 + 0.6 * L, -0.02)],
              "black" if i % 2 == 0 else "red", depth=-0.001)
    shape(circ(b[0], b[1], 0.045, 14, 0.035), "black", depth=-0.002)
    shape(circ(b[0], b[1] + 0.005, 0.016, 10), "red", depth=-0.003)
    for sgn in (-1, 1):
        line([(x + sgn * 0.03, 0.27)] + [(x + sgn * (0.07 + 0.03 * math.cos(t)), 0.22 + 0.03 * math.sin(t))
                                         for t in [math.pi * (1 - k / 6) * (1 if sgn > 0 else -1) for k in range(7)]],
             "black", width=0.006, depth=-0.001)


def lotus(x):
    shape([(x - 0.03, 0.27, "c"), (x + 0.03, 0.27, "c"), (x + 0.025, 0.33), (x, 0.36), (x - 0.025, 0.33)],
          "black", depth=-0.002)
    shape([(x - 0.018, 0.33), (x, 0.36, "c"), (x + 0.018, 0.33), (x + 0.02, 0.45), (x, 0.6, "c"),
           (x - 0.02, 0.45)], "red", depth=-0.001)
    for sgn in (-1, 1):
        shape([(x + sgn * 0.02, 0.33, "c"), (x + sgn * 0.06, 0.38), (x + sgn * 0.1, 0.48, "c"),
               (x + sgn * 0.05, 0.43), (x + sgn * 0.015, 0.36)], "black", depth=-0.0015)
    line([(x - 0.03, 0.30), (x + 0.03, 0.30)], depth=-0.003, width=0.004, smooth=False)


# ---------------------------------------------------------------- animation
def rad(d):
    return math.radians(d)


def ease(s):
    s = min(1.0, max(0.0, s))
    return s * s * (3 - 2 * s)


def track(keys):
    """Monotone cubic through (frame, value) keys: smooth, never overshoots, flat at the ends."""
    xs, ys = [k[0] for k in keys], [k[1] for k in keys]
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            m[i] = 2 / (1 / d[i - 1] + 1 / d[i])

    def f(t):
        if t <= xs[0]:
            return ys[0]
        if t >= xs[-1]:
            return ys[-1]
        i = max(j for j in range(n - 1) if xs[j] <= t)
        h = xs[i + 1] - xs[i]
        s = (t - xs[i]) / h
        h00, h10 = 2 * s ** 3 - 3 * s ** 2 + 1, s ** 3 - 2 * s ** 2 + s
        h01, h11 = -2 * s ** 3 + 3 * s ** 2, s ** 3 - s ** 2
        return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return f


def rot(a, v):
    c, s = math.cos(a), math.sin(a)
    return (c * v[0] - s * v[1], s * v[0] + c * v[1])


def xf_point(T, v):
    x, z, a, f = T
    r = rot(a, (f * v[0], v[1]))
    return (x + r[0], z + r[1])


def xf_child(T, joint, la, f=None):
    px, pz = xf_point(T, joint)
    return (px, pz, T[2] + T[3] * la, T[3] if f is None else f)


def inv_point(T, w):
    x, z, a, f = T
    d = rot(-a, (w[0] - x, w[1] - z))
    return (f * d[0], d[1])


def ik(T, shoulder, L1, L2, target):
    q = inv_point(T, target)
    dx, dy = q[0] - shoulder[0], q[1] - shoulder[1]
    D = max(abs(L1 - L2) + 1e-3, min(L1 + L2 - 1e-4, math.hypot(dx, dy)))
    t2 = math.acos(max(-1.0, min(1.0, (D * D - L1 * L1 - L2 * L2) / (2 * L1 * L2))))
    t1 = math.atan2(dy, dx) - math.atan2(L2 * math.sin(t2), L1 + L2 * math.cos(t2))
    return t1, t2


def segment(keys, t):
    if t <= keys[0][0]:
        return keys[0][1], keys[0][1], 0.0
    for (f0, a), (f1, b) in zip(keys, keys[1:]):
        if t <= f1:
            return a, b, ease((t - f0) / (f1 - f0))
    return keys[-1][1], keys[-1][1], 0.0


def free_xf(spec, X, f):
    if spec[0] == "attach":
        return xf_child(X[spec[1]], (spec[2], spec[3]), rad(spec[4]), f)
    return (spec[1], spec[2], rad(spec[3]), f)


def eval_free(keys, t, X, f):
    a, b, s = segment(keys, t)
    A, B = free_xf(a, X, f), free_xf(b, X, f)
    return tuple(A[i] + (B[i] - A[i]) * s for i in range(3)) + (f,)


def target_pt(spec, X):
    if spec[0] == "world":
        return spec[1], spec[2]
    return xf_point(X[spec[1]], (spec[2], spec[3]))


def eval_target(keys, t, X):
    a, b, s = segment(keys, t)
    A, B = target_pt(a, X), target_pt(b, X)
    return (A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * s)


def breath(t, amp, period_s):
    return amp * math.sin(2 * math.pi * t / (period_s * FPS))


# -- the performance: frame keys at 24 fps --------------------------------
# Keys are in story frames; the story starts OFFSET frames into the film so the title can play first.
# Moves carry anticipation (a small counter-move first) and overshoot (past the mark, then settle).
OFFSET, STORY_END = 72, 528
A_TORSO = track([(0, 0), (100, 0), (108, 4), (150, 0), (300, -6), (322, -5), (340, 0), (360, 3), (395, -2),
                 (412, -6), (430, -3), (460, -1), (528, -1)])
A_HEAD = track([(0, -5), (100, -3), (108, -8), (200, -3), (320, -3), (345, 7), (385, 4), (420, -4), (455, 6),
                (500, 8), (528, 7)])
H_TORSO = track([(0, 0), (60, 0), (72, 2.5), (100, -14), (106, -15), (114, -7), (128, -9), (145, -3), (165, 0),
                 (190, 0), (215, 3), (238, -12), (258, -22), (272, -22), (292, -8), (300, -6), (312, -17),
                 (322, -14), (334, -18), (348, 6), (356, 4), (364, -1), (380, -4), (412, -16), (425, -14),
                 (450, -15), (528, -15)])
H_HEAD = track([(0, 0), (90, -6), (106, -6), (112, 5), (128, 1), (150, 0), (262, -6), (280, 10), (295, 0),
                (350, 15), (358, 13), (372, -6), (390, -4), (420, -6), (455, -9), (528, -9)])
# at the flinch the arm goes up past his mother's chin, dark against her white face
CHILD_ARM = track([(0, -70), (100, -60), (105, 84), (112, 70), (125, 78), (165, -50), (300, -60), (330, 40),
                   (350, 90), (358, 75), (372, 30), (400, -40), (430, -70), (528, -70)])

HOLD_A = ("attach", "A_torso", 0.115, 0.07, 0)
OFFER = ("attach", "A_torso", 0.135, 0.068, -4)
# the flinch is a lean back with an arm thrown up; he stays in front of her so he reads against the clay
CHILD_KEYS = [(0, HOLD_A), (100, HOLD_A), (106, ("attach", "A_torso", 0.094, 0.10, 26)),
              (116, ("attach", "A_torso", 0.10, 0.095, 18)), (140, ("attach", "A_torso", 0.105, 0.085, 10)),
              (170, HOLD_A), (300, OFFER), (322, OFFER), (334, ("world", 0.02, 0.70, 0)),
              (350, ("world", 0.06, 0.99, -7)), (358, ("world", 0.06, 0.95, -4)), (372, ("world", 0.10, 0.77, 6)),
              (388, ("world", 0.04, 0.72, 0)), (410, OFFER), (420, OFFER), (445, HOLD_A), (528, HOLD_A)]
WORN = ("attach", "H_head", 0.0, 0.0, 0)
ALTAR_X = 0.0
ON_ALTAR = ("world", ALTAR_X, 0.445, 0)
HELMET_KEYS = [(0, WORN), (200, WORN), (210, ("attach", "H_head", 0.0, -0.008, 0)),
               (222, ("attach", "H_head", 0.0, 0.08, 0)), (240, ("world", 0.08, 0.74, 0)),
               (255, ("world", ALTAR_X, 0.437, 0)), (262, ON_ALTAR), (528, ON_ALTAR)]

H_REST_N, H_REST_F = ("part", "H_torso", 0.035, 0.0), ("part", "H_torso", -0.02, 0.02)
H_NEAR = [(0, H_REST_N), (60, H_REST_N), (98, ("obj", "child", 0.12, 0.12)), (108, ("obj", "child", 0.17, 0.11)),
          (140, ("part", "H_torso", 0.10, 0.08)), (165, H_REST_N), (185, ("obj", "helmet", 0.01, 0.075)),
          (262, ("obj", "helmet", 0.01, 0.075)), (275, ("part", "H_torso", 0.12, 0.05)),
          (295, ("part", "H_torso", 0.06, 0.06)), (312, ("obj", "child", 0.03, 0.10)),
          (322, ("obj", "child", 0.0, 0.09)), (420, ("obj", "child", 0.0, 0.09)),
          (432, ("part", "H_torso", 0.10, 0.06)), (455, ("part", "A_head", 0.035, 0.045)),
          (528, ("part", "A_head", 0.035, 0.045))]
H_FAR = [(0, H_REST_F), (60, H_REST_F), (98, ("obj", "child", 0.11, 0.16)), (108, ("obj", "child", 0.16, 0.15)),
         (140, ("part", "H_torso", 0.08, 0.10)), (165, H_REST_F), (185, ("obj", "helmet", -0.03, 0.09)),
         (262, ("obj", "helmet", -0.03, 0.09)), (275, ("part", "H_torso", 0.1, 0.07)),
         (295, ("part", "H_torso", 0.04, 0.07)), (312, ("obj", "child", 0.04, 0.13)),
         (322, ("obj", "child", 0.01, 0.115)), (420, ("obj", "child", 0.01, 0.115)),
         (440, H_REST_F), (528, H_REST_F)]
A_GRIP_N, A_GRIP_F = ("obj", "child", 0.045, -0.005), ("obj", "child", -0.032, 0.08)
A_NEAR = [(0, A_GRIP_N), (318, A_GRIP_N), (334, ("part", "A_torso", 0.07, 0.05)),
          (352, ("part", "A_head", 0.045, 0.02)), (386, ("part", "A_head", 0.045, 0.02)),
          (402, ("obj", "child", 0.07, 0.0)), (414, A_GRIP_N), (528, A_GRIP_N)]
A_FAR = [(0, A_GRIP_F), (318, A_GRIP_F), (334, ("part", "A_torso", 0.02, 0.06)), (396, ("part", "A_torso", 0.03, 0.06)),
         (412, A_GRIP_F), (528, A_GRIP_F)]

SH_A, SH_H = (-0.005, 0.27), (-0.005, 0.29)


def body(t):
    """t is the film frame; k is the story frame the keys are written in. Breathing runs on film time."""
    k = t - OFFSET
    X = {"A_legs": (-0.22, 0.0, 0.0, 1), "H_legs": (0.18, 0.0, 0.0, -1)}
    X["A_torso"] = xf_child(X["A_legs"], (0, 0.5), rad(A_TORSO(k) + breath(t, 0.5, 3.1)))
    X["A_head"] = xf_child(X["A_torso"], (0.0, 0.30), rad(A_HEAD(k)))
    X["H_torso"] = xf_child(X["H_legs"], (0, 0.5), rad(H_TORSO(k) + breath(t, 0.6, 3.6)))
    X["H_head"] = xf_child(X["H_torso"], (0.005, 0.345), rad(H_HEAD(k)))
    X["helmet"] = eval_free(HELMET_KEYS, k, X, -1)
    X["child"] = eval_free(CHILD_KEYS, k, X, 1)
    return X


def evaluate(t):
    k = t - OFFSET
    X = body(t)
    lag = math.degrees(X["helmet"][2] - body(t - 4)["helmet"][2])
    still = 0.35 if k > 270 else 1.0
    X["crest"] = xf_child(X["helmet"], (0.0, 0.185), rad(still * 3 * math.sin(2 * math.pi * t / 60) + 1.6 * lag))
    X["child_arm"] = xf_child(X["child"], (0.0, 0.12), rad(CHILD_ARM(k)))
    for fig, torso, sh, L1, L2, near, far in (("A", "A_torso", SH_A, A_L1, A_L2, A_NEAR, A_FAR),
                                              ("H", "H_torso", SH_H, H_L1, H_L2, H_NEAR, H_FAR)):
        for side, keys in (("n", near), ("f", far)):
            t1, t2 = ik(X[torso], sh, L1, L2, eval_target(keys, k, X))
            X[f"{fig}_uarm_{side}"] = xf_child(X[torso], sh, t1)
            X[f"{fig}_farm_{side}"] = xf_child(X[f"{fig}_uarm_{side}"], (L1, 0), t2)
    return X


def apply(t, key):
    X = evaluate(t)
    for name, (x, z, a, f) in X.items():
        ob = PARTS[name]["ob"]
        d = PARTS[name]["depth"]
        ob.location = (x, d(t) if callable(d) else d, z)
        ob.rotation_euler = (0, -a, 0)
        if key:
            ob.keyframe_insert("location", frame=t)
            ob.keyframe_insert("rotation_euler", frame=t)


# ---------------------------------------------------------------- build + render
build_static()
build_andromache()
build_hector()
build_child()

scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, FRAMES
scene.render.engine = "BLENDER_WORKBENCH"
sh = scene.display.shading
sh.light, sh.color_type = "FLAT", "MATERIAL"
sh.show_object_outline = sh.show_cavity = sh.show_shadows = sh.show_specular_highlight = False
scene.display.render_aa = "16"
scene.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w")
world.color = COL["clay"][:3]
scene.world = world
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"

cam_data = bpy.data.cameras.new("cam")
cam_data.type = "ORTHO"
cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
cam.rotation_euler = (math.pi / 2, 0, 0)
scene.camera = cam


def frame_camera(cx, cz, width, height, px):
    cam.location = (cx, -5, cz)
    cam_data.ortho_scale = width
    scene.render.resolution_x, scene.render.resolution_y = round(width * px), round(height * px)
    scene.render.resolution_percentage = 100


anim = bool(opt("--anim"))
for t in range(1, FRAMES + 1) if anim else []:
    apply(t, True)

if opt("--still"):
    frame_camera(-0.17, 0.62, 2.0, 1.36, 700)
    for t in [int(v) for v in str(opt("--still")).split(",")]:
        apply(t, False)
        scene.frame_set(t)
        scene.render.filepath = os.path.join(ROOT, "renders", "stills", f"crop_{t:04d}.png")
        bpy.ops.render.render(write_still=True)
if opt("--full"):
    frame_camera(0, (ZMIN + ZMAX) / 2, W, ZMAX - ZMIN, PX / 2)
    t = int(opt("--full"))
    apply(t, False)
    scene.render.filepath = os.path.join(ROOT, "renders", "stills", f"full_{t:04d}.png")
    bpy.ops.render.render(write_still=True)
if anim:
    frame_camera(0, (ZMIN + ZMAX) / 2, W, ZMAX - ZMIN, PX)
    scene.render.filepath = os.path.join(ROOT, "renders", "frieze", "f_")
    bpy.ops.render.render(animation=True)
if opt("--save"):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "frieze.blend"))
