import json, sys
sys.path.insert(0, '.')
from build import Enc, cuts_for
src = '/home/claude/games/fairytales.html'
s = open(src).read()
D = [("FT_FLOWERS","ft-flowers","The Garden of Giant Flowers","R","w01.json",6101,511),
     ("FT_GOLDENKEY","ft-goldenkey","The Golden Key","G","w03.json",6201,512),
     ("FT_LOOKINGGLASS","ft-lookingglass","Through the Looking-Glass","V","w06.json",6301,513),
     ("FT_FALLING","ft-falling","Falling into Wonderland","B","w07.json",6401,514)]
a = s.find('<script>/* ft-1-5.js */'); b = s.find('</script>', a) + 9
sec = s[a:b]
body = ""
for mk, i_, name, hue, js, seed, k in D:
    lines = json.load(open(js))["lines"]; assert len(lines) == 133
    rc = Enc().lines(lines); cs = ",".join("[ids[%d], %s, %s]" % tuple(c) for c in cuts_for(lines, seed))
    body += """  if (mk === "%s") {
    var %s = (function () { /* traced whole from Misty's ChatGPT picture (%s, Dec 8): 133 scene lines + 7 tricky */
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
last = '  RH.make.FT_CARDS = function () { return build("FT_CARDS"); };\n'
assert sec.count(last) == 1
sec = sec.replace(last, last + "".join('  RH.make.%s = function () { return build("%s"); };\n' % (d[0], d[0]) for d in D))
sec = sec.replace("Cinderella 1-5 and Alice in Wonderland 1-5 (Dec 7,", "Cinderella 1-5 and Alice in Wonderland 1-9 (Dec 7; Alice 6-9 added Dec 8,", 1)
s = s[:a] + sec + s[b:]
old = '    { id: "ft-cards", name: "A Pack of Cards", hue: "P", make: "FT_CARDS", k: 510 }\n'
assert s.count(old) == 1
new = old.rstrip('\n') + ',\n' + ',\n'.join('    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }' % (d[1], d[2], d[3], d[0], d[6]) for d in D) + '\n'
s = s.replace(old, new)
open('/home/claude/work/fairytales.html', 'w').write(s)
print(len(s))
