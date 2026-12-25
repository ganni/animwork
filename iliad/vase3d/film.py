# The vase scenes on the 3D vase. The scenes themselves know nothing of it: their export folders are opened, unrolled and lit.
# After a change in a scene: its build.mjs (--stills or --render) makes the export new, then this. (First of all: build.sh)
#
#   PY=~/codes/vase3d-test/venv/bin/python            (numpy, scipy, opencv)
#   $PY iliad/vase3d/film.py --stills NAME t,t,... [OUTDIR] [WIDTH]      NAME-t.png
#   $PY iliad/vase3d/film.py --film NAME [FROM TO] [--out F.mp4] [--width 1920]     silent, 24 fps; 1280 wide, which is enough for the half size
#   $PY iliad/vase3d/film.py --clay                   the last picture of "The father", with him and without: shore.sh turns it into the shore
#   NAME: sword wrath father arrows assembly hand staff briseis daughter nod dream ships stayed, or board2 ... board15
import json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
import vase

HERE = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get("ILIAD", os.path.join(HERE, "..", "..", "renders", "iliad")); FPS = 24
FILMS = {                                                             # name: (folder of its export, scene, film)
    "sword": ("sword/export", "s1", "sword/sword_3d.mp4"), "father": ("father/export", "s3", "father/father_3d.mp4"), "arrows": ("arrows/export", "s5", "arrows/arrows_3d.mp4"),
    "assembly": ("assembly/export", "s6", "assembly/assembly_3d.mp4"), "hand": ("hand/export", "s7", "hand/hand_3d.mp4"), "staff": ("staff/export", "s8", "staff/staff_3d.mp4"), "briseis": ("briseis/vase/export", "s9", "briseis/vase/briseis_3d.mp4"),
    "nod": ("nod/export", "s12", "nod/nod_3d.mp4"), "dream": ("dream/export", "s13", "dream/dream_3d.mp4"), "ships": ("ships/export", "s14", "ships/ships_3d.mp4"), "stayed": ("stayed/export", "s15", "stayed/stayed_3d.mp4"), "wrath": ("wrath/export", "s2", "wrath/wrath_3d.mp4"),
    "daughter": ("daughter/export", "s11", "daughter/daughter_3d.mp4"), "mother": ("mother/vase/export", "s10", "mother/vase/mother_3d.mp4"),
    "bed": ("bed/export", "bed", None), "basin": ("basin/export", "basin", None), "oak": ("oak/export", "oak", None),      # (Episode 3, scenes 6, 4 and 7: one picture each so far, not films)
    "father-bare": ("father/export-bare", "s3", None), "arrows-bare": ("vase3d/arrows-bare", "s5", None),
    **{f"board{n}": (f"ep1/export/s{n}", f"s{n}", f"ep1/s{n}_3d.mp4") for n in (1, 2, 6, 7, 8, 9, 11, 12, 13, 14, 15)},
}
PINS = {                                                              # where a picture has to lie exactly on the 3D shore's man: [time, pin of vase.picture], eased from one to the next (pin.py finds them)
    "father": [(68.6, [1, 0, 0, 0, 0]), (71.25, [.9868, -.334, -1.674, 0, 0])], "arrows": [(1.55, [1.0237, 4.574, -2.878, 1, 3]), (3.7, [1, 0, 0, 0, 0])],
    "daughter": [(.75, [1, 0, 0, 1, 0]), (2.6, [1, 0, 0, 0, 0])],
}
if "ILIAD" in os.environ:                                             # another reading is heard: the end of "The father" is where it is there (iliad/ep1/retime.py; the other pins are before anybody speaks)
    f = os.path.join(R, "ep1", "voice", "s3.json")
    if os.path.exists(f) and (when := json.load(open(f)).get("when")): PINS["father"] = [(float(np.interp(t, *zip(*when))), p) for t, p in PINS["father"]]


def unroll(name, times, out, width=1280):
    folder, scene, _ = FILMS[name]; shutil.rmtree(out, ignore_errors=True)
    for go in range(2):
        try:
            subprocess.run(["node", os.path.join(HERE, "unroll.mjs"), os.path.join(R, folder), scene, out, str(width), ",".join("%.5f" % t for t in times)], check=True, timeout=300); return json.load(open(os.path.join(out, "cams.json")))
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if go: raise


def pin(name, t):
    keys = PINS.get(name.split("-")[0])
    if not keys: return None
    ease = lambda p: 4 * p ** 3 if p < .5 else 1 - (2 - 2 * p) ** 3 / 2
    if t <= keys[0][0]: return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t <= b: p = ease((t - a) / (b - a)); return [i + (j - i) * p for i, j in zip(x, y)]
    return keys[-1][1]


