"""Dec 17: makes fairies-through-the-ages.html from rainbow-ribbon-fairies.html: keeps only The Flapper Fairies, adds 5 new drawings, and takes the flapper out of Rainbow Ribbon Fairies.
Run once, from the commit before it (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; R=G+'rainbow-ribbon-fairies.html'; O=G+'fairies-through-the-ages.html'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def drop(s,mk):
    a=re.search(r'\n *if \(mk === "%s"\) \{\n'%mk,s); e=s.index('    H.art.%s = %s;\n  }\n'%(mk,mk),a.start())+len('    H.art.%s = %s;\n  }\n'%(mk,mk))
    s=s[:a.start()+1]+s[e:]
    return one(s,'  RH.make.%s = function () { return build("%s"); };\n'%(mk,mk),'')
src=open(R).read(); items=re.findall(r'    \{ id: "[^\n]*?make: "(\w+)"[^\n]*\n',src)
FL='    { id: "ta-flapper", name: "The Flapper Fairies", hue: "P", make: "TA_FLAPPER", k: 501 }'
# ---- new game
s=src
a=s.index('<script>/* fb-21-30.js */'); s=s[:a]+s[s.index('<script>/* ta-1-5.js */'):]   # that section only held the two nature drawings
for mk in items:
    if mk!='TA_FLAPPER' and not mk.startswith('N1_'): s=drop(s,mk)
a=s.index('RH.CHAPTERS = ['); b=s.index('</script>',a)
s=s[:a]+'RH.CHAPTERS = [\n  { name: "Fairies 1920s", items: [\n'+FL+'\n  ]}\n];\n'+s[b:]
a=s.index('/* Dec 11: 9 drawings taken out'); b=s.index('RH.VERSION = 1;')
s=s[:a]+'/* Fairies Through the Ages - the chapter list (Dec 17 2026; built from Rainbow Ribbon Fairies). One chapter per decade, Fairies 1920s first. */\n'+s[b:]
# save spot and one-time carry over of the flapper
s=one(s,'var KEY = "ribbon-hunt-rrf-v1"','var KEY = "ribbon-hunt-fta-v1"')
a=s.index('  /* Nov 1: the drawings with 100 lines or more moved here'); b=s.index('  function progStore() {')
s=s[:a]+'''  var CAME = {}, CAMEG = {}, CAMEW = {};
  /* Dec 17: The Flapper Fairies moved here from Rainbow Ribbon Fairies (and before that from Through the Ages): once on each device, bring its Found mark and half-done place over */
  try {
    if (localStorage.getItem(KEY + "-moved") === null) {
      ["ribbon-hunt-rrf-v1", "ribbon-hunt-ta-v1"].some(function (ok) {
        var o1 = JSON.parse(localStorage.getItem(ok) || "null");
        if (!o1) return false;
        if (Array.isArray(o1.solved)) o1.solved.forEach(function (id) { if (typeof id === "string" && INDEX[id] !== undefined) CAME[id] = true; });
        Object.keys(INDEX).forEach(function (id) { if (o1.gone && +o1.gone[id] > 0) CAMEG[id] = +o1.gone[id]; if (o1.when && +o1.when[id] > 0) CAMEW[id] = +o1.when[id]; });
        var o2 = cleanProg(JSON.parse(localStorage.getItem(ok + "-prog") || "null"));
        Object.keys(o2.d).forEach(function (id) { if (INDEX[id] !== undefined && (!PROG.d[id] || o2.d[id].at > PROG.d[id].at)) PROG.d[id] = o2.d[id]; });
        return true;
      });
      PROG = cleanProg(PROG);
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      localStorage.setItem(KEY + "-moved", "1");
    }
  } catch (e) {}
'''+s[b:]
s=one(s,'    Object.keys(CAME).forEach(function (id) { solved[id] = true; });','    Object.keys(CAME).forEach(function (id) { solved[id] = true; }); mergeT(gone, CAMEG); mergeT(when, CAMEW);')
a=s.index('      if (data && data.game === "ribbon-hunt-fairy-boutique"'); b=s.index('      if (!data || data.game !== "rainbow-ribbon-fairies"')
s=s[:a]+'''      if (data && data.game === "rainbow-ribbon-fairies" && data.keys && typeof data.keys === "object") {   /* Dec 17: a Rainbow Ribbon Fairies file can hold the marks for the flapper: use just those */
        var fk = {};
        try {
          var f1 = JSON.parse(data.keys["ribbon-hunt-rrf-v1"] || "null") || {}, f2 = cleanProg(JSON.parse(data.keys["ribbon-hunt-rrf-v1-prog"] || "null")), pick = function (o) { var r = {}; Object.keys(o || {}).forEach(function (id) { if (INDEX[id] !== undefined) r[id] = o[id]; }); return r; };
          f2.d = pick(f2.d); f2.last = null;
          fk[KEY] = JSON.stringify({ solved: (Array.isArray(f1.solved) ? f1.solved : []).filter(function (id) { return INDEX[id] !== undefined; }), gone: pick(f1.gone), when: pick(f1.when) }); fk[PKEY] = JSON.stringify(f2);
        } catch (e) {}
        data = { game: "fairies-through-the-ages", keys: fk };
      }
'''+s[b:]
s=re.sub(r'        try \{ db\.doc\("data/users/" \+ uid \+ "/ribbonfb"\)[^\n]*\n','',s)
s=s.replace('ribbonrrf','ribbonfta').replace('"rainbow-ribbon-fairies" && data.keys','@@KEEP@@').replace('rainbow-ribbon-fairies','fairies-through-the-ages').replace('@@KEEP@@','"rainbow-ribbon-fairies" && data.keys')
s=s.replace('a Rainbow Ribbon Fairies file can hold','a @@R file can hold').replace('moved here from Rainbow Ribbon Fairies','moved here from @@R').replace('built from Rainbow Ribbon Fairies','built from @@R').replace('Rainbow Ribbon Fairies','Fairies Through the Ages').replace('Rainbow-Ribbon-Fairies','Fairies-Through-the-Ages').replace('@@R','Rainbow Ribbon Fairies')
open(O,'w').write(s)
code=open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0]; exec(code.replace("Dec 9)","Dec 17)"))
add(O,'ta-1-5.js','TA_FLAPPER',FL+'\n',
 [("FA_GRAMOPHONE","fa-gramophone","The Gramophone Dancers","V","v3.json",2401,601),
  ("FA_FEATHERFAN","fa-featherfan","The Feather Fan Fairies","B","v2.json",2402,602),
  ("FA_LIPSTICK","fa-lipstick","The Art Deco Lipstick Fairies","R","v1.json",2403,603),
  ("FA_TEAPARTY","fa-teaparty","The Jazz Age Tea Party","O","v4.json",2404,604),
  ("FA_PERFUME","fa-perfume","The Flapper Perfume Fairies","P","v5.json",2405,605)])
# ---- Rainbow Ribbon Fairies without the flapper (its saved marks stay in storage for the new game to pick up)
r=drop(src,'TA_FLAPPER'); r=one(r,FL+',\n',''); open(R,'w').write(r)
m=open(G+'rainbow-ribbon-fairies.webmanifest').read().replace('Rainbow Ribbon Fairies','Fairies Through the Ages').replace('Rainbow Fairies','Fairies Ages').replace('rainbow-ribbon-fairies','fairies-through-the-ages'); open(G+'fairies-through-the-ages.webmanifest','w').write(m)
i=open(G+'index.html').read(); t='<a class="g" href="fairy-boutique.html">'
i=one(i,t,'<a class="g" href="fairies-through-the-ages.html"><img src="icon-fairies-through-the-ages-192.png" alt=""><div><b>Fairies Through the Ages</b><span>Fairies 1920s</span></div></a>\n'+t); open(G+'index.html','w').write(i)
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-41";   // Dec 17: new game Fairies Through the Ages (Fairies 1920s); flapper moved there',w)
n='fairies-through-the-ages'; w=one(w,'"rainbow-ribbon-fairies.webmanifest"]','"rainbow-ribbon-fairies.webmanifest", "icon-%s-180.png", "icon-%s-192.png", "icon-%s-512.png", "%s.html", "%s.webmanifest"]'%((n,)*5)); open(G+'sw.js','w').write(w)
