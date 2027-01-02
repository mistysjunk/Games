"""python3 shuffle_two.py [rainbow-ribbon-fairies] [fairy-boutique] : new random order inside each chapter, look-alikes never side by side. Use this one for these two games from now on (Dec 31 move, Jan 1 third job added). Run again ONLY if Misty asks. ids and k never change. Never tell her the order."""
import re,random,sys
R=random.SystemRandom()
LA={'rainbow-ribbon-fairies':['weddingcake rosecake','dandelion dandybrook dandyglide dandyswing','chandelier-b chandelierdrops','lanternkey crystallantern','jewelornament ornamentchest','grandtiara tiarafairy crownjewel','paperdoll doll dollwardrobe','musicbox grandmusicbox carousel royalballet','royalballet balletshoes','jewelheel balletshoes','cameo crownjewel','crowncarriage perfcarriage','birdhouse dreamhouse dollhouse storybook','doll dollwardrobe','polkasun dollwardrobe dressroom dresscloset dressshop','daisy sunplay hibiscus lilytulip daisyjar','peafan glove lacefan','hatbox hatshop','purse bowpurse suitcase','dresscloset dressshop dressroom fashion','tiarafairy crownjewel pearlchest treasurecave fivefriends','balloon balloons','jewelheel dressroom','masquerade lacefan','hatmagic cakeballet traydancers pianoconcert vanityrunway cosmetics jewelboutique supperclub','jewelboutique cameo crownjewel jewelornament','cakeballet weddingcake rosecake','cakeballet royalballet balletshoes musicbox grandmusicbox','vanityrunway fashion dressroom'],
 'fairy-boutique':['bubblebath clawtub bubbletub','perfumeshop perffactory','atomizer roseperfume diamondperfume winkperfume bowbottle perfumefairies jewelperf','rollers hairspray hairdryer salonbrush shampoo','beautyshop beautytable','dresstable tiaravanity fairytray candyvanity','lipstairs lippalace lipgift lipfactory lipgloss jumbolip sixtieslip pearllip lipstickfairies liptray queenlip lipstickmirror lipcompact lipstick','mascshop mascfairy masccase polkadot lashvanity','powderbowl powdercompact powderpuff puffjar powderjar rosepowder rosecompact mirrorfairies kisscompact jarvanity','spillpolish nailsalon nailfairy','shadowpalette shadowplay','palacevanity makeupmirror']}
for g in sys.argv[1:]:
    AL=[set(a.split()) for a in LA[g]]; f=f'/home/claude/games/{g}.html'; s0=s=open(f).read(); seen=set()
    for name in re.findall(r'\n  \{ name: "([^"]+)", items: \[',s0):
        a=s.index('\n  { name: "%s", items: ['%name); a=s.index('[',a)+1; b=s.index('\n  ]',a); L=s[a:b].split('\n')
        c=[i for i,l in enumerate(L) if re.match(r'\s*\{ id: "',l)]; old=[L[i].rstrip().rstrip(',') for i in c]; idn=[re.search(r'id: "\w+-([\w-]+)"',x)[1] for x in old]; n=len(old); seen|=set(idn)
        cost=lambda p: sum((abs(p[j]-p[j+1])==1)+any({idn[p[j]],idn[p[j+1]]}<=q for q in AL) for j in range(n-1))+sum(p[j]==j for j in range(n))
        p=list(range(n)); R.shuffle(p); z=cost(p)
        while z:
            i,j=R.randrange(n),R.randrange(n); p[i],p[j]=p[j],p[i]; y=cost(p)
            if y<=z or R.random()<.02: z=y
            else: p[i],p[j]=p[j],p[i]
        for j,i in enumerate(c): L[i]=old[p[j]]+(',' if j<n-1 else '')
        s=s[:a]+'\n'.join(L)+s[b:]; print(g,name,n,'left',z)
    miss=set().union(*AL)-seen; assert not miss,miss
    q=lambda u: sorted(re.sub(r',$','',l) for l in u.split('\n')); assert q(s)==q(s0); open(f,'w').write(s)
