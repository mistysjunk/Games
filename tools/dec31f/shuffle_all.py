"""Dec 31: new random order for every chapter of every game. Reusable: run again ONLY if Misty asks for a shuffle. Drawings stay in their own chapter; ids and k never change, so progress is kept. Never tell Misty the order."""
import re,random,glob
R=random.SystemRandom(); G='/home/claude/games/'
for f in sorted(glob.glob(G+'*.html')):
    s=open(f).read(); o=s; heads=[m[1] for m in re.finditer(r'\n  \{ name: "([^"]*)", items: \[',s)]
    for h in heads:
        m=re.search(r'\n  \{ name: "%s", items: \['%re.escape(h),s); a=m.end(); b=s.index('\n  ]',a); L=s[a:b].split('\n')
        c=[i for i,l in enumerate(L) if re.match(r'\s*\{ id: "',l)]; old=[L[i].rstrip().rstrip(',') for i in c]; assert all(x.endswith('}') for x in old); n=len(old); new=old[:]; best=None
        for _ in range(4000):
            R.shuffle(new); p=[old.index(x) for x in new]; bad=sum(p[j]==j for j in range(n))*2+sum(abs(p[j+1]-p[j])==1 for j in range(n-1))
            if best is None or bad<best[0]: best=(bad,new[:])
            if bad==0: break
        new=best[1]
        for j,i in enumerate(c): L[i]=new[j]+(',' if j<n-1 else '')
        s=s[:a]+'\n'.join(L)+s[b:]; print(f.split('/')[-1],repr(h),n,'moved',sum(x!=y for x,y in zip(old,new)))
    assert sorted(re.sub(r',$','',l) for l in s.split('\n'))==sorted(re.sub(r',$','',l) for l in o.split('\n'))
    if s!=o: open(f,'w').write(s)
