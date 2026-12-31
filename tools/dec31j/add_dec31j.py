"""Dec 31 (tenth job): 3 into Rainbow Ribbon Fairies (64). Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31j/'   # must stay after the exec line
f='rainbow-ribbon-fairies.html'; put(f,secof(f,'RR_ROSECAKE'),'RR_ROSECAKE','Rainbow Ribbon Fairies',[("RR_DOLL","rr-doll","The Dress-Up Doll Fairies","P","q1.json",2369,569),("RR_CAMEO","rr-cameo","The Cameo Brooch Fairies","V","q2.json",2370,570),("RR_BALLETSHOES","rr-balletshoes","The Ballet Slipper Fairies","R","q3.json",2371,571)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-94";   // Dec 31: 3 new drawings in Rainbow Ribbon Fairies, new random order',w); assert n==1; open(G+'sw.js','w').write(w)
