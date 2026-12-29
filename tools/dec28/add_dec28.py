"""Dec 28: 8 into Fairy Boutique (57), 2 into Candy Fairies (24), at random places. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 28)"))
W=G+'tools/dec28/'
def put(f,sec,last,chap,D):
    p=G+f; s=open(p).read(); a=s.index('  { name: "%s", items: ['%chap)
    old=re.compile(r'    \{ id: [^\n]*\}(?=\n  \])').search(s,a)[0]+'\n'
    add(p,sec,last,old,D); s=open(p).read(); a=s.index('  { name: "%s", items: ['%chap); a=s.index('\n',a)+1; b=s.index('\n  ]',a)
    L=s[a:b].split('\n'); ids={d[1] for d in D}
    is_new=lambda l: any('id: "%s"'%i in l for i in ids)
    new=[l.rstrip(',') for l in L if is_new(l)]; keep=[l.rstrip(',') for l in L if not is_new(l)]
    for l in new: keep.insert(R.randrange(len(keep)+1),l)
    keep=[l if l.lstrip().startswith('/*') else l+',' for l in keep]
    i=max(i for i,l in enumerate(keep) if '{ id:' in l); keep[i]=keep[i].rstrip(',')
    open(p,'w').write(s[:a]+'\n'.join(keep)+s[b:])
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
B=[("B3_LIPGIFT","b3-lipgift","The Lipstick Gift Box Fairies","V","q1.json",2350,462),("B3_JUMBOLIP","b3-jumbolip","The Jumbo Lipstick Fairies","P","q2.json",2351,463),("B3_MASCCASE","b3-masccase","The Mascara Suitcase Fairies","R","q3.json",2352,464),("B3_MASCSHOP","b3-mascshop","The Mascara Boutique Fairies","V","q4.json",2353,465),("B3_MASCFAIRY","b3-mascfairy","The Mascara Wand Fairy","P","q5.json",2354,466),("B3_PUFFJAR","b3-puffjar","The Powder Puff Fairies","R","q6.json",2355,467),("B3_PERFFACTORY","b3-perffactory","The Perfume Factory Fairies","V","q9.json",2356,468),("B3_LIPFACTORY","b3-lipfactory","The Lipstick Factory Fairies","P","q10.json",2357,469)]
put('fairy-boutique.html',secof('fairy-boutique.html','B3_POWDERJAR'),'B3_POWDERJAR','Fairy Beauty Boutique',B)
f='ribbon-hunt-candy-fairies.html'; s=open(G+f).read(); mk=re.findall(r'k: 476 \}',s) and re.search(r'make: "(\w+)", k: 476 ',s)[1]
put(f,secof(f,mk),mk,'Candy Fairies',[("C1_GUMCARNIVAL","c-gumcarnival","The Gumball Carnival Fairies","P","q7.json",2933,477),("C1_CANDYPICNIC","c-candypicnic","The Candy Cottage Picnic","R","q8.json",2934,478)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-73";   // Dec 28: 8 more in Fairy Boutique, 2 more in Candy Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
