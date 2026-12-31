"""Dec 31 2026 (ninth job): Beauty Palace is gone. 5 of its drawings went to Fairy Boutique, 7 to Rainbow Ribbon Fairies, and 13 dress-up drawings went from Fairy Boutique to Rainbow Ribbon Fairies.
Already run, do not run again. Ids, k numbers and save keys did not change."""
import re
G='/home/claude/games/'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
rd=lambda f: open(G+f).read()
def wr(f,s): open(G+f,'w').write(s)
F,R,B='fairy-boutique.html','rainbow-ribbon-fairies.html','beauty-palace.html'
fb,rr,bp=rd(F),rd(R),rd(B)
BR=['bp-parasol','bp-hatbox','bp-purse','bp-queen','bp-fashion','bp-peafan','bp-glove']
BF1=['bp-jewelperf','bp-bubblebath']; BF2=['bp-lipstairs','bp-lippalace','bp-polkadot']
FR=['b3-hatshop','b3-dresscloset','b3-dressshop','b3-dressroom','b3-tiarafairy','b3-crownjewel','b3-jewelheel','b3-ribbonswing','b3-pearlchest','b3-bowpurse','b3-daisyjar','b3-balloons','b3-fivefriends']
line=lambda s,i: re.search(r'(?m)^    \{ id: "%s", name: .*\}(?=,?$)'%i,s)[0]
mk=lambda l: re.search(r'make: "(\w+)"',l)[1]
def take(s,i,cut):
    l=line(s,i); m=mk(l); st='  if (mk === "%s") {\n'%m; end='    H.art.%s = %s;\n  }\n'%(m,m)
    assert s.count(st)==1; x=s.index(st); y=s.index(end,x)+len(end); b=s[x:y]; assert b.count('if (mk ===')==1
    if cut:
        s=s[:x]+s[y:].lstrip('\n'); s=one(s,'  RH.make.%s = function () { return build("%s"); };\n'%(m,m),'')
        s=re.sub(r'(?m)^    \{ id: "%s", name: .*\n'%i,'',s)
    return s,l,m,b
def put(s,sec,got):
    x=s.index('<script>/* %s */'%sec); y=s.index('</script>',x); t=s[x:y]
    t=one(t,'})(RH);\n    var a = RH.art[mk];',''.join(b+'\n' for _,_,b in got)+'})(RH);\n    var a = RH.art[mk];')
    t=one(t,'  RH.make = RH.make || {};\n','  RH.make = RH.make || {};\n'+''.join('  RH.make.%s = function () { return build("%s"); };\n'%(m,m) for _,m,_ in got))
    return s[:x]+t+s[y:]
def lst(s,ch,got):
    a='  { name: "%s", items: [\n'%ch; return one(s,a,a+''.join(l+',\n' for l,_,_ in got))
