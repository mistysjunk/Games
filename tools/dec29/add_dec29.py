"""Dec 29: 5 into Rainbow Ribbon Fairies (35); Fairy Boutique split in two chapters. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 29)'))
W=G+'tools/dec29/'   # the borrowed code points at dec28, so this line matters
f='rainbow-ribbon-fairies.html'; mk=re.search(r'make: "(\w+)", k: 549 ',open(G+f).read())[1]; sec=secof(f,mk)
put(f,sec,mk,'Nature Fairies',[("RR_HIBISCUS","rr-hibiscus","The Hibiscus Fairies","R","q1.json",2350,550),("RR_DANDYGLIDE","rr-dandyglide","The Dandelion Glider Fairies","L","q2.json",2351,551),("RR_DANDYBROOK","rr-dandybrook","The Dandelion Brook Fairies","B","q3.json",2352,552),("RR_SUNPLAY","rr-sunplay","The Sunflower Playground Fairies","O","q4.json",2353,553)])
put(f,sec,"RR_SUNPLAY",'Circus Fairies',[("CIR_CANDYCAROUSEL","cir-candycarousel","The Candy Carousel Fairies","P","q5.json",2354,554)])
# split: makeup drawings into their own chapter, order kept, ids and k numbers untouched
M='lipgift puffjar liptray jarvanity powderjar lipstickmirror lipcompact lashvanity shadowpalette rosepowder mascshop sixtieslip lipstick masccase lipstickfairies powderpuff jumbolip mascfairy lipfactory kisscompact pearllip powderbowl makeupset mirrorfairies rosecompact powdercompact nailsalon nailfairy'.split()
p=G+'fairy-boutique.html'; s=open(p).read(); a=s.index('  { name: "Fairy Beauty Boutique", items: ['); a=s.index('\n',a)+1; b=s.index('\n  ]',a)
L=[l.rstrip(',') for l in s[a:b].split('\n') if '{ id:' in l]; assert len(L)==57; C=[l for l in s[a:b].split('\n') if '{ id:' not in l]; assert len(C)==1
mk_=[l for l in L if re.search(r'id: "b3-([^"]*)"',l)[1] in M]; rest=[l for l in L if l not in mk_]; assert len(mk_)==len(M)==28 and len(rest)==29
s=s[:a]+C[0]+'\n'+',\n'.join(rest)+'\n  ]},\n  { name: "Makeup Fairies", items: [\n'+',\n'.join(mk_)+s[b:]; open(p,'w').write(s)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-74";   // Dec 29: 5 more in Rainbow Ribbon Fairies, Fairy Boutique in two chapters',w); assert n==1; open(G+'sw.js','w').write(w)
