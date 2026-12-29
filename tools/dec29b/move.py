"""Dec 29 (second job): Candy Carousel moved from Rainbow Ribbon Fairies to Candy Fairies. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 29)'))
W=G+'tools/dec29/'
p=G+'rainbow-ribbon-fairies.html'; s=open(p).read()
def cut(a,b):
    global s; assert s.count(a)==1; i=s.index(a); j=s.index(b,i)+len(b); s=s[:i]+s[j:]
cut('  if (mk === "CIR_CANDYCAROUSEL") {','    H.art.CIR_CANDYCAROUSEL = CIR_CANDYCAROUSEL;\n  }\n\n')
cut('  RH.make.CIR_CANDYCAROUSEL = ','\n')
s,n=re.subn(r'    \{ id: "cir-candycarousel"[^\n]*\n','',s); assert n==1
s=re.sub(r',(\n  \])',r'\1',s); assert 'CANDYCAROUSEL' not in s; open(p,'w').write(s)
f='ribbon-hunt-candy-fairies.html'; put(f,secof(f,'C1_CANDYPICNIC'),'C1_CANDYPICNIC','Candy Fairies',[("C1_CANDYCAROUSEL","c-candycarousel","The Candy Carousel Fairies","P","q5.json",2935,479)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-75";   // Dec 29: Candy Carousel moved to Candy Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
