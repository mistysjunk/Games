"""Add Alice in Wonderland 10-14 (Dec 9) to fairytales.html. Run from the folder with w10..w14.json.
Usage: python3 addwonder2.py in.html out.html"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'through-the-ages'))
from build import Enc, cuts_for
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
D = [("FT_TEAPARTY","ft-teaparty","The Mad Tea Party","P","w10.json",6501,515),
     ("FT_CHESS","ft-chess","The Giant Chess Garden","G","w11.json",6601,516),
     ("FT_DRINKME","ft-drinkme","Drink Me, Eat Me","V","w12.json",6701,517),
     ("FT_TALKFLOWERS","ft-talkflowers","The Talking Flowers","R","w13.json",6801,518),
     ("FT_TUMBLING","ft-tumbling","Tumbling Through Wonderland","B","w14.json",6901,519)]
a = s.find('<script>/* ft-1-5.js */'); b = s.find('</script>', a) + 9
sec = s[a:b]
body = ""
for mk, i_, name, hue, js, seed, k in D:
    lines = json.load(open(js))["lines"]; assert len(lines) == 133
    rc = Enc().lines(lines); cs = ",".join("[ids[%d], %s, %s]" % tuple(c) for c in cuts_for(lines, seed))
    body += """  if (mk === "%s") {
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
anchor = "})(RH);\n    var a = RH.art[mk];"
assert sec.count(anchor) == 1
sec = sec.replace(anchor, body + anchor)
last = '  RH.make.FT_FALLING = function () { return build("FT_FALLING"); };\n'
assert sec.count(last) == 1
sec = sec.replace(last, last + "".join('  RH.make.%s = function () { return build("%s"); };\n' % (d[0], d[0]) for d in D))
sec = sec.replace("Alice in Wonderland 1-9 (Dec 7; Alice 6-9 added Dec 8,", "Alice in Wonderland 1-14 (Dec 7; Alice 6-9 added Dec 8, 10-14 Dec 9,", 1)
s = s[:a] + sec + s[b:]
old = '    { id: "ft-falling", name: "Falling into Wonderland", hue: "B", make: "FT_FALLING", k: 514 }\n'
assert s.count(old) == 1
new = old.rstrip('\n') + ',\n' + ',\n'.join('    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }' % (d[1], d[2], d[3], d[0], d[6]) for d in D) + '\n'
s = s.replace(old, new)
open(dst, 'w').write(s)
print(len(s))
