import json, sys
sys.path.insert(0, '/home/claude/games/tools/through-the-ages')
from build import Enc, cuts_for
W = '/home/claude/work/'
def block(mk, name, js, seed):
    lines = json.load(open(W + js))["lines"]; assert len(lines) == 133
    rc = Enc().lines(lines); cs = ",".join("[ids[%d], %s, %s]" % tuple(c) for c in cuts_for(lines, seed))
    return """  if (mk === "%s") {
    var %s = (function () { /* traced whole from Misty's ChatGPT picture (%s, Dec 9): 133 scene lines + 7 tricky */
      var FS = fairySetN([]);
      var S = Scn(FS.all);
      var RC = RHDEC('%s');
      var ids = RC.map(function (q) { return S.add(q[1], !!q[0]); });
      return bbDone7B(FS, S, %d, [%s], []);
    })();
    H.art.%s = %s;
  }

""" % (mk, mk, name, rc, seed, cs, mk, mk)
def add(path, secname, lastmk, olditem, D):
    s = open(path).read()
    a = s.find('<script>/* %s */' % secname); b = s.find('</script>', a) + 9
    sec = s[a:b]
    body = "".join(block(d[0], d[2], d[4], d[5]) for d in D)
    anchor = "})(RH);\n    var a = RH.art[mk];"; assert sec.count(anchor) == 1
    sec = sec.replace(anchor, body + anchor)
    last = '  RH.make.%s = function () { return build("%s"); };\n' % (lastmk, lastmk); assert sec.count(last) == 1
    sec = sec.replace(last, last + "".join('  RH.make.%s = function () { return build("%s"); };\n' % (d[0], d[0]) for d in D))
    s = s[:a] + sec + s[b:]
    assert s.count(olditem) == 1
    new = olditem.rstrip('\n') + ',\n' + ',\n'.join('    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }' % (d[1], d[2], d[3], d[0], d[6]) for d in D) + '\n'
    s = s.replace(olditem, new)
    open(path, 'w').write(s); print(path, len(s))
G = '/home/claude/games/'
add(G + 'ribbon-hunt-through-the-ages.html', 'ta-1-5.js', 'TA_MOD',
    '    { id: "ta-mod", name: "The Mod Beauty Wonderland", hue: "R", make: "TA_MOD", k: 505 }\n',
    [("TA_HAIRSPRAY", "ta-hairspray", "The Hairspray Salon Fairies", "P", "p1_hairspray.json", 2306, 506),
     ("TA_NAILPOLISH", "ta-nailpolish", "The Mod Nail Polish Fairies", "V", "p2_nails.json", 2307, 507)])
add(G + 'ribbon-hunt-candy-fairies.html', 'cf-25-34.js', 'C1_SWIRLFAIRIES',
    '    { id: "c-swirlfairies", name: "The Candy Swirl Fairies", hue: "V", make: "C1_SWIRLFAIRIES", k: 454 }\n',
    [("C1_GUMBALL", "c-gumball", "The Giant Gumball Machine", "R", "p3_gumball.json", 2911, 455),
     ("C1_COTTONCART", "c-cottoncart", "The Cotton Candy Cart", "P", "p4_cotton.json", 2912, 456),
     ("C1_CHOCBOX", "c-chocbox", "The Chocolate Box Ballerinas", "O", "p5_choc.json", 2913, 457)])
