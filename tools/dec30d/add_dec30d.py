"""Dec 30 (fourth job): 4 in Fairies Through the Ages, 3 in Rainbow Ribbon Fairies, 1 in Candy Fairies. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 30)'))
W=G+'tools/dec30d/'   # must stay after the exec line
f='fairies-through-the-ages.html'
put(f,secof(f,'FA_GUITAR'),'FA_GUITAR','Fairies Through the Ages',[("FA_LAVADANCE","fa-lavadance","The Groovy Living Room Fairies","O","q2.json",2444,644),("FA_MOVIENIGHT","fa-movienight","The Movie Night Fairies","V","q3.json",2445,645),("FA_POOLPARTY","fa-poolparty","The Pool Party Fairies","B","q4.json",2446,646),("FA_CLAWMACHINE","fa-clawmachine","The Claw Machine Fairies","P","q8.json",2447,647)])
f='rainbow-ribbon-fairies.html'
put(f,secof(f,'RR_TREASURECAVE'),'RR_TREASURECAVE','Rainbow Ribbon Fairies',[("RR_ORCHESTRA","rr-orchestra","The Violin Orchestra Fairies","V","q1.json",2361,561),("RR_DREAMHOUSE","rr-dreamhouse","The Grand Dollhouse Fairies","P","q6.json",2362,562),("RR_FISHBOWL","rr-fishbowl","The Giant Fish Bowl Fairies","B","q7.json",2363,563)])
f='ribbon-hunt-candy-fairies.html'
put(f,secof(f,'C1_GIANTCUPCAKE'),'C1_GIANTCUPCAKE','Candy Fairies',[("C1_BUBBLEGUM","c-bubblegum","The Bubble Gum Fairies","P","q5.json",2939,483)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-82";   // Dec 30: 8 more (4 Through the Ages, 3 Rainbow Ribbon Fairies, 1 Candy Fairies)',w); assert n==1; open(G+'sw.js','w').write(w)
