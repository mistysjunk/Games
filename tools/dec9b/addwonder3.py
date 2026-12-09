"""Add Alice in Wonderland 15-19 (Dec 9, second batch) to fairytales.html. Run from the folder with w10..w14.json.
Usage: python3 addwonder2.py in.html out.html"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'through-the-ages'))
from build import Enc, cuts_for
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
D = [("FT_CHESHIRE","ft-cheshire","The Cheshire Cat","P","w15.json",7001,520),
     ("FT_CLOCKSHOP","ft-clockshop","The White Rabbit's Clock Shop","G","w16.json",7101,521),
     ("FT_ROSESRED","ft-rosesred","Painting the Roses Red","R","w17.json",7201,522),
     ("FT_DOORS","ft-doors","The Hall of Doors","V","w18.json",7301,523),
     ("FT_MIRROR","ft-mirror","The Magic Mirror","B","w19.json",7401,524)]
a = s.find('<script>/* ft-1-5.js */'); b = s.find('</script>', a) + 9
sec = s[a:b]
body = ""
for mk, i_, name, hue, js, seed, k in D:
    lines = json.load(open(js))["lines"]; assert len(lines) == 133
    rc = Enc().lines(lines); cs = ",".join("[ids[%d], %s, %s]" % tuple(c) for c in cuts_for(lines, seed))
    body += """  if (mk === "%s") {
    var %s = (function () { /* traced whole from Misty's ChatGPT picture (%s, Dec 9 batch 2): 133 scene lines + 7 tricky */
      var FS = fairySetN([]);
      var S = Scn(FS.all);
      var RC = RHDEC('%s');
      var ids = RC.map(function (q) { return S.add(q[1], !!q[0]); });
      return bbDone7B(FS, S, %d, [%s], []);
    })();
    H.art.%s = %s;
  }

""" % (mk, mk, name, rc, seed, cs, mk, mk)
anchor = "})(RH);\n    var a = RH.art[mk];"
assert sec.count(anchor) == 1
sec = sec.replace(anchor, body + anchor)
last = '  RH.make.FT_TUMBLING = function () { return build("FT_TUMBLING"); };\n'
assert sec.count(last) == 1
sec = sec.replace(last, last + "".join('  RH.make.%s = function () { return build("%s"); };\n' % (d[0], d[0]) for d in D))
sec = sec.replace("Alice in Wonderland 1-14 (Dec 7; Alice 6-9 added Dec 8, 10-14 Dec 9,", "Alice in Wonderland 1-19 (Dec 7; Alice 6-9 added Dec 8, 10-19 Dec 9,", 1)
s = s[:a] + sec + s[b:]
old = '    { id: "ft-tumbling", name: "Tumbling Through Wonderland", hue: "B", make: "FT_TUMBLING", k: 519 }\n'
assert s.count(old) == 1
new = old.rstrip('\n') + ',\n' + ',\n'.join('    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }' % (d[1], d[2], d[3], d[0], d[6]) for d in D) + '\n'
s = s.replace(old, new)
open(dst, 'w').write(s)
print(len(s))
