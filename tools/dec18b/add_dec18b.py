"""Dec 18 (second batch): 3 drawings into 1950s Housewife Fairies and 3 into 1960s Fairies. Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; P=G+'fairies-through-the-ages.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 18)"))
add(P,'ta-1-5.js','FA_TELEPHONE','    { id: "fa-telephone", name: "The Telephone Gossip Fairies", hue: "P", make: "FA_TELEPHONE", k: 609 }\n',[
 ("FA_ROTARYPHONE","fa-rotaryphone","The Rotary Phone Fairies","B","p3.json",2413,613),
 ("FA_BEACHDAY","fa-beachday","The Beach Day Fairies","O","p5.json",2414,614),
 ("FA_CONVERTIBLE","fa-convertible","The Convertible Cruise Fairies","R","p6.json",2415,615)])
add(P,'ta-1-5.js','TA_NAILPOLISH','    { id: "ta-nailpolish", name: "The Mod Nail Polish Fairies", hue: "V", make: "TA_NAILPOLISH", k: 507 }\n',[
 ("FA_FLOWERPURSE","fa-flowerpurse","The Flower Power Purse Fairies","P","p1.json",2416,616),
 ("FA_PEACELOVE","fa-peacelove","The Peace and Love Fairies","V","p2.json",2417,617),
 ("FA_HIPPIEVAN","fa-hippievan","The Hippie Van Fairies","O","p4.json",2418,618)])
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-47";   // Dec 18: 6 new drawings in Fairies Through the Ages (1950s and 1960s)',w); open(G+'sw.js','w').write(w)
