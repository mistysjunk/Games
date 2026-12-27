"""Dec 27: 3 into Fairy Boutique (now 49), each at a random place. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 27)"))
W=G+'tools/dec27/'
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
put('fairy-boutique.html',secof('fairy-boutique.html','B3_DRESSCLOSET'),'B3_DRESSCLOSET','Fairy Beauty Boutique',[("B3_PEARLLIP","b3-pearllip","The Pearl Lipstick Fairy","V","p1.json",2347,459),("B3_CROWNJEWEL","b3-crownjewel","The Crown Jewel Fairy","P","p2.json",2348,460),("B3_POWDERJAR","b3-powderjar","The Powder Jar Fairy","R","p3.json",2349,461)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-71";   // Dec 27: 3 more in Fairy Boutique',w); assert n==1; open(G+'sw.js','w').write(w)