g=lambda ids: [take(bp,i,False)[1:] for i in ids]
frm=[]
for i in FR: fb,*q=take(fb,i,True); frm.append(q)
fb=re.sub(r'\},\n  \]\}','}\n  ]}',fb)
rr=put(rr,'ta-1-5.js',g(BR)); rr=put(rr,'fb-21-30.js',frm); rr=lst(rr,'Rainbow Ribbon Fairies',g(BR)+frm)
fb=put(fb,'fb-21-30.js',g(BF1+BF2)); fb=lst(fb,'Fairy Beauty Boutique',g(BF1)); fb=lst(fb,'Makeup Fairies',g(BF2))
# marks and half-done places: once on each device per old game, only ticked off when there was a save to read
def carry(s,srcs):
    js='['+', '.join('["%s", "%s", [%s]]'%(k,t,', '.join('"%s"'%i for i in ids)) for k,t,ids in srcs)+']'
    s=one(s,'  function progStore() {','''  /* Dec 31: Beauty Palace was split between Fairy Boutique and Rainbow Ribbon Fairies, and 13 dress-up drawings moved from Boutique to Rainbow:
     once on each device, bring their Found marks and half-done places over (ticked off only once there was a save to read; the old save is never changed) */
  %s.forEach(function (mv) {
    try {
      var tick = KEY + "-from-" + mv[1], a1 = localStorage.getItem(mv[0]), a2 = localStorage.getItem(mv[0] + "-prog");
      if ((!a1 && !a2) || localStorage.getItem(tick) !== null) return;
      var o1 = JSON.parse(a1 || "null") || {}, o2 = JSON.parse(a2 || "null") || {}, sv = JSON.parse(localStorage.getItem(KEY) || "null") || {}, n = 0;
      if (!Array.isArray(sv.solved)) sv.solved = [];
      if (!sv.gone || typeof sv.gone !== "object") sv.gone = {}; if (!sv.when || typeof sv.when !== "object") sv.when = {};
      mv[2].forEach(function (id) {
        if (Array.isArray(o1.solved) && o1.solved.indexOf(id) >= 0 && sv.solved.indexOf(id) < 0) { sv.solved.push(id); n++; }
        ["gone", "when"].forEach(function (w) { var v = o1[w] ? +o1[w][id] : 0; if (v > (+sv[w][id] || 0)) { sv[w][id] = v; n++; } });
        var p = o2.d && o2.d[id]; if (p && (!PROG.d[id] || (+p.at || 0) > PROG.d[id].at)) PROG.d[id] = p;
      });
      PROG = cleanProg(PROG);
      if (n) localStorage.setItem(KEY, JSON.stringify(sv));
      localStorage.setItem(PKEY, JSON.stringify(PROG));
      localStorage.setItem(tick, "1");
    } catch (e) {}
  });
  function progStore() {'''%js)
    return one(s,'PMAX = 80;','PMAX = 160;')
fb=carry(fb,[('ribbon-hunt-bp-v1','bp',BF1+BF2)]); rr=carry(rr,[('ribbon-hunt-bp-v1','bp',BR),('ribbon-hunt-fb-v1','fb',FR)])
# a saved progress file from Beauty Palace can be loaded in either game
for n in 'fr':
    s,game=(fb,'ribbon-hunt-fairy-boutique') if n=='f' else (rr,'rainbow-ribbon-fairies')
    s=one(s,'      if (!data || data.game !== "%s"'%game,'''      if (data && data.game === "beauty-palace" && data.keys && typeof data.keys === "object") {   /* Dec 31: a Beauty Palace file: use its marks */
        var pk = {}; pk[KEY] = data.keys["ribbon-hunt-bp-v1"]; pk[PKEY] = data.keys["ribbon-hunt-bp-v1-prog"]; data = { game: "%s", keys: pk };
      }
      if (!data || data.game !== "%s"'''%(game,game))
    if n=='f': fb=s
    else: rr=s
wr(F,fb); wr(R,rr)
# Beauty Palace's old address just opens My Games now
wr(B,'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>My Games</title><meta http-equiv="refresh" content="4;url=index.html"><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#080b26;color:#ece9ff;font:20px/1.5 system-ui,sans-serif;text-align:center;padding:24px;box-sizing:border-box}a{color:#fff3cf}</style></head>
<body><p>These drawings moved into Fairy Boutique and Rainbow Ribbon Fairies.<br><a href="index.html">Open My Games</a></p></body></html>
''')
i=rd('index.html'); i,c=re.subn(r'<a class="g" href="beauty-palace\.html">.*?</a>\n','',i); assert c==1; wr('index.html',i)
w=rd('sw.js'); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-93";   // Dec 31: Beauty Palace split between Fairy Boutique and Rainbow Ribbon Fairies',w)
for x in ('icon-beauty-palace-180.png','icon-beauty-palace-192.png','icon-beauty-palace-512.png','beauty-palace.webmanifest'): w=one(w,'"%s", '%x,'') if '"%s", '%x in w else one(w,', "%s"'%x,'')
wr('sw.js',w)
