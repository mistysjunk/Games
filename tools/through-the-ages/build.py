"""Build the Through the Ages drawing section (ta-1-5.js) from traced json files."""
import json, math, random, sys
sys.path.insert(0, "/home/claude/tracer")

F = "abcdefghijklmnopqrstuvwxyz012345"; K = "ABCDEFGHIJKLMNOPQRSTUVWXYZ6789_$"
class Enc:
    def __init__(self): self.px = 0; self.py = 0
    def vi(self, n):
        z = 2 * n if n >= 0 else -2 * n - 1
        out = ""
        while z >= 32: out += K[z % 32]; z //= 32
        return out + F[z]
    def num(self, v): return "~" + self.vi(int(round(v * 100)))
    def pt(self, x, y):
        X, Y = int(round(x * 100)), int(round(y * 100))
        s = self.vi(X - self.px) + self.vi(Y - self.py); self.px, self.py = X, Y; return s
    def lines(self, lines):
        o = "("
        for thin, ps in lines:
            o += "(" + self.num(1 if thin else 0) + "("
            for p in ps: o += "(" + "".join(self.pt(x, y) for x, y in p) + ")"
            o += "))"
        return o + ")"

def plen(p): return sum(math.hypot(p[i][0] - p[i-1][0], p[i][1] - p[i-1][1]) for i in range(1, len(p)))

def cuts_for(lines, seed):
    for mn in (30, 26, 23, 20, 17, 14):   # Dec 18: simpler pictures have shorter lines, so step down to the next-longest ones
        try: return cuts_min(lines, seed, mn)
        except AssertionError: pass
    raise AssertionError('too few long lines')

def cuts_min(lines, seed, mn):
    rnd = random.Random(seed)
    cand = []
    for i, (thin, ps) in enumerate(lines):
        tot = sum(plen(p) for p in ps)  # visible length (joins add hidden length, autoCutW slides onto visible parts)
        if tot > mn: cand.append((i, tot, ps))
    # spread over the picture: pick from different areas
    cand.sort(key=lambda c: (round(sum(sum(q[0] for q in p) / len(p) for p in c[2]) / len(c[2]) / 25), rnd.random()))
    rnd.shuffle(cand)
    picked, used = [], []
    for i, tot, ps in cand:
        cx = sum(sum(q[0] for q in p) / len(p) for p in ps) / len(ps); cy = sum(sum(q[1] for q in p) / len(p) for p in ps) / len(ps)
        if any(math.hypot(cx - a, cy - b) < 14 for a, b in used): continue
        used.append((cx, cy)); f = round(rnd.uniform(0.08, 0.7), 3); w = round(min(0.2, max(0.07, 9.0 / tot)), 3)
        picked.append([i, f, round(f + w, 3)])
        if len(picked) == 14: break
    assert len(picked) == 14, len(picked)
    return picked

def section(drawings, lib_path, out_path):
    sec = open(lib_path).read()
    k = sec.find("if (mk === ")
    i = sec.find("var NP = RHDEC('"); j = sec.find("');", i) + 3
    head = sec[:i] + "var NP = {};" + sec[j:k]
    head = head.replace(sec[:sec.find("(function () {")],
        "<script>/* ta-1-5.js */\n/* Ribbon Hunt Through the Ages - Beauty Fairies Through the Ages 1-5 (Dec 8, 140 lines, 7 tricky, whole traced ChatGPT pictures, moved a little right) (one shared library; each drawing is built only when she first opens it) */\n", 1)
    body = ""
    for d in drawings:
        lines = json.load(open(d["json"]))["lines"]
        assert len(lines) == 133, (d["json"], len(lines))
        rc = Enc().lines(lines)
        cuts = cuts_for(lines, d["seed"])
        cs = ",".join("[ids[%d], %s, %s]" % (c[0], c[1], c[2]) for c in cuts)
        body += """  if (mk === "%(mk)s") {
    var %(mk)s = (function () { /* traced whole from Misty's ChatGPT picture (%(name)s): 133 picture lines + 7 tricky */
      var FS = fairySetN([]);
      var S = Scn(FS.all);
      var RC = RHDEC('%(rc)s');
      var ids = RC.map(function (q) { return S.add(q[1], !!q[0]); });
      return bbDone7B(FS, S, %(seed)d, [%(cs)s], []);
    })();
    H.art.%(mk)s = %(mk)s;
  }

""" % dict(mk=d["mk"], name=d["name"], rc=rc, seed=d["seed"], cs=cs)
    tail = "})(RH);\n    var a = RH.art[mk]; for (var q in RH.art) delete RH.art[q]; return a;\n  }\n  RH.make = RH.make || {};\n"
    for d in drawings: tail += '  RH.make.%s = function () { return build("%s"); };\n' % (d["mk"], d["mk"])
    tail += "})();\n</script>"
    open(out_path, "w").write(head + body + tail)
    print("section", len(head + body + tail))

if __name__ == "__main__":
    D = json.load(open(sys.argv[1]))
    section(D, "/tmp/sec2130.js", sys.argv[2])
