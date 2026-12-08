"""Trace a black-line picture into game pieces and group them into lines.
Usage: python3 trace.py in.png out.json
Output: {"lines": [[thin, [piece, ...]], ...]} in game units (x -14..114, y 7.3..92.7)."""
import sys, json, math
import numpy as np
from PIL import Image
from skimage.morphology import skeletonize, remove_small_objects
from sklearn.cluster import KMeans

NLINES = 133
K = 1 / 12.0           # pixels -> game units
X0, Y0 = -14.0, 7.33

def load(path):
    im = np.asarray(Image.open(path).convert("L"), dtype=np.float32)
    ink = im < 140
    ink = remove_small_objects(ink, max_size=6)
    return ink

NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

def trace_skeleton(sk):
    H, W = sk.shape
    pts = set(zip(*np.nonzero(sk)))
    def nbrs(p):
        y, x = p
        return [(y + dy, x + dx) for dy, dx in NB if (y + dy, x + dx) in pts]
    deg = {p: len(nbrs(p)) for p in pts}
    nodes = {p for p in pts if deg[p] != 2}
    used = set()  # undirected edges (pixel pairs)
    paths = []
    def ek(a, b): return (a, b) if a < b else (b, a)
    def walk(start, nxt):
        path = [start, nxt]; used.add(ek(start, nxt))
        prev, cur = start, nxt
        while cur not in nodes:
            cand = [q for q in nbrs(cur) if q != prev and ek(cur, q) not in used]
            if not cand: break
            # prefer 4-neighbours to avoid corner shortcuts
            cand.sort(key=lambda q: abs(q[0] - cur[0]) + abs(q[1] - cur[1]))
            q = cand[0]; used.add(ek(cur, q)); path.append(q); prev, cur = cur, q
            if cur == start: break
        return path
    for n in nodes:
        for q in nbrs(n):
            if ek(n, q) not in used:
                paths.append(walk(n, q))
    # loops with no nodes
    for p in pts:
        for q in nbrs(p):
            if ek(p, q) not in used:
                paths.append(walk(p, q))
    return paths

def rdp(P, eps):
    if len(P) < 3: return P
    a, b = np.array(P[0]), np.array(P[-1])
    d = b - a; n = math.hypot(*d)
    arr = np.array(P)
    if n == 0: dist = np.hypot(*(arr - a).T)
    else: dist = np.abs(d[0] * (arr[:, 1] - a[1]) - d[1] * (arr[:, 0] - a[0])) / n
    i = int(np.argmax(dist))
    if dist[i] > eps:
        return rdp(P[:i + 1], eps)[:-1] + rdp(P[i:], eps)
    return [P[0], P[-1]]

def plen(P): return sum(math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]) for i in range(1, len(P)))

def join_pieces(paths):
    """glue pieces whose ends meet at the same pixel and continue smoothly (union by end points, one pass per node)"""
    out = {i: list(p) for i, p in enumerate(paths) if len(p) > 1}
    def direc(p, e):
        k = min(6, len(p) - 1)
        a, b = (p[k], p[0]) if e == 0 else (p[-1 - k], p[-1])
        v = (b[0] - a[0], b[1] - a[1]); n = math.hypot(*v) or 1
        return (v[0] / n, v[1] / n)
    ends = {}
    for i, p in out.items():
        ends.setdefault(p[0], set()).add(i); ends.setdefault(p[-1], set()).add(i)
    for pt in list(ends.keys()):
        while True:
            lst = []
            for i in ends.get(pt, ()):
                p = out.get(i)
                if p is None: continue
                if p[0] == pt: lst.append((i, 0))
                if p[-1] == pt and p[0] != p[-1]: lst.append((i, 1))
            best = None
            for a in range(len(lst)):
                for b in range(a + 1, len(lst)):
                    i, ei = lst[a]; j, ej = lst[b]
                    if i == j: continue
                    di, dj = direc(out[i], ei), direc(out[j], ej)
                    s = -(di[0] * dj[0] + di[1] * dj[1])
                    if s > 0.5 and (best is None or s > best[0]): best = (s, i, ei, j, ej)
            if not best: break
            _, i, ei, j, ej = best
            A = out[i] if ei == 1 else out[i][::-1]
            B = out[j] if ej == 0 else out[j][::-1]
            out[i] = A + B[1:]; del out[j]
            for q in (out[i][0], out[i][-1]): ends.setdefault(q, set()).add(i)
    return list(out.values())

def nn_order(pieces):
    if not pieces: return pieces
    rest = pieces[1:]; o = [pieces[0]]
    while rest:
        e = o[-1][-1]; bi, bd, rev = 0, 1e9, False
        for k, p in enumerate(rest):
            d0 = math.hypot(p[0][0] - e[0], p[0][1] - e[1]); d1 = math.hypot(p[-1][0] - e[0], p[-1][1] - e[1])
            if d0 < bd: bi, bd, rev = k, d0, False
            if d1 < bd: bi, bd, rev = k, d1, True
        p = rest.pop(bi); o.append(p[::-1] if rev else p)
    return o

def main(src, dst, nlines=NLINES, seed=1):
    ink = load(src)
    sk = skeletonize(ink)
    paths = trace_skeleton(sk)
    paths = [[(x, y) for (y, x) in p] for p in paths]
    paths = join_pieces(paths)
    pieces = []
    for p in paths:
        if plen(p) < 4: continue
        q = rdp(p, 0.75)
        q = [[round(X0 + x * K, 2), round(Y0 + y * K, 2)] for x, y in q]
        if len(q) >= 2: pieces.append(q)
    # sample points along pieces for clustering, weight by length; long pieces assigned whole
    L = np.array([plen(p) for p in pieces])
    mids = np.array([np.mean(np.array(p), axis=0) for p in pieces])
    km = KMeans(n_clusters=nlines, n_init=4, random_state=seed).fit(mids, sample_weight=np.sqrt(L) + 0.5)
    groups = [[] for _ in range(nlines)]
    for i, c in enumerate(km.labels_): groups[c].append(i)
    groups = [g for g in groups if g]
    lines = []
    tot = [sum(L[i] for i in g) for g in groups]
    med = float(np.median(tot))
    avgs = [t / len(g) for g, t in zip(groups, tot)]
    cut = float(np.percentile(avgs, 65))
    for g, t, avg in zip(groups, tot, avgs):
        ps = nn_order([pieces[i] for i in sorted(g, key=lambda i: -L[i])])
        thin = 1 if avg <= cut else 0
        lines.append([thin, ps])
    npts = sum(len(p) for p in pieces)
    json.dump({"lines": lines}, open(dst, "w"))
    print(src, "pieces", len(pieces), "points", npts, "lines", len(lines), "thin", sum(l[0] for l in lines), "median len", round(med, 1))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
