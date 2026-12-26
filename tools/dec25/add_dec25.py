"""Dec 25: 4 into 1950s Housewife Fairies (now 12), 1 into Fairy Boutique (now 43), each at a random place in its chapter. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 25)"))
W=G+'tools/dec25/'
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
import sys
AG=[("FA_VACUUM","fa-vacuum","The Vacuum Cleaner Fairies","R","z1.json",2423,623),("FA_DISHES","fa-dishes","The Washing Dishes Fairies","B","z2.json",2424,624),("FA_CUPCAKES","fa-cupcakes","The Cupcake Baking Fairies","P","z3.json",2425,625),("FA_FRIDGE","fa-fridge","The Refrigerator Fairies","O","z4.json",2426,626)]
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
put('fairies-through-the-ages.html',secof('fairies-through-the-ages.html','FA_BIGHAIR'),'FA_BIGHAIR','1950s Housewife Fairies',AG)
put('fairy-boutique.html','fb-21-30.js','B3_ROSEPERFUME','Fairy Beauty Boutique',[("B3_ROSEPOWDER","b3-rosepowder","The Rose Powder Compact Fairies","R","z5.json",2343,455)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-58";   // Dec 25: 4 more 1950s Housewife Fairies, 1 more in Fairy Boutique',w); assert n==1; open(G+'sw.js','w').write(w)
