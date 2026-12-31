"""New random order for Fairies Through the Ages only, with look-alike drawings never side by side. Run again ONLY if Misty asks. ids and k never change. Never tell her the order."""
import re,random
R=random.SystemRandom(); f='/home/claude/games/fairies-through-the-ages.html'
AL=['peacock peacockfan featherfan feathershow showgirls kickline tophat','avoncase avonparty tuppkitchen tuppparty','carnival elephant ringmaster popcorn hoop cottonspin trapeze','telephone pushphone rotaryphone switchboard','lavalounge lavadance lavalamp','beautysalon salon parlorgossip beautyparlor hairspray bighair hairthings','laundry laundromat ironing clothesline cleaning','moviecamera premiere hollywood walkfame movienight','popcorn bigpopcorn movienight','recordplayer lavalamp gramophone','makeupcase beautycounter vanity','flapper newyear teaparty gramophone','bingonight cardnight gameshow prizewheel arcade clawmachine','cakemixer cupcakes','beachday poolparty','disco rollerdisco gogoclub']
AL=[set(a.split()) for a in AL]
s=open(f).read(); m=re.search(r'\n  \{ name: "Fairies Through the Ages", items: \[',s); a=m.end(); b=s.index('\n  ]',a); L=s[a:b].split('\n')
c=[i for i,l in enumerate(L) if re.match(r'\s*\{ id: "',l)]; old=[L[i].rstrip().rstrip(',') for i in c]; ident=[re.search(r'id: "\w+-([\w-]+)"',x)[1] for x in old]; n=len(old)
assert {'peacock','peacockfan'}<=set(ident); miss=set().union(*AL)-set(ident); assert not miss,miss
def cost(p):
    return sum((abs(p[j]-p[j+1])==1)+any({ident[p[j]],ident[p[j+1]]}<=g for g in AL) for j in range(n-1))+sum(p[j]==j for j in range(n))
p=list(range(n)); R.shuffle(p); z=cost(p)
while z or abs(p.index(ident.index('peacock'))-p.index(ident.index('peacockfan')))<10:
    i,j=R.randrange(n),R.randrange(n); p[i],p[j]=p[j],p[i]; y=cost(p)
    if y<=z: z=y
    else: p[i],p[j]=p[j],p[i]
for j,i in enumerate(c): L[i]=old[p[j]]+(',' if j<n-1 else '')
t=s[:a]+'\n'.join(L)+s[b:]; q=lambda u: sorted(re.sub(r',$','',l) for l in u.split('\n')); assert q(s)==q(t); open(f,'w').write(t); print(n,'moved',sum(p[j]!=j for j in range(n)),'look-alikes side by side',z)
