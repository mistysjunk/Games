"""Dec 31 (fifth job): 8 into Fairies Through the Ages (76), at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31e/'   # must stay after the exec line
f='fairies-through-the-ages.html'
D=[("FA_FEATHERSHOW","fa-feathershow","The Feather Show Fairies","P"),("FA_GOGOCLUB","fa-gogoclub","The Go-Go Dance Club Fairies","O"),("FA_SWITCHBOARD","fa-switchboard","The Switchboard Fairies","B"),("FA_TUPPPARTY","fa-tuppparty","The Tupperware Party Fairies","G"),("FA_GAMESHOW","fa-gameshow","The Game Show Fairies","V"),("FA_PRIZEWHEEL","fa-prizewheel","The Prize Wheel Fairies","R"),("FA_TUPPKITCHEN","fa-tuppkitchen","The Tupperware Kitchen Fairies","C"),("FA_SUPERMARKET","fa-supermarket","The Supermarket Fairies","P")]
put(f,secof(f,'FA_CARDNIGHT'),'FA_CARDNIGHT','Fairies Through the Ages',[d+("q%d.json"%(i+1),2456+i,656+i) for i,d in enumerate(D)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-89";   // Dec 31: 8 more in Through the Ages, every game in a new random order',w); assert n==1; open(G+'sw.js','w').write(w)
