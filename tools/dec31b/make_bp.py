"""Dec 31: makes beauty-palace.html (Ribbon Hunt Fairy Beauty Palace) from the Fairies Through the Ages engine, with 7 new drawings. Already run, do not run again."""
import re,random,json
G='/home/claude/games/'; O=G+'beauty-palace.html'; NAME='Ribbon Hunt Fairy Beauty Palace'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def cut(s,a,b,new,after=0): i=s.index(a,after); j=s.index(b,i); return s[:i]+new+s[j:]
exec(open(G+'tools/dec9/add5.py').read().split('def add(')[0].replace("Dec 9)","Dec 31)"))
W=G+'tools/dec31b/'
D=[("BP_BUBBLEBATH","bp-bubblebath","The Bubble Bath Fairies","B","q1.json",2501,701),("BP_POLKADOT","bp-polkadot","The Polka Dot Mascara Fairy","P","q2.json",2502,702),
("BP_LIPPALACE","bp-lippalace","The Lipstick Palace Fairies","R","q3.json",2503,703),("BP_LIPSTAIRS","bp-lipstairs","The Lipstick Staircase Fairies","V","q4.json",2504,704),
("BP_JEWELPERF","bp-jewelperf","The Jeweled Perfume Fairies","V","q5.json",2505,705),("BP_PURSE","bp-purse","The Fairies Inside the Purse","P","q6.json",2506,706),
("BP_FASHION","bp-fashion","The Fashion Show Fairies","O","q7.json",2507,707)]
s=open(G+'fairies-through-the-ages.html').read()
c=s.index('<script>/* ta-1-5.js */'); d=s.index('</script>',c); x=s[c:d]
i=re.search(r'\n  if \(mk === "\w+"\) \{',x).start(); j=x.index('\n})(RH);\n    var a = RH.art[mk];')
x=x[:i+1]+''.join(block(q[0],q[2],q[4],q[5]) for q in D)+x[j+1:]
i=x.index('  RH.make.TA_FLAPPER'); j=x.rindex('})();'); x=x[:i]+''.join('  RH.make.%s = function () { return build("%s"); };\n'%(q[0],q[0]) for q in D)+x[j:]
x=x.replace('ta-1-5.js','bp-1.js'); x=re.sub(r'/\* Ribbon Hunt Through the Ages[^\n]*','/* '+NAME+' - drawings (Dec 31 2026; 140 lines, 7 tricky, traced from Misty\'s ChatGPT pictures; each drawing is built only when she first opens it) */',x,count=1)
s=s[:c]+x+s[d:]
L=['    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }'%(q[1],q[2],q[3],q[0],q[6]) for q in D]; random.SystemRandom().shuffle(L)
s=cut(s,'/* Fairies Through the Ages - the chapter list','</script>','/* '+NAME+' - the chapter list (new game, Dec 31 2026). One chapter; new drawings go in at a random place. */\nRH.VERSION = 1;\nRH.CHAPTERS = [\n  { name: "Fairy Beauty Palace", items: [\n'+',\n'.join(L)+'\n  ]}\n];\n')
s=cut(s,'  var CAME = {}, CAMEG = {}, CAMEW = {};','  function progStore()','')
s=one(s,'    Object.keys(CAME).forEach(function (id) { solved[id] = true; }); mergeT(gone, CAMEG); mergeT(when, CAMEW);\n','')
s=cut(s,'      if (data && data.game === "rainbow-ribbon-fairies"','      if (!data || data.game !== "fairies-through-the-ages"','')
s=s.replace('ribbon-hunt-fta-v1','ribbon-hunt-bp-v1').replace('ribbonfta','ribbonbp').replace('fairies-through-the-ages','beauty-palace').replace('Fairies-Through-the-Ages','Fairy-Beauty-Palace').replace('Fairies Through the Ages',NAME)
open(O,'w').write(s)
m=json.load(open(G+'fairy-boutique.webmanifest')); m['name']=NAME; m['short_name']='Beauty Palace'
t=json.dumps(m,indent=1).replace('fairy-boutique','beauty-palace'); open(G+'beauty-palace.webmanifest','w').write(t+'\n')
p=open(G+'index.html').read(); a='<a class="g" href="fairy-boutique.html">'; p=one(p,a,'<a class="g" href="beauty-palace.html"><img src="icon-beauty-palace-192.png" alt=""><div><b>'+NAME+'</b></div></a>\n'+a); open(G+'index.html','w').write(p)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-86";   // Dec 31: new game Ribbon Hunt Fairy Beauty Palace',w); assert n==1
n='beauty-palace'; w=one(w,'"fairies-through-the-ages.webmanifest"]','"fairies-through-the-ages.webmanifest", "icon-%s-180.png", "icon-%s-192.png", "icon-%s-512.png", "%s.html", "%s.webmanifest"]'%((n,)*5)); open(G+'sw.js','w').write(w)
