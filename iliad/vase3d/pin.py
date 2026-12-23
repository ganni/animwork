# Where a painted picture has to lie exactly on the man of the 3D shore: how much the vase's camera must be moved so that he stands where the
# flat vase had him. The two outlines are compared and brought together by a few tries. The answers go into PINS in film.py.
#   $PY iliad/vase3d/pin.py father | arrows           (father: first  node iliad/test/father/build.mjs --clay)
import os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
import film, vase

KIT = "/Users/suren/codes/bookish/tools-js/motion_render.mjs"


def outline(a, b): return cv2.morphologyEx((np.abs(a.astype(int) - b.astype(int)).max(2) > 45).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3)))


def fit(t, names, flat, far=0, tilt=0, tries=5):
    with ThreadPoolExecutor(2) as p: q = list(p.map(lambda n: (n, film.unroll(n, [t], os.path.join(vase.MADE, "work", "pin-" + n), 1920)[0]), names))
    pin = [1, 0, 0, far, tilt]
    for k in range(tries):
        m = outline(*[vase.picture(c, vase.load(os.path.join(vase.MADE, "work", "pin-" + n), c)[0], 1920, pin=pin) for n, c in q])
        A, B = cv2.moments(flat, True), cv2.moments(m, True); ax, ay, bx, by = A["m10"] / A["m00"], A["m01"] / A["m00"], B["m10"] / B["m00"], B["m01"] / B["m00"]; z = (A["m00"] / B["m00"]) ** .5
        print([round(x, 4) for x in pin], "overlap", round((m & flat).sum() / (m | flat).sum(), 3), "off by", round(ax - bx, 1), round(ay - by, 1), "size", round(z, 4))
        s = q[0][1]["s"] * pin[0]; pin = [pin[0] * z, pin[1] - ((ax - 960) - (bx - 960) * z) / (s * z), pin[2] - ((ay - 540) - (by - 540) * z) / (s * z), far, tilt]


if sys.argv[1] == "father":
    fit(film.PINS["father"][-1][0], ["father", "father-bare"], outline(*[cv2.imread(os.path.join(film.R, "father", f)) for f in ("clay-with.png", "clay-without.png")]))
else:                                                                 # (he comes back a second and a half into the scene)
    bare = os.path.join(film.R, film.FILMS["arrows-bare"][0]); shutil.copytree(os.path.join(film.R, "arrows", "export"), bare, dirs_exist_ok=True)
    with open(os.path.join(bare, "shared.js"), "a") as f: f.write("\nwindow.NO_CHR = true;\n")
    out = [os.path.join(vase.MADE, f"pin-{i}.png") for i in (0, 1)]
    for d, o in zip((os.path.join(film.R, "arrows", "export"), bare), out):
        try: subprocess.run(["node", KIT, d, "--still", "1.5", o], stdout=subprocess.DEVNULL, timeout=40)
        except subprocess.TimeoutExpired: pass                         # (it has written its picture, and waits for a Chrome that does not quit)
    fit(1.5, ["arrows", "arrows-bare"], outline(*[cv2.imread(o) for o in out]), 1, 3)
