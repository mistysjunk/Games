"""Dec 31 (sixth job): 7 into Fairies Through the Ages (83), 1 Tales and Magic (40), 2 Rainbow Ribbon Fairies (40), 1 Beauty Palace (8), at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31f/'   # must stay after the exec line
f='fairies-through-the-ages.html'
D=[("FA_TOPHAT","fa-tophat","The Top Hat Showgirl Fairies","V"),("FA_AVONCASE","fa-avoncase","The Avon Lady Fairies","P"),("FA_AVONPARTY","fa-avonparty","The Avon Party Fairies","R"),("FA_PARLORGOSSIP","fa-parlorgossip","The Beauty Parlor Gossip Fairies","O"),("FA_BEAUTYPARLOR","fa-beautyparlor","The Beauty Parlor Fairies","P"),("FA_BINGONIGHT","fa-bingonight","The Bingo Night Fairies","G"),("FA_LAUNDROMAT","fa-laundromat","The Laundromat Fairies","B")]
put(f,secof(f,'FA_SUPERMARKET'),'FA_SUPERMARKET','Fairies Through the Ages',[d+("q%d.json"%(i+1),2464+i,664+i) for i,d in enumerate(D)])
f='fairytales.html'; put(f,secof(f,'GN_ROYALMIRROR'),'GN_ROYALMIRROR','Tales and Magic',[("MT_MESSAGE","mt-message","The Message in a Bottle Mermaids","B","q8.json",2344,544)])
f='rainbow-ribbon-fairies.html'; put(f,secof(f,'RR_WEDDINGCAKE'),'RR_WEDDINGCAKE','Rainbow Ribbon Fairies',[("RR_GIFTWRAP","rr-giftwrap","The Gift Wrapping Fairies","R","q9.json",2366,566),("RR_HOURGLASS","rr-hourglass","The Hourglass Fairies","V","q11.json",2367,567)])
f='beauty-palace.html'; put(f,secof(f,'BP_FASHION'),'BP_FASHION','Fairy Beauty Palace',[("BP_QUEEN","bp-queen","The Beauty Queen Fairies","P","q10.json",2508,708)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-90";   // Dec 31: 11 new drawings, every game in a new random order',w); assert n==1; open(G+'sw.js','w').write(w)
