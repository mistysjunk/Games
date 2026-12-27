"""Dec 26 (eighth job): new chapter Mermaids (7, random order) in Ribbon Hunt Tales and Magic. Already run, do not run again."""
import re,random
G='/home/claude/games/'
exec(open(G+'tools/dec9/add5.py').read().split("def add(path")[0].replace("Dec 9)","Dec 26)")); W=G+'tools/dec26h/'
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
D=[("MT_LANTERN","mt-lantern","The Seahorse Lantern Mermaids","B","m1.json",2335,535),("MT_RING","mt-ring","The Diamond Ring Mermaids","P","m2.json",2336,536),
("MT_DIAMOND","mt-diamond","The Giant Diamond Mermaids","V","m3.json",2337,537),("MT_BUBBLES","mt-bubbles","The Giant Bubble Mermaids","G","m4.json",2338,538),
("MT_TREASURE","mt-treasure","The Treasure Chest Mermaids","O","m5.json",2339,539),("MT_PEARL","mt-pearl","The Giant Pearl Mermaids","R","m6.json",2340,540),
("MT_BOTTLE","mt-bottle","The Ship in a Bottle Mermaids","B","m7.json",2341,541)]
P=G+'fairytales.html'; s=open(P).read()
an='})(RH);\n    var a = RH.art[mk];'; s=one(s,an,''.join(block(d[0],d[2],d[4],d[5]) for d in D)+an)
l='  RH.make.GN_FEATHERFAN = function () { return build("GN_FEATHERFAN"); };\n'; s=one(s,l,l+''.join('  RH.make.%s = function () { return build("%s"); };\n'%(d[0],d[0]) for d in D))
random.SystemRandom().shuffle(D); i=s.index('RH.CHAPTERS = ['); j=s.index('\n  ]}\n];',i)
s=s[:j]+'\n  ]},\n  { name: "Mermaids", items: [\n'+',\n'.join('    { id: "%s", name: "%s", hue: "%s", make: "%s", k: %d }'%(d[1],d[2],d[3],d[0],d[6]) for d in D)+s[j:]
s=one(s,'Chapters: Alice in Wonderland and Genies,','Chapters: Alice in Wonderland, Genies and Mermaids,'); open(P,'w').write(s)
f=G+'index.html'; w=open(f).read(); w=one(w,'<span>Alice in Wonderland, Genies</span>','<span>Alice in Wonderland, Genies, Mermaids</span>'); open(f,'w').write(w)
f=G+'sw.js'; w=open(f).read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-70";   // Dec 26: Mermaids chapter in Tales and Magic',w); assert n==1; open(f,'w').write(w)
