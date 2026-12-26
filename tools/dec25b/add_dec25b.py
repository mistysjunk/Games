"""Dec 25 (second batch): 2 into 1950s Housewife Fairies (now 14), 3 into Fairy Boutique (now 46), each at a random place in its chapter. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 25)"))
W=G+'tools/dec25b/'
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
AG=[("FA_CLEANING","fa-cleaning","The Spring Cleaning Fairies","V","q1.json",2427,627),("FA_CLOTHESLINE","fa-clothesline","The Clothesline Fairies","B","q2.json",2428,628)]
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
put('fairies-through-the-ages.html',secof('fairies-through-the-ages.html','FA_FRIDGE'),'FA_FRIDGE','1950s Housewife Fairies',AG)
put('fairy-boutique.html','fb-21-30.js','B3_ROSEPOWDER','Fairy Beauty Boutique',[("B3_DRESSTABLE","b3-dresstable","The Dressing Table Fairies","P","q3.json",2344,456),("B3_HAIRSPRAY","b3-hairspray","The Hair Spray and Rollers Fairies","V","q4.json",2345,457),("B3_DRESSCLOSET","b3-dresscloset","The Dress Closet Fairies","R","q5.json",2346,458)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-59";   // Dec 25: 2 more 1950s Housewife Fairies, 3 more in Fairy Boutique',w); assert n==1; open(G+'sw.js','w').write(w)