def draw(name, folder, c, blur=0, n=0, width=1280):
    d, over = vase.load(folder, c); f = os.path.join(folder, "next.png")
    im = vase.picture(c, d, width, blur, n, pin(name, c["t"])); return vase.finish(im, c, over, cv2.imread(f) if c["sea"] else None)


def moved(a, b): return abs(b["rot"] + b["u"] - a["rot"] - a["u"]) if a and abs(b["s"] / a["s"] - 1) < .05 else 1e9      # how far the vase turns from one frame to the next


if __name__ == "__main__":
    what, name, *rest = [*sys.argv[1:], ""] if sys.argv[1:] == ["--clay"] else sys.argv[1:]; work = os.path.join(vase.MADE, "work", f"{name}-{os.getpid()}-")
    if what == "--stills":
        times = [float(t) for t in rest[0].split(",")]; out = rest[1] if len(rest) > 1 else "."; width = int(rest[2]) if len(rest) > 2 else 1280; k = min(3, len(times)); parts = [times[i::k] for i in range(k)]
        with ThreadPoolExecutor(3) as pool: cams = list(pool.map(lambda i: unroll(name, parts[i], f"{work}{i}", width), range(k)))
        for i in range(k):
            for c, t in zip(cams[i], parts[i]): cv2.imwrite(os.path.join(out, f"{name}-{t:g}.png"), draw(name, f"{work}{i}", c, width=width))
            shutil.rmtree(f"{work}{i}")
    elif what == "--clay":                                            # (as big as the still of the flat vase: 1920)
        for who, f in (("father", "clay-with-3d.png"), ("father-bare", "clay-without-3d.png")):
            t = PINS["father"][-1][0]; c = unroll(who, [t], work + who, 1920)[0]; cv2.imwrite(os.path.join(R, "father", f), draw(who, work + who, c, width=1920)); shutil.rmtree(work + who); print(f)
    elif what == "--film":
        width = 1280
        if "--width" in rest: i = rest.index("--width"); width = int(rest[i + 1]); del rest[i:i + 2]
        spec = json.load(open(os.path.join(R, FILMS[name][0], "scenes.json"))); rate = spec["fps"]; long = spec["scenes"][0]["dur"]; to = rest.index("--out") if "--out" in rest else len(rest)
        film = rest[to + 1] if to < len(rest) else os.path.join(R, FILMS[name][2]); a, b = [float(x) for x in rest[:2]] if to >= 2 else (0, 1e9)
        frames = [n for n in range(int(long * rate + 1e-6)) if a <= n / rate < b]; size = 72; parts = [frames[i:i + size] for i in range(0, len(frames), size)]; t0 = time.time(); seen = None
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{width}x{width * 9 // 16}", "-r", str(rate), "-i", "-", "-vf", f"fps={FPS},scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "fast", "-crf", "15",
                               "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", film + ".part.mp4"], stdin=subprocess.PIPE)
        with ThreadPoolExecutor(3) as pool, ThreadPoolExecutor(1) as ahead:
            jobs = {}
            for i, part in enumerate(parts):
                for j in range(i, min(i + 5, len(parts))):            # (a few parts ahead, no more: the pictures are big)
                    if j not in jobs: jobs[j] = pool.submit(unroll, name, [n / rate for n in parts[j]], f"{work}{j}", width)
                cams = jobs.pop(i).result(); folder = f"{work}{i}"; nxt = cv2.imread(os.path.join(folder, "next.png")) if any(c["sea"] for c in cams) else None
                reads = [None] * len(cams); reads[0] = ahead.submit(vase.load, folder, cams[0])
                for m, (c, n) in enumerate(zip(cams, part)):
                    if m + 1 < len(cams): reads[m + 1] = ahead.submit(vase.load, folder, cams[m + 1])
                    d, over = reads[m].result(); reads[m] = None; after = cams[m + 1] if m + 1 < len(cams) else jobs[i + 1].result()[0] if i + 1 in jobs else c
                    turn = min(moved(seen, c), moved(c, after)); seen = c      # (after a cut to a place nearby the next frame stands still)
                    blur = turn * .5 if turn < 160 * 24 / rate else 0   # (more is a cut)
                    ff.stdin.write(vase.finish(vase.picture(c, d, width, blur, n, pin(name, c["t"])), c, over, nxt).tobytes())
                shutil.rmtree(folder); print(f"{name}: {part[-1] + 1 - frames[0]} of {len(frames)} frames, {time.time() - t0:.0f} s", flush=True)
        ff.stdin.close()
        if ff.wait(): sys.exit("ffmpeg failed")
        os.replace(film + ".part.mp4", film); print(film)
