"""Dec 26 2026: Ribbon Hunt Fairytales renamed Ribbon Hunt Tales and Magic, and the Genies chapter moved into it from Rainbow Ribbon Fairies.
Already run, do not run again. The file name (fairytales.html), save key and progress-file mark did not change, so nothing is lost."""
import re
G='/home/claude/games/'; P=G+'fairytales.html'; R=G+'rainbow-ribbon-fairies.html'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
r=open(R).read(); s=open(P).read()
a=r.index('  { name: "Genies", items: ['); e=r.index('  { name: "Circus Fairies", items: ['); chap=r[a:e]; r=r[:a]+r[e:]
IDS=re.findall(r'id: "([^"]+)"',chap); MK=re.findall(r'make: "(\w+)"',chap); assert len(IDS)==len(MK)==11
blks='';mks=''
for mk in MK:
    st='  if (mk === "%s") {\n'%mk; end='    H.art.%s = %s;\n  }\n'%(mk,mk); assert r.count(st)==1
    x=r.index(st); y=r.index(end,x)+len(end); blks+=r[x:y]+'\n'; r=r[:x]+r[y:]
    l='  RH.make.%s = function () { return build("%s"); };\n'%(mk,mk); r=one(r,l,''); mks+=l
an='})(RH);\n    var a = RH.art[mk];'; s=one(s,an,blks+an); l='  RH.make.FT_MIRROR = function () { return build("FT_MIRROR"); };\n'; s=one(s,l,l+mks)
i=s.index('RH.CHAPTERS = ['); j=s.index('\n  ]}\n];',i); s=s[:j]+'\n  ]},\n'+chap.rstrip().rstrip(',')+s[j+len('\n  ]}'):]
# progress: genie marks and half-done places come over once on each device
s=one(s,'  var CAME = {};\n','  var CAME = {}, CAMEG = {}, CAMEW = {};\n')
s=one(s,'Object.keys(CAME).forEach(function (id) { solved[id] = true; });\n','Object.keys(CAME).forEach(function (id) { solved[id] = true; }); mergeT(gone, CAMEG); mergeT(when, CAMEW);\n')
s=one(s,'  function progStore() {','''  /* Dec 26: the Genies moved here from Rainbow Ribbon Fairies: once on each device, bring their marks and half-done places over */
  try {
    if (localStorage.getItem(KEY + "-genies-moved") === null) {
      var IDSG = %s;
      var g1 = JSON.parse(localStorage.getItem("ribbon-hunt-rrf-v1") || "null") || {}, g2 = cleanProg(JSON.parse(localStorage.getItem("ribbon-hunt-rrf-v1-prog") || "null"));
      IDSG.forEach(function (id) {
        if (INDEX[id] === undefined) return;
        if (Array.isArray(g1.solved) && g1.solved.indexOf(id) >= 0) CAME[id] = true;
        if (g1.gone && +g1.gone[id] > 0) CAMEG[id] = +g1.gone[id];
        if (g1.when && +g1.when[id] > 0) CAMEW[id] = +g1.when[id];
        if (g2.d[id] && (!PROG.d[id] || g2.d[id].at > PROG.d[id].at)) PROG.d[id] = g2.d[id];
      });
      PROG = cleanProg(PROG);
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      if (Object.keys(CAME).length || Object.keys(CAMEG).length) {   // write them into this game's own save before ticking the step off
        var svg = JSON.parse(localStorage.getItem(KEY) || "null") || {};
        if (!Array.isArray(svg.solved)) svg.solved = [];
        Object.keys(CAME).forEach(function (id) { if (svg.solved.indexOf(id) < 0) svg.solved.push(id); });
        svg.gone = mergeT(svg.gone || {}, CAMEG); svg.when = mergeT(svg.when || {}, CAMEW);
        localStorage.setItem(KEY, JSON.stringify(svg));
      }
      localStorage.setItem(KEY + "-genies-moved", "1");
    }
  } catch (e) {}
  function progStore() {'''%('['+', '.join('"%s"'%x for x in IDS)+']'))
s=one(s,'      if (!data || data.game !== "ribbon-hunt-fairytales"','''      if (data && data.game === "rainbow-ribbon-fairies" && data.keys && typeof data.keys === "object") {   /* Dec 26: an older Rainbow Ribbon Fairies file can hold the genie marks: use just those */
        var fk = {};
        try {
          var f1 = JSON.parse(data.keys["ribbon-hunt-rrf-v1"] || "null") || {}, f2 = cleanProg(JSON.parse(data.keys["ribbon-hunt-rrf-v1-prog"] || "null")), pick = function (o) { var q = {}; Object.keys(o || {}).forEach(function (id) { if (INDEX[id] !== undefined) q[id] = o[id]; }); return q; };
          f2.d = pick(f2.d); f2.last = null;
          fk[KEY] = JSON.stringify({ solved: (Array.isArray(f1.solved) ? f1.solved : []).filter(function (id) { return INDEX[id] !== undefined; }), gone: pick(f1.gone), when: pick(f1.when) }); fk[PKEY] = JSON.stringify(f2);
        } catch (e) {}
        data = { game: "ribbon-hunt-fairytales", keys: fk };
      }
      if (!data || data.game !== "ribbon-hunt-fairytales"''')
# the name
s=s.replace('Ribbon Hunt Fairytales','Ribbon Hunt Tales and Magic'); s=one(s,'"Fairytales-progress-"','"Tales-and-Magic-progress-"'); s=one(s,'That isn’t a Fairytales progress file.','That isn’t a Tales and Magic progress file.')
s=one(s,'Chapter: Alice in Wonderland, detailed storybook scenes.','Chapters: Alice in Wonderland and Genies, detailed storybook scenes.')
open(R,'w').write(r); open(P,'w').write(s)
f=G+'fairytales.webmanifest'; w=open(f).read(); w=one(w,'"name": "Ribbon Hunt Fairytales"','"name": "Ribbon Hunt Tales and Magic"'); w=one(w,'"short_name": "Fairytales"','"short_name": "Tales and Magic"'); open(f,'w').write(w)
f=G+'index.html'; w=open(f).read(); w=one(w,'<b>Ribbon Hunt Fairytales</b><span>Alice in Wonderland</span>','<b>Ribbon Hunt Tales and Magic</b><span>Alice in Wonderland, Genies</span>'); w=one(w,'Nature, Fancy Treasures, Genies, Circus','Nature, Fancy Treasures, Circus'); open(f,'w').write(w)
f=G+'sw.js'; w=open(f).read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-69";   // Dec 26: Fairytales renamed Tales and Magic, Genies moved into it',w); open(f,'w').write(w)
