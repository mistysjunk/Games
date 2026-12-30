"""Dec 30 (second job): 3 in Fairy Beauty Boutique, 1 in Fancy Treasures, 1 in Mermaids, 1 in Genies. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 30)'))
W=G+'tools/dec30b/'   # must stay after the exec line
f='fairy-boutique.html'
put(f,secof(f,'B3_SHAMPOO'),'B3_SHAMPOO','Fairy Beauty Boutique',[("B3_HATSHOP","b3-hatshop","The Fancy Hat Fairies","V","q1.json",2368,480),("B3_CLAWTUB","b3-clawtub","The Clawfoot Tub Fairies","P","q2.json",2369,481),("B3_DRESSROOM","b3-dressroom","The Dressing Room Fairies","R","q4.json",2370,482)])
f='rainbow-ribbon-fairies.html'
put(f,secof(f,'RR_CROWNCARRIAGE'),'RR_CROWNCARRIAGE','Fancy Treasures',[("RR_TREASURECAVE","rr-treasurecave","The Treasure Cave Fairies","O","q3.json",2360,560)])
f='fairytales.html'
put(f,secof(f,'MT_BOTTLE'),'MT_BOTTLE','Mermaids',[("MT_GIANTSHELL","mt-giantshell","The Giant Shell Mermaids","P","q5.json",2342,542)])
put(f,secof(f,'MT_GIANTSHELL'),'MT_GIANTSHELL','Genies',[("GN_ROYALMIRROR","gn-royalmirror","The Royal Mirror Genies","V","q6.json",2343,543)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-80";   // Dec 30: 6 more (3 Fairy Boutique, 1 Rainbow Ribbon Fairies, 2 Tales and Magic)',w); assert n==1; open(G+'sw.js','w').write(w)
