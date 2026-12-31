"""Dec 31 (twelfth job): 3 into Rainbow Ribbon Fairies (67), at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31l/'   # must stay after the exec line
f='rainbow-ribbon-fairies.html'; put(f,secof(f,'RR_BALLETSHOES'),'RR_BALLETSHOES','Rainbow Ribbon Fairies',[("RR_DOLLHOUSE","rr-dollhouse","The Victorian Dollhouse Fairies","V","q1.json",2372,572),("RR_POLKASUN","rr-polkasun","The Polka Dot Sunglasses Fairies","P","q2.json",2373,573),("RR_DOLLWARDROBE","rr-dollwardrobe","The Vintage Doll Wardrobe Fairies","R","q3.json",2374,574)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-96";   // Dec 31: 3 new drawings in Rainbow Ribbon Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
