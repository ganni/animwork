"""Cuts Achilles out of the two pictures of the 3D scene 10 at which the vase begins and ends (build.mjs), so that the light can leave everything round
him first, and come back to him first. He sits as he sat, so the guides below fit both; only his head is bowed lower in the second one.

    ~/codes/vase3d-test/venv/bin/python -I iliad/test/mother/cutout.py       # renders/iliad/mother/vase/mask_in.png, mask_out.png
"""
import os
import cv2, numpy as np

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "renders", "iliad", "mother"); OUT = os.path.join(R, "vase"); os.makedirs(OUT, exist_ok=True)
P = lambda *q: np.array(q, np.int32)
SURE = [P([500, 352], [516, 354], [528, 388], [540, 440], [566, 459], [530, 461], [522, 430], [504, 394], [472, 420], [470, 408]),                    # his leg
        P([420, 302], [442, 302], [498, 329], [526, 332], [535, 350], [529, 366], [520, 344], [470, 334], [436, 326]),                                 # his arm
        P([472, 436], [482, 440], [505, 448], [478, 449]), P([318, 420], [350, 425], [395, 455], [398, 485], [245, 490], [222, 484], [262, 456], [300, 440])]      # the other foot, the cloak
BODY = {"in": ("04_near/0606.png", P([385, 228], [412, 226], [428, 260], [424, 292], [440, 380], [455, 440], [430, 480], [380, 478], [342, 470], [338, 400], [332, 330], [358, 285])),
        "out": ("07_near/1680.png", P([400, 236], [425, 236], [438, 265], [430, 292], [440, 380], [455, 440], [430, 480], [380, 478], [342, 470], [338, 400], [332, 340], [368, 290]))}
SAND = P([452, 488], [462, 456], [516, 453], [524, 466], [600, 466], [600, 540], [452, 540])                                                           # wet sand, in which he is mirrored

for name, (f, body) in BODY.items():
    im = cv2.imread(os.path.join(R, "final", f)); m = np.full(im.shape[:2], cv2.GC_BGD, np.uint8); near = np.zeros_like(m)
    for q in (*SURE, body): cv2.fillPoly(near, [q], 255)
    wide = lambda n: cv2.dilate(near, np.ones((3, 3), np.uint8), iterations=n) > 0
    m[wide(16)] = cv2.GC_PR_BGD; m[wide(3)] = cv2.GC_PR_FGD
    for q in (*SURE, body): cv2.fillPoly(m, [q], cv2.GC_FGD)
    m[498:] = cv2.GC_BGD; cv2.fillPoly(m, [SAND], cv2.GC_BGD)
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    k = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8); _, lab, st, _ = cv2.connectedComponentsWithStats(k)
    k = cv2.morphologyEx(np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    k = cv2.GaussianBlur(cv2.resize(k, (1920, 1080), interpolation=cv2.INTER_CUBIC), (0, 0), 3.2).astype(np.float32)
    cv2.imwrite(os.path.join(OUT, f"mask_{name}.png"), np.clip((k - 110) * 4.2, 0, 255).astype(np.uint8))
