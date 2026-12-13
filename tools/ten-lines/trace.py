"""Trace a black-on-white line picture into center lines (as strokes), fitted into the game's 0-100 art square.
Usage: python3 trace.py picture.png out.json"""
import sys, json, math
import cv2, numpy as np
from skimage.morphology import skeletonize

img = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
MINPX = float(sys.argv[3]) if len(sys.argv) > 3 else 6
h, w = img.shape
ink = img < 140
ink = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)
sk = skeletonize(ink)
ys, xs = np.nonzero(sk)
pix = set(zip(xs.tolist(), ys.tolist()))
N8 = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
def nb(p): return [(p[0] + dx, p[1] + dy) for dx, dy in N8 if (p[0] + dx, p[1] + dy) in pix]
deg = {p: len(nb(p)) for p in pix}
nodes = {p for p in pix if deg[p] != 2}
used = set()   # edges walked, as frozensets of two pixels
paths = []
def walk(a, b):
    path = [a, b]; used.add(frozenset((a, b))); prev, cur = a, b
    while cur not in nodes:
        nxt = [q for q in nb(cur) if q != prev and frozenset((cur, q)) not in used]
        if not nxt: break
        q = nxt[0]; used.add(frozenset((cur, q))); path.append(q); prev, cur = cur, q
    return path
for a in nodes:
    for b in nb(a):
        if frozenset((a, b)) not in used: paths.append(walk(a, b))
for p in pix:   # closed loops with no node
    for b in nb(p):
        if frozenset((p, b)) not in used: paths.append(walk(p, b))

def rdp(pts, eps):
    if len(pts) < 3: return pts
    a0, b0 = pts[0], pts[-1]; dx, dy = b0[0] - a0[0], b0[1] - a0[1]; n = math.hypot(dx, dy)
    dmax, k = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * (pts[i][0] - a0[0]) - dx * (pts[i][1] - a0[1])) / n if n > 1e-9 else math.hypot(pts[i][0] - a0[0], pts[i][1] - a0[1])
        if d > dmax: dmax, k = d, i
    if dmax > eps: return rdp(pts[:k + 1], eps)[:-1] + rdp(pts[k:], eps)
    return [a0, b0]
def smooth(pts):
    if len(pts) < 5: return pts
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        out.append(((pts[i - 1][0] + 2 * pts[i][0] + pts[i + 1][0]) / 4, (pts[i - 1][1] + 2 * pts[i][1] + pts[i + 1][1]) / 4))
    return out + [pts[-1]]
def plen(p): return sum(math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]) for i in range(1, len(p)))

# fit the picture into the 0-100 square (wide pictures: full width, centered top to bottom)
s = 100.0 / max(w, h); oy = (100 - h * s) / 2; ox = (100 - w * s) / 2
strokes = []
for p in paths:
    if plen(p) < MINPX: continue      # specks from the scan (bigger number = less fine detail)
    q = rdp(smooth(smooth(p)), 0.7)
    strokes.append({"pts": [[round(x * s + ox, 3), round(y * s + oy, 3)] for x, y in q], "hide": [], "mode": "hide"})
json.dump({"strokes": strokes}, open(sys.argv[2], "w"))
print(len(paths), "traced bits,", len(strokes), "kept")
