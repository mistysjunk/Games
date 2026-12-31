"""Dec 31 (third job): 2 in Fairies Through the Ages, 1 in Rainbow Ribbon Fairies, 2 in Candy Fairies, at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31c/'   # must stay after the exec line
f='fairies-through-the-ages.html'
put(f,secof(f,'FA_BIGPOPCORN'),'FA_BIGPOPCORN','Fairies Through the Ages',[("FA_PIZZAPARLOR","fa-pizzaparlor","The Pizza Parlor Fairies","R","q1.json",2454,654),("FA_CARDNIGHT","fa-cardnight","The Card Night Fairies","B","q2.json",2455,655)])
f='rainbow-ribbon-fairies.html'
put(f,secof(f,'RR_SYMPHONY'),'RR_SYMPHONY','Rainbow Ribbon Fairies',[("RR_WEDDINGCAKE","rr-weddingcake","The Wedding Cake Fairies","P","q3.json",2365,565)])
f='ribbon-hunt-candy-fairies.html'
put(f,secof(f,'C1_BUBBLEGUM'),'C1_BUBBLEGUM','Candy Fairies',[("C1_CANDYTEA","c-candytea","The Candy Tea Party Fairies","V","q4.json",2940,484),("C1_BIGGUMBALLS","c-biggumballs","The Giant Gumball Fairies","O","q5.json",2941,485)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-87";   // Dec 31: 2 more in Through the Ages, 1 in Rainbow Ribbon Fairies, 2 in Candy Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
