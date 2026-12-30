"""Dec 29 (third job): 1 in Fairy Beauty Boutique, 1 in Fancy Treasures, 2 in Candy Fairies. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 29)'))
W=G+'tools/dec29c/'   # must stay after the exec line
f='fairy-boutique.html'; put(f,secof(f,'B3_LIPFACTORY'),'B3_LIPFACTORY','Fairy Beauty Boutique',[("B3_CANDYVANITY","b3-candyvanity","The Candy Vanity Fairies","P","q1.json",2358,470)])
f='rainbow-ribbon-fairies.html'; put(f,secof(f,'RR_SUNPLAY'),'RR_SUNPLAY','Fancy Treasures',[("RR_JEWELBOWL","rr-jewelbowl","The Jewel Candy Bowl Fairies","V","q2.json",2355,555)])
f='ribbon-hunt-candy-fairies.html'; put(f,secof(f,'C1_CANDYCAROUSEL'),'C1_CANDYCAROUSEL','Candy Fairies',[("C1_CHOCTOWER","c-choctower","The Chocolate Tower Fairies","R","q3.json",2936,480),("C1_CRYSTALDISH","c-crystaldish","The Crystal Candy Dish Fairies","P","q4.json",2937,481)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-76";   // Dec 29: 1 in Fairy Boutique, 1 in Rainbow Ribbon Fairies, 2 in Candy Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
