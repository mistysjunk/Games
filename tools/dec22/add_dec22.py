"""Dec 22: 6 into Fairy Boutique (now 40); Through the Ages: 1 into 1970s Fairies, new chapter 1980s Fairies (1). Already run, do not run again."""
import re
G='/home/claude/games/'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 22)"))
B=[("BUBBLETUB","bubbletub","The Bubble Bath Room Fairies","B"),("BEAUTYTABLE","beautytable","The Beauty Table Fairies","P"),("BEAUTYSHOP","beautyshop","The Beauty Boutique Fairies","R"),("POWDERBOWL","powderbowl","The Powder Bowl Fairies","V"),("NAILSALON","nailsalon","The Nail Salon Fairies","C"),("PERFUMESHOP","perfumeshop","The Perfume Workshop Fairies","O")]
add(G+'fairy-boutique.html','fb-21-30.js','B3_LIPCOMPACT','    { id: "b3-lipcompact", name: "The Lipstick and Compact Fairies", hue: "V", make: "B3_LIPCOMPACT", k: 445 }\n',
 [("B3_"+a,"b3-"+b,c,h,f"x{i+1}.json",2334+i,446+i) for i,(a,b,c,h) in enumerate(B)])
P=G+'fairies-through-the-ages.html'
sec='ta-1-5.js'
add(P,sec,'FA_SALON','    { id: "fa-hippievan", name: "The Hippie Van Fairies", hue: "O", make: "FA_HIPPIEVAN", k: 618 }\n',
 [("FA_LAVALOUNGE","fa-lavalounge","The Lava Lamp Lounge Fairies","B","x7.json",2421,621),("FA_BIGHAIR","fa-bighair","The Big Hair Fairies","R","x8.json",2422,622)])
s=open(P).read(); a='make: "FA_LAVALOUNGE", k: 621 },\n'; assert s.count(a)==1
open(P,'w').write(s.replace(a,a.replace('},\n','}\n')+'  ]},\n  { name: "1980s Fairies", items: [\n'))
i=open(G+'index.html').read(); a='1960s, 1970s, Hollywood Glamour'; assert i.count(a)==1; open(G+'index.html','w').write(i.replace(a,'1960s, 1970s, 1980s, Hollywood Glamour'))
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-54";   // Dec 22: 6 in Fairy Boutique, 1 in 1970s Fairies, new 1980s Fairies chapter',w); assert n==1; open(G+'sw.js','w').write(w)
