"""Dec 17 (third batch): new chapter "Hollywood Glamour" in Fairies Through the Ages (3 new + The Hollywood Glamour Fairies moved from Rainbow Ribbon Fairies), and The Jeweled Heel Fairies into Fairy Boutique.
Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; P=G+'fairies-through-the-ages.html'; R=G+'rainbow-ribbon-fairies.html'; B=G+'fairy-boutique.html'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 17)"))
add(P,'ta-1-5.js','FA_TELEPHONE','    { id: "fa-telephone", name: "The Telephone Gossip Fairies", hue: "P", make: "FA_TELEPHONE", k: 609 }\n',
 [("FA_MOVIECAMERA","fa-moviecamera","The Movie Camera Fairies","V","g1.json",2410,610),
  ("FA_MAGNOLIA","fa-magnolia","The Magnolia Mansion Fairy","B","g2.json",2411,611),
  ("FA_VANITY","fa-vanity","The Vanity Mirror Fairies","P","g3.json",2412,612)])
# move the older Hollywood drawing
r=open(R).read(); mk='TA_HOLLYWOOD'; end='    H.art.%s = %s;\n  }\n'%(mk,mk)
a=re.search(r'\n *if \(mk === "%s"\) \{\n'%mk,r).start()+1; e=r.index(end,a)+len(end); blk=r[a:e]; r=r[:a]+r[e:]
mkl='  RH.make.%s = function () { return build("%s"); };\n'%(mk,mk); r=one(r,mkl,'')
it='    { id: "ta-hollywood", name: "The Hollywood Glamour Fairies", hue: "R", make: "TA_HOLLYWOOD", k: 502 }'; r=one(r,it+',\n',''); open(R,'w').write(r)
s=open(P).read()
x=s.find('<script>/* ta-1-5.js */'); y=s.find('</script>',x); sec=s[x:y]; an='})(RH);\n    var a = RH.art[mk];'; sec=one(sec,an,blk+'\n'+an)
l='  RH.make.FA_VANITY = function () { return build("FA_VANITY"); };\n'; sec=one(sec,l,l+mkl); s=s[:x]+sec+s[y:]
s=one(s,'make: "FA_TELEPHONE", k: 609 },\n','make: "FA_TELEPHONE", k: 609 }\n  ]},\n  { name: "Hollywood Glamour", items: [\n')
s=one(s,'make: "FA_VANITY", k: 612 }\n','make: "FA_VANITY", k: 612 },\n'+it+'\n')
s=one(s,'  function progStore() {','''  /* Dec 17: The Hollywood Glamour Fairies moved here from Rainbow Ribbon Fairies too: once on each device, bring its marks over (the step above may have run already) */
  try {
    if (localStorage.getItem(KEY + "-moved2") === null) {
      ["ribbon-hunt-rrf-v1", "ribbon-hunt-ta-v1"].forEach(function (ok) {
        var id = "ta-hollywood", o1 = JSON.parse(localStorage.getItem(ok) || "null");
        if (!o1 || INDEX[id] === undefined) return;
        if (Array.isArray(o1.solved) && o1.solved.indexOf(id) >= 0) CAME[id] = true;
        if (o1.gone && +o1.gone[id] > (CAMEG[id] || 0)) CAMEG[id] = +o1.gone[id];
        if (o1.when && +o1.when[id] > (CAMEW[id] || 0)) CAMEW[id] = +o1.when[id];
        var o2 = cleanProg(JSON.parse(localStorage.getItem(ok + "-prog") || "null"));
        if (o2.d[id] && (!PROG.d[id] || o2.d[id].at > PROG.d[id].at)) PROG.d[id] = o2.d[id];
      });
      PROG = cleanProg(PROG);
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      /* keep the Found mark for good: write it into this game's own save before ticking the step off */
      var sv = JSON.parse(localStorage.getItem(KEY) || "null");
      if (sv && CAME["ta-hollywood"]) {
        if (!Array.isArray(sv.solved)) sv.solved = [];
        if (sv.solved.indexOf("ta-hollywood") < 0) sv.solved.push("ta-hollywood");
        localStorage.setItem(KEY, JSON.stringify(sv));
      }
      localStorage.setItem(KEY + "-moved2", "1");
    }
  } catch (e) {}
  function progStore() {'''); open(P,'w').write(s)
# Fairy Boutique
b=open(B).read(); last=re.search(r'    \{ id: "b3-kisscompact"[^\n]*\n',b).group(0); p=b.index('  RH.make.B3_KISSCOMPACT ='); q=b.rfind('<script>/* ',0,p); name=re.match(r'<script>/\* (.*?) \*/',b[q:]).group(1)
add(B,name,'B3_KISSCOMPACT',last,[("B3_JEWELHEEL","b3-jewelheel","The Jeweled Heel Fairies","R","g4.json",2332,444)])
i=open(G+'index.html').read(); i=one(i,'<span>1920s and 1950s</span>','<span>1920s, 1950s, Hollywood Glamour</span>'); open(G+'index.html','w').write(i)
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-43";   // Dec 17: Hollywood Glamour chapter in Fairies Through the Ages; Jeweled Heel in Fairy Boutique',w); open(G+'sw.js','w').write(w)
