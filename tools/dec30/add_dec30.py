"""Dec 30: 2 in Fairy Beauty Boutique, 3 in Makeup Fairies. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 30)'))
W=G+'tools/dec30/'   # must stay after the exec line
f='fairy-boutique.html'
put(f,secof(f,'B3_PALACEVANITY'),'B3_PALACEVANITY','Makeup Fairies',[("B3_SPILLPOLISH","b3-spillpolish","The Spilled Polish Fairies","R","q2.json",2363,475),("B3_LIPGLOSS","b3-lipgloss","The Lip Gloss Fairies","V","q4.json",2364,476),("B3_PERFCOUNTER","b3-perfcounter","The Perfume Counter Fairies","P","q5.json",2365,477)])
put(f,secof(f,'B3_PERFCOUNTER'),'B3_PERFCOUNTER','Fairy Beauty Boutique',[("B3_SALONBRUSH","b3-salonbrush","The Salon Brush Fairies","R","q1.json",2366,478),("B3_SHAMPOO","b3-shampoo","The Shampoo Bottle Fairies","V","q3.json",2367,479)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-79";   // Dec 30: 5 more in Fairy Boutique',w); assert n==1; open(G+'sw.js','w').write(w)
