"""Dec 18 2026: Rainbow Ribbon Fairies chapter split into Nature Fairies and Fancy Treasures; 4 drawings moved to a new 1960s Fairies chapter and 1 to Hollywood Glamour in Fairies Through the Ages.
Already run, do not run again."""
import re
G='/home/claude/games/'; P=G+'fairies-through-the-ages.html'; R=G+'rainbow-ribbon-fairies.html'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
r=open(R).read(); s=open(P).read()
items={m.group(1):m.group(0).rstrip(',') for m in re.finditer(r'    \{ id: "([^"]+)", name: [^\n]*\}(?=,?\n)',r)}
SIX=['ta-lavalamp','ta-mod','ta-hairspray','ta-nailpolish']; HOL=['ta-showgirls']; MOV=SIX+HOL
NAT=['n1-peapod','n1-dandelion','rr-dandyswing','rr-lilytulip','rr-daisy','rr-seashell','rr-balloon','rr-iceskate-b']
TRE=['rr-sewing','rr-loveletter','rr-musicbox','rr-grandmusicbox','rr-lacefan','rr-jewelegg-b','rr-chandelier-b']
# chapters in Rainbow Ribbon Fairies
a=r.index('  { name: "Rainbow Ribbon Fairies", items: ['); e=r.index('  { name: "Genies", items: ['); old=re.findall(r'id: "([^"]+)"',r[a:e])
assert sorted(old)==sorted(MOV+NAT+TRE) and len(old)==20
ch=lambda n,l:'  { name: "%s", items: [\n%s\n  ]},\n'%(n,',\n'.join(items[i] for i in l))
r=r[:a]+ch('Nature Fairies',NAT)+ch('Fancy Treasures',TRE)+r[e:]
# the drawings themselves
blks='';mks=''
for i in MOV:
    mk=re.search(r'make: "(\w+)"',items[i]).group(1); end='    H.art.%s = %s;\n  }\n'%(mk,mk)
    x=re.search(r'\n *if \(mk === "%s"\) \{\n'%mk,r).start()+1; y=r.index(end,x)+len(end); blks+=r[x:y]+'\n'; r=r[:x]+r[y:]
    l='  RH.make.%s = function () { return build("%s"); };\n'%(mk,mk); r=one(r,l,''); mks+=l
x=s.find('<script>/* ta-1-5.js */'); y=s.find('</script>',x); sec=s[x:y]; an='})(RH);\n    var a = RH.art[mk];'
sec=one(sec,an,blks+an); l='  RH.make.TA_HOLLYWOOD = function () { return build("TA_HOLLYWOOD"); };\n'; sec=one(sec,l,l+mks); s=s[:x]+sec+s[y:]
s=one(s,'  { name: "Hollywood Glamour", items: [\n',ch('1960s Fairies',SIX)+'  { name: "Hollywood Glamour", items: [\n')
h=items_h='make: "TA_HOLLYWOOD", k: 502 }\n'; s=one(s,h,h.rstrip('\n')+',\n'+items['ta-showgirls']+'\n')
s=one(s,'  function progStore() {','''  /* Dec 18: 5 more drawings moved here from Rainbow Ribbon Fairies (1960s Fairies and the showgirls): once on each device, bring their marks over */
  try {
    if (localStorage.getItem(KEY + "-moved3") === null) {
      var IDS3 = ["ta-lavalamp", "ta-mod", "ta-hairspray", "ta-nailpolish", "ta-showgirls"];
      ["ribbon-hunt-rrf-v1", "ribbon-hunt-ta-v1"].forEach(function (ok) {
        var o1 = JSON.parse(localStorage.getItem(ok) || "null") || {}, o2 = cleanProg(JSON.parse(localStorage.getItem(ok + "-prog") || "null"));
        IDS3.forEach(function (id) {
          if (INDEX[id] === undefined) return;
          if (Array.isArray(o1.solved) && o1.solved.indexOf(id) >= 0) CAME[id] = true;
          if (o1.gone && +o1.gone[id] > (CAMEG[id] || 0)) CAMEG[id] = +o1.gone[id];
          if (o1.when && +o1.when[id] > (CAMEW[id] || 0)) CAMEW[id] = +o1.when[id];
          if (o2.d[id] && (!PROG.d[id] || o2.d[id].at > PROG.d[id].at)) PROG.d[id] = o2.d[id];
        });
      });
      PROG = cleanProg(PROG);
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      /* keep the Found marks for good: write them into this game's own save before ticking the step off */
      if (Object.keys(CAME).length) {
        var sv3 = JSON.parse(localStorage.getItem(KEY) || "null") || {};
        if (!Array.isArray(sv3.solved)) sv3.solved = [];
        Object.keys(CAME).forEach(function (id) { if (sv3.solved.indexOf(id) < 0) sv3.solved.push(id); });
        sv3.gone = mergeT(sv3.gone || {}, CAMEG); sv3.when = mergeT(sv3.when || {}, CAMEW);
        localStorage.setItem(KEY, JSON.stringify(sv3));
      }
      localStorage.setItem(KEY + "-moved3", "1");
    }
  } catch (e) {}
  function progStore() {''')
open(R,'w').write(r); open(P,'w').write(s)
i=open(G+'index.html').read(); i=one(i,'<span>Nature, Through the Ages, Genies</span>','<span>Nature, Fancy Treasures, Genies</span>'); i=one(i,'<span>1920s, 1950s, Hollywood Glamour</span>','<span>1920s, 1950s, 1960s, Hollywood Glamour</span>'); open(G+'index.html','w').write(i)
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-46";   // Dec 18: Rainbow Ribbon Fairies chapters sorted; 5 drawings moved to Fairies Through the Ages',w); open(G+'sw.js','w').write(w)
