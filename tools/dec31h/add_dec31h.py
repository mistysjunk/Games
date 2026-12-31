"""Dec 31 (eighth job): 4 into Beauty Palace (12), 1 into Rainbow Ribbon Fairies (41), 1 into Fairies Through the Ages (86), at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31h/'   # must stay after the exec line
f='beauty-palace.html'; put(f,secof(f,'BP_QUEEN'),'BP_QUEEN','Fairy Beauty Palace',[("BP_PEAFAN","bp-peafan","The Peacock Feather Fan Fairies","B","q1.json",2509,709),("BP_PARASOL","bp-parasol","The Lace Parasol Fairies","R","q2.json",2510,710),("BP_HATBOX","bp-hatbox","The Rose Hat Box Fairies","P","q4.json",2511,711),("BP_GLOVE","bp-glove","The Fan and Glove Fairies","V","q5.json",2512,712)])
f='rainbow-ribbon-fairies.html'; put(f,secof(f,'RR_HOURGLASS'),'RR_HOURGLASS','Rainbow Ribbon Fairies',[("RR_ROSECAKE","rr-rosecake","The Rose Cake Fairies","R","q3.json",2368,568)])
f='fairies-through-the-ages.html'; put(f,secof(f,'FA_PEACOCKFAN'),'FA_PEACOCKFAN','Fairies Through the Ages',[("FA_UMBRELLA","fa-umbrella","The Polka Dot Umbrella Fairies","B","q6.json",2473,673)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-92";   // Dec 31: 6 new drawings in three games, those three in a new random order',w); assert n==1; open(G+'sw.js','w').write(w)
