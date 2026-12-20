"""Dec 19: 9 drawings into Candy Fairies (now 20), new chapter 1970s Fairies in Through the Ages, 1 into Fairy Boutique. Already run, do not run again."""
import re
G='/home/claude/games/'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 19)"))
N=[("LOLLYTREATS","lollytreats","The Giant Lollipop Treats","V"),("GUMGLOBE","gumglobe","The Gumball Globe Fairies","C"),("COTTONSWING","cottonswing","The Cotton Candy Swing","P"),("COTTONCASTLE","cottoncastle","The Cotton Candy Castle","B"),("STORYPATH","storypath","The Storybook Candy Path","O"),("GUMKISS","gumkiss","The Gumball Kiss Fairies","R"),("LOLLYSHOP","lollyshop","The Lollipop Shop Fairies","G"),("JARSHOP","jarshop","The Candy Jar Shop","V"),("GUMBIG","gumbig","The Big Gumball Fairies","C")]
add(G+'ribbon-hunt-candy-fairies.html','cf-25-34.js','C1_GUMBALL3','    { id: "c-gumball3", name: "The Little Gumball Fairies", hue: "R", make: "C1_GUMBALL3", k: 465 }\n',
 [("C1_"+a,"c-"+b,c,h,f"u{i+1}.json",2922+i,466+i) for i,(a,b,c,h) in enumerate(N)])
P=G+'fairies-through-the-ages.html'; last='    { id: "fa-hippievan", name: "The Hippie Van Fairies", hue: "O", make: "FA_HIPPIEVAN", k: 618 }\n'
add(P,'ta-1-5.js','FA_HIPPIEVAN',last,[("FA_DISCO","fa-disco","The Disco Ball Fairies","P","v1.json",2419,619)])
s=open(P).read(); a=last.rstrip('\n')+',\n'; assert s.count(a)==1
open(P,'w').write(s.replace(a,last+'  ]},\n  { name: "1970s Fairies", items: [\n'))
add(G+'fairy-boutique.html','fb-21-30.js','B3_JEWELHEEL','    { id: "b3-jewelheel", name: "The Jeweled Heel Fairies", hue: "R", make: "B3_JEWELHEEL", k: 444 }\n',
 [("B3_LIPCOMPACT","b3-lipcompact","The Lipstick and Compact Fairies","V","w1.json",2333,445)])
i=open(G+'index.html').read(); a='1920s, 1950s, 1960s, Hollywood Glamour'; assert i.count(a)==1; open(G+'index.html','w').write(i.replace(a,'1920s, 1950s, 1960s, 1970s, Hollywood Glamour'))
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-52";   // Dec 19: 9 in Candy Fairies, 1970s Fairies chapter, 1 in Fairy Boutique',w); open(G+'sw.js','w').write(w)
