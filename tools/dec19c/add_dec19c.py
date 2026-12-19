"""Dec 19: 4 drawings added to Candy Fairies (now 11). Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; P=G+'ribbon-hunt-candy-fairies.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 19)"))
add(P,'cf-25-34.js','C1_GUMBALL2','    { id: "c-gumball2", name: "The Swirl Candy Gumball Machine", hue: "C", make: "C1_GUMBALL2", k: 461 }\n',[
 ("C1_COTTONHOLD","c-cottonhold","The Tipping Cotton Candy","B","t1.json",2918,462),
 ("C1_COTTONMAKER","c-cottonmaker","The Cotton Candy Machine","P","t2.json",2919,463),
 ("C1_COTTONFOREST","c-cottonforest","The Cotton Candy Forest","O","t3.json",2920,464),
 ("C1_GUMBALL3","c-gumball3","The Little Gumball Fairies","R","t4.json",2921,465)])
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-51";   // Dec 19: 4 new drawings in Candy Fairies',w); open(G+'sw.js','w').write(w)
