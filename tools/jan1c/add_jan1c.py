"""Jan 1 2027 (third job): 3 into Rainbow Ribbon Fairies (82). Already run, do not run again. shuffle_two.py was run after it because Misty asked."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Jan 1 2027)'))
W=G+'tools/jan1c/'   # must stay after the exec line
f='rainbow-ribbon-fairies.html'
D=[("COSMETICS","The Cosmetics Counter Fairies"),("JEWELBOUTIQUE","The Jewelry Boutique Fairies"),("SUPPERCLUB","The Supper Club Fairies")]
s=open(G+f).read(); assert not any('"rr-%s"'%a.lower() in s or '"%s"'%n in s for a,n in D)
put(f,secof(f,'RR_VANITYRUNWAY'),'RR_VANITYRUNWAY','Rainbow Ribbon Fairies',[("RR_"+a,"rr-"+a.lower(),n,"VPR"[i%3],"q%d.json"%(i+1),2387+i,587+i) for i,(a,n) in enumerate(D)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-100";   // Jan 1: 3 new drawings in Rainbow Ribbon Fairies, new order',w); assert n==1; open(G+'sw.js','w').write(w)
