"""Dec 22 (second batch): 3 into Fairy Boutique (now 43), 2 into Candy Fairies (now 22). Already run, do not run again."""
import re
G='/home/claude/games/'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 22)"))
add(G+'fairy-boutique.html','fb-21-30.js','B3_PERFUMESHOP','    { id: "b3-perfumeshop", name: "The Perfume Workshop Fairies", hue: "O", make: "B3_PERFUMESHOP", k: 451 }\n',
 [("B3_SHADOWPALETTE","b3-shadowpalette","The Eyeshadow Palette Fairies","P","y1.json",2340,452),("B3_LIPTRAY","b3-liptray","The Lipstick Tray Fairies","R","y2.json",2341,453),("B3_ROSEPERFUME","b3-roseperfume","The Rose Perfume Fairy","V","y3.json",2342,454)])
add(G+'ribbon-hunt-candy-fairies.html','cf-25-34.js','C1_GUMBIG','    { id: "c-gumbig", name: "The Big Gumball Fairies", hue: "C", make: "C1_GUMBIG", k: 474 }\n',
 [("C1_LOLLYGARDEN","c-lollygarden","The Lollipop Garden Fairies","P","y4.json",2931,475),("C1_GUMMYRIVER","c-gummyriver","The Gummy Bear River Fairies","O","y5.json",2932,476)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-55";   // Dec 22: 3 more in Fairy Boutique, 2 in Candy Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
