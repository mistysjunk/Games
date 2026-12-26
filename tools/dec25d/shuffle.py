"""Dec 25: new random order for the 1950s Housewife Fairies chapter and all of Fairy Boutique. Reusable: run again ONLY if Misty asks for a shuffle. ids and k never change, so progress is kept."""
import re,random
R=random.SystemRandom(); G='/home/claude/games/'
def shuffle(f,chap):
    s=open(G+f).read(); a=s.index('  { name: "%s", items: ['%chap); b=s.index('\n  ]',a); L=s[a:b].split('\n')
    c=[i for i,l in enumerate(L) if re.match(r'\s*\{ id: "',l)]; old=[L[i].rstrip().rstrip(',') for i in c]; n=len(old); new=old[:]
    while True:
        R.shuffle(new); p=[old.index(x) for x in new]
        if all(p[j]!=j for j in range(n)) and sum(p[j+1]==p[j]+1 for j in range(n-1))<=n//8: break
    for j,i in enumerate(c): L[i]=new[j]+(',' if j<n-1 else '')
    open(G+f,'w').write(s[:a]+'\n'.join(L)+s[b:]); print(chap,n,'moved',sum(x!=y for x,y in zip(old,new)))
shuffle('fairies-through-the-ages.html','1950s Housewife Fairies'); shuffle('fairy-boutique.html','Fairy Beauty Boutique')
