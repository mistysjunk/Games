"""Dec 26: 2 into 1950s Housewife Fairies (now 18), 2 into 1980s Fairies (now 3), each at a random place. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 26)"))
W=G+'tools/dec26/'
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
AG=[("FA_TVNIGHT","fa-tvnight","The TV Night Fairies","B","t1.json",2431,631),("FA_SODA","fa-soda","The Soda Fountain Fairies","P","t2.json",2432,632)]
AH=[("FA_BOOMBOX","fa-boombox","The Boombox Fairies","V","t3.json",2433,633),("FA_BEAUTYSALON","fa-beautysalon","The Beauty Salon Fairies","P","t4.json",2434,634)]
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
A='fairies-through-the-ages.html'
put(A,secof(A,'FA_RECORDPLAYER'),'FA_RECORDPLAYER','1950s Housewife Fairies',AG)
put(A,secof(A,'FA_SODA'),'FA_SODA','1980s Fairies',AH)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-62";   // Dec 26: 2 more 1950s Housewife Fairies, 2 more 1980s Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
