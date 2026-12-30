"""Dec 30 2026 (third job): Fairies Through the Ages, Tales and Magic and Rainbow Ribbon Fairies each became ONE mixed-up chapter; the 6 circus drawings moved from Rainbow Ribbon Fairies into Through the Ages.
Already run, do not run again. Ids, k numbers, save keys and file names did not change, so nothing is lost."""
import re,random
RN=random.SystemRandom(); G='/home/claude/games/'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
def rd(f): return open(G+f).read()
def wr(f,s): open(G+f,'w').write(s)
A,T,R='fairies-through-the-ages.html','fairytales.html','rainbow-ribbon-fairies.html'
s,ft,r=rd(A),rd(T),rd(R)
def items(chap): return [l.rstrip().rstrip(',') for l in chap.split('\n') if re.match(r'\s*\{ id: "',l)]
def chapters(t):
    m=re.search(r'\nRH\.CHAPTERS = \[\n(.*?)\n\];',t,re.S); out=[]
    for p in re.split(r'(?m)^  \{ name: ',m[1])[1:]: out.append((p.split('"')[1],items(p)))
    return m,out
def mixed(groups):   # one list; at most 3 in a row from the same old chapter, and no drawing keeps its place
    flat=[(g,x) for g,L in enumerate(groups) for x in L]
    for _ in range(2000000):
        n=flat[:]; RN.shuffle(n)
        if any(n[i][0]==n[i+1][0]==n[i+2][0]==n[i+3][0] for i in range(len(n)-3)): continue
        if any(a==b for a,b in zip(n,flat)): continue
        return [x for _,x in n]
    raise SystemExit('no mix found')
def put(t,name,groups):
    m,_=chapters(t); return t[:m.start()]+'\nRH.CHAPTERS = [\n  { name: "%s", items: [\n'%name+',\n'.join(mixed(groups))+'\n  ]}\n];'+t[m.end():]
# the circus drawings: lines, makers, list
_,rc=chapters(r); circ=[L for n,L in rc if n=="Circus Fairies"][0]; assert len(circ)==6
IDS=[re.search(r'id: "([^"]+)"',x)[1] for x in circ]; MK=[re.search(r'make: "(\w+)"',x)[1] for x in circ]; blks=mks=''
for mk in MK:
    assert mk not in s
    st='  if (mk === "%s") {\n'%mk; end='    H.art.%s = %s;\n  }\n'%(mk,mk); assert r.count(st)==1
    x=r.index(st); y=r.index(end,x)+len(end); assert r[x:y].count('if (mk ===')==1; blks+=r[x:y]+'\n'; r=r[:x]+r[y:].lstrip('\n')
    l='  RH.make.%s = function () { return build("%s"); };\n'%(mk,mk); r=one(r,l,''); mks+=l
an='})(RH);\n    var a = RH.art[mk];'; s=one(s,an,blks+an); l='  RH.make.TA_SHOWGIRLS = function () { return build("TA_SHOWGIRLS"); };\n'; s=one(s,l,l+mks)
_,sc=chapters(s); _,tc=chapters(ft)
s=put(s,"Fairies Through the Ages",[L for _,L in sc]+[circ]); ft=put(ft,"Tales and Magic",[L for _,L in tc]); r=put(r,"Rainbow Ribbon Fairies",[L for n,L in rc if n!="Circus Fairies"])
# circus marks and half-done places come over once on each device
s=one(s,'  function progStore() {','''  /* Dec 30: the 6 circus drawings moved here from Rainbow Ribbon Fairies: once on each device, bring their marks and half-done places over (only ticked off once there was a save to read) */
  try {
    var rc0 = localStorage.getItem("ribbon-hunt-rrf-v1");
    if (rc0 && localStorage.getItem(KEY + "-circus-moved") === null) {
      var IDSC = %s;
      var c1 = JSON.parse(rc0) || {}, c2 = cleanProg(JSON.parse(localStorage.getItem("ribbon-hunt-rrf-v1-prog") || "null"));
      IDSC.forEach(function (id) {
        if (INDEX[id] === undefined) return;
        if (Array.isArray(c1.solved) && c1.solved.indexOf(id) >= 0) CAME[id] = true;
        if (c1.gone && +c1.gone[id] > (CAMEG[id] || 0)) CAMEG[id] = +c1.gone[id];
        if (c1.when && +c1.when[id] > (CAMEW[id] || 0)) CAMEW[id] = +c1.when[id];
        if (c2.d[id] && (!PROG.d[id] || c2.d[id].at > PROG.d[id].at)) PROG.d[id] = c2.d[id];
      });
      PROG = cleanProg(PROG);
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      if (Object.keys(CAME).length || Object.keys(CAMEG).length) {   // write them into this game's own save before ticking the step off
        var svc = JSON.parse(localStorage.getItem(KEY) || "null") || {};
        if (!Array.isArray(svc.solved)) svc.solved = [];
        Object.keys(CAME).forEach(function (id) { if (svc.solved.indexOf(id) < 0) svc.solved.push(id); });
        svc.gone = mergeT(svc.gone || {}, CAMEG); svc.when = mergeT(svc.when || {}, CAMEW);
        localStorage.setItem(KEY, JSON.stringify(svc));
      }
      localStorage.setItem(KEY + "-circus-moved", "1");
    }
  } catch (e) {}
  function progStore() {'''%('['+', '.join('"%s"'%x for x in IDS)+']'))
wr(A,s); wr(T,ft); wr(R,r)
w=rd('index.html')
w=one(w,'<span>1920s, 1950s, 1960s, 1970s, 1980s, Hollywood Glamour</span>','<span>The decades, Hollywood and the circus, all mixed up</span>')
w=one(w,'<span>Nature, Fancy Treasures, Circus</span>','<span>Nature and fancy treasures, all mixed up</span>')
w=one(w,'<span>Alice in Wonderland, Genies, Mermaids</span>','<span>Alice in Wonderland, genies and mermaids, all mixed up</span>'); wr('index.html',w)
wr('sw.js',re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-81";   // Dec 30: three games became one mixed-up chapter each; circus moved into Through the Ages',rd('sw.js')))
