"""Make a COPY of a drawing with fewer lines: the visible pieces of the original are regrouped
into N lines joined by hidden links. The original drawing is not touched.
Optional MINLEN makes a simpler copy: small bits (connected pieces shorter than MINLEN in total) are left out.
Usage: python3 ten_lines.py in.json out.json [lines=10] [minlen=0]"""
import json, sys, math

src, dst = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 10
MINLEN = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
GAP = float(sys.argv[5]) if len(sys.argv) > 5 else 0.15   # how close two ends must be to count as touching
a = json.load(open(src))

def seglen(p, q): return math.hypot(q[0] - p[0], q[1] - p[1])
def plength(p): return sum(seglen(p[i - 1], p[i]) for i in range(1, len(p)))

# 1. split every line into the pieces that actually show; pieces of one line that nearly touch form one "bit"
pieces, bit_of = [], []
nbits = 0
for s in a["strokes"]:
    p = s["pts"] if isinstance(s, dict) else s
    h = (s.get("hide") or []) if isinstance(s, dict) else []
    runs, run, L = [], [p[0]], 0.0
    for i in range(1, len(p)):
        d = seglen(p[i - 1], p[i]); mid = L + d / 2; L += d
        if any(r[0] <= mid <= r[1] for r in h):
            if len(run) > 1: runs.append(run)
            run = [p[i]]
        else:
            run.append(p[i])
    if len(run) > 1: runs.append(run)
    prev = None
    for r in runs:
        if prev is None or seglen(prev, r[0]) >= 0.6: nbits += 1
        pieces.append(r); bit_of.append(nbits); prev = r[-1]

# 1b. simpler copy: pieces whose ends touch (anywhere in the picture) form one "bit"; bits smaller than MINLEN in total are left out
if MINLEN > 0:
    par = list(range(len(pieces)))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    cell = {}
    for i, pc in enumerate(pieces):
        for q in (pc[0], pc[-1]):
            k = (int(q[0] / GAP), int(q[1] / GAP))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for j in cell.get((k[0] + dx, k[1] + dy), []):
                        if j != i and min(seglen(q, pieces[j][0]), seglen(q, pieces[j][-1])) < GAP: par[f(i)] = f(j)
            cell.setdefault(k, []).append(i)
    blen = {}
    for i, pc in enumerate(pieces): blen[f(i)] = blen.get(f(i), 0) + plength(pc)
    pieces = [pc for i, pc in enumerate(pieces) if blen[f(i)] >= MINLEN]

# 2. thin out points a little (Ramer-Douglas-Peucker) so the file stays small
def rdp(pts, eps=0.03):
    if len(pts) < 3: return pts
    a0, b0 = pts[0], pts[-1]; dx, dy = b0[0] - a0[0], b0[1] - a0[1]; n = math.hypot(dx, dy)
    dmax, k = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * (pts[i][0] - a0[0]) - dx * (pts[i][1] - a0[1])) / n if n > 1e-9 else seglen(a0, pts[i])
        if d > dmax: dmax, k = d, i
    if dmax > eps: return rdp(pts[:k + 1], eps)[:-1] + rdp(pts[k:], eps)
    return [a0, b0]
pieces = [rdp(p) for p in pieces]
plen = [plength(p) for p in pieces]

# 3. order pieces through the picture (Hilbert curve on their middles) so each line covers one area
def hil(x, y, n=256):
    d, s = 0, n // 2
    while s > 0:
        rx = 1 if (x & s) else 0; ry = 1 if (y & s) else 0
        d += s * s * ((3 * rx) ^ ry)
        if ry == 0:
            if rx == 1: x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        s //= 2
    return d
xs = [q[0] for p in pieces for q in p]; ys = [q[1] for p in pieces for q in p]
X0, X1, Y0, Y1 = min(xs), max(xs), min(ys), max(ys); W = max(X1 - X0, Y1 - Y0)
def key(p):
    cx = sum(q[0] for q in p) / len(p); cy = sum(q[1] for q in p) / len(p)
    return hil(int((cx - X0) / W * 255), int((cy - Y0) / W * 255))
order = sorted(range(len(pieces)), key=lambda i: key(pieces[i]))

# 4. cut into N groups of about the same drawn length
total = sum(plen); groups, cur, acc = [], [], 0.0
for i in order:
    cur.append(i); acc += plen[i]
    if acc >= total / N * (len(groups) + 1) and len(groups) < N - 1:
        groups.append(cur); cur = []
if cur: groups.append(cur)

# 5. join each group into one line: nearest piece next, flipped if that end is closer; the jumps are hidden
lines = []
for g in groups:
    left = set(g); first = g[0]; left.remove(first)
    pts = list(pieces[first]); hide = []; L = plen[first]
    while left:
        end = pts[-1]; best = None
        for i in left:
            for rev in (False, True):
                st = pieces[i][-1] if rev else pieces[i][0]
                d = seglen(end, st)
                if best is None or d < best[0]: best = (d, i, rev)
        d, i, rev = best; left.remove(i)
        nxt = pieces[i][::-1] if rev else pieces[i]
        hide.append([round(L, 4), round(L + d, 4)])
        L += d + plen[i]; pts += nxt
    lines.append({"pts": [[round(q[0], 3), round(q[1], 3)] for q in pts], "hide": hide, "mode": "hide"})

out = {"strokes": lines, "slim": True, "wisp": True}
json.dump(out, open(dst, "w"), separators=(",", ":"))
print(len(pieces), "pieces kept ->", len(lines), "lines;", sum(len(l["pts"]) for l in lines), "points;", round(len(json.dumps(out)) / 1024), "KB")
