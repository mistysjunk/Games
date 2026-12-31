"""python3 shuffle_some.py game [game ...] : new random order for those one-chapter games only (file names without .html), look-alikes never side by side. Run again ONLY if Misty asks. ids and k never change. Never tell her the order."""
import re,random,sys
R=random.SystemRandom(); T=open('/home/claude/games/tools/dec31g/shuffle_ages.py').read()
LA={'fairies-through-the-ages':eval(re.search(r'^AL=(\[.*\])$',T,re.M)[1]),
 'rainbow-ribbon-fairies':['weddingcake rosecake','dandelion dandybrook dandyglide dandyswing','musicbox grandmusicbox carousel royalballet','crowncarriage perfcarriage','birdhouse dreamhouse storybook','daisy sunplay hibiscus lilytulip'],
 'beauty-palace':['peafan glove','lippalace lipstairs']}
for g in sys.argv[1:]:
    AL=[set(a.split()) for a in LA.get(g,[])]; f=f'/home/claude/games/{g}.html'
    s=open(f).read(); M=list(re.finditer(r'\n  \{ name: "[^"]+", items: \[',s)); assert len(M)==1; a=M[0].end(); b=s.index('\n  ]',a); L=s[a:b].split('\n')
    c=[i for i,l in enumerate(L) if re.match(r'\s*\{ id: "',l)]; old=[L[i].rstrip().rstrip(',') for i in c]; ident=[re.search(r'id: "\w+-([\w-]+)"',x)[1] for x in old]; n=len(old)
    miss=set().union(*AL)-set(ident); assert not miss,miss
    cost=lambda p: sum((abs(p[j]-p[j+1])==1)+any({ident[p[j]],ident[p[j+1]]}<=q for q in AL) for j in range(n-1))+sum(p[j]==j for j in range(n))
    p=list(range(n)); R.shuffle(p); z=cost(p)
    while z:
        i,j=R.randrange(n),R.randrange(n); p[i],p[j]=p[j],p[i]; y=cost(p)
        if y<=z or R.random()<.02: z=y
        else: p[i],p[j]=p[j],p[i]
    for j,i in enumerate(c): L[i]=old[p[j]]+(',' if j<n-1 else '')
    t=s[:a]+'\n'.join(L)+s[b:]; q=lambda u: sorted(re.sub(r',$','',l) for l in u.split('\n')); assert q(s)==q(t); open(f,'w').write(t); print(g,n,'moved',sum(p[j]!=j for j in range(n)),'left',z)
