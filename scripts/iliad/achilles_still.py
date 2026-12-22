"""One picture: Achilles alone at the edge of a grey sea, seen from behind (Episode 1, scene 10; the second gate, a lit still).

    blender -b --factory-startup -P scripts/iliad/achilles_still.py -- [--res 960x540] [--samples 48] [--detail 0.7] [--frame wide|near] [--out still.png]
He comes ready made from achilles.py (renders/cache/achilles_sit.blend); the shore is shore.py and sea.py under grey.py's sky.
"""
import bpy, math, os, sys, time
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shore, grey

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
T = time.time()
say = lambda s: print(f"{s} {time.time() - T:.1f} s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

with bpy.data.libraries.load(opt("--man", os.path.join(shore.ROOT, "renders", "cache", "achilles_sit.blend"))) as (src, dst):
    dst.objects = src.objects
him = [o for o in dst.objects if o]
for o in him:
    sc.collection.objects.link(o)
bpy.context.view_layer.update()

AT, FACING = Vector((0.0, -0.95, 0.0)), math.radians(float(opt("--facing", "-40")))     # on the wet sand; he looks out to sea, his back to the ships
VIEW = {"near": dict(x=0.30, y=-5.3, z=0.74, lens=50, aim=(0.30, 0.0, 0.70), focus=4.3, fstop=3.2),
        "wide": dict(x=-1.0, y=-9.0, z=1.05, lens=40, aim=(-1.0, 0.0, 1.00), focus=8.0, fstop=4.0)}[opt("--frame", "near")]
cam = shore.camera(sc, **VIEW)
grey.morning()
place = shore.Place(sc, cam, 2.0, 4.0, float(opt("--detail", "0.7")))
say("PLACE")

G = place.sand
under = np.hypot(G.x - AT.x, G.y - AT.y) < 0.45
AT.z = float(np.percentile(G.z[under], 60)) - 0.012 if under.any() else 0.0
M = Matrix.Translation(AT) @ Matrix.Rotation(math.pi + FACING, 4, "Z")
for o in him:
    o.matrix_world = Matrix.Translation((0, 0, 0.012 if "cloak" in o.name else 0)) @ M @ o.matrix_world      # (the cloak lies on the sand, he sits in it)

# the way he came, from the camp on the left
rng, steps = np.random.default_rng(6), []
for k in range(14):
    d = 0.55 + 0.62 * k
    a = math.radians(205 + 0.8 * k)
    side = "LR"[k % 2]
    off = 0.10 if side == "L" else -0.10
    h = a + math.pi
    steps.append((AT.x + d * math.cos(a) - off * math.sin(h), AT.y + d * math.sin(a) + off * math.cos(h), h + rng.normal(0, 0.06), side, k * 0.6))
# (his skin was mixed for a warm sun; in this light it must be paler and greyer, and its unlit side darker)
nt = bpy.data.objects["achx_body"].active_material.node_tree
b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
src_ = b.inputs["Base Color"].links[0].from_socket
hs = nt.nodes.new("ShaderNodeHueSaturation")
hs.inputs["Hue"].default_value, hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = 0.512, 0.86, 0.88
nt.links.new(src_, hs.inputs["Color"])
nt.links.new(hs.outputs[0], b.inputs["Base Color"])
b.inputs["Subsurface Weight"].default_value = 0.22
place.set(float(opt("--t", "3.0")), steps)
grey.cool()


def lamp(name, at, watts, size, color):
    """A soft light on him alone, as in shore_shot.py: the pale sky at his edges."""
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color, ld.specular_factor = watts, size, color, 0.4
    ob = bpy.data.objects.new(name, ld)
    sc.collection.objects.link(ob)
    ob.location = AT + Vector((0, 0, 0.5)) + Vector(at)
    ob.rotation_euler = Vector(at).to_track_quat("Z", "Y").to_euler()
    g = bpy.data.collections.get("man") or bpy.data.collections.new("man")
    for o in him:
        if o.name not in g.objects:
            g.objects.link(o)
    ob.light_linking.receiver_collection = g


lamp("edge", (2.6, 2.4, 1.8), 95, 1.4, (0.93, 0.97, 1.0))
lamp("edge_left", (-2.4, 2.4, 1.7), 60, 1.4, (0.93, 0.97, 1.0))
shore.setup(sc, tuple(int(v) for v in opt("--res", "960x540").split("x")), int(opt("--samples", "48")), "--pathtrace" in argv)
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = float(opt("--exposure", "0.12"))
say("BUILT")
out = opt("--out", os.path.join(shore.ROOT, "renders", "iliad", "achilles", f"still_{opt('--frame', 'near')}.png"))
os.makedirs(os.path.dirname(out), exist_ok=True)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
say("RENDERED")
