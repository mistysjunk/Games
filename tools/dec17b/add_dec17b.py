"""Dec 17 (second batch): adds the chapter "1950s Housewife Fairies" (4 drawings) to Fairies Through the Ages. Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; P=G+'fairies-through-the-ages.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 17)"))
add(P,'ta-1-5.js','FA_PERFUME','    { id: "fa-perfume", name: "The Flapper Perfume Fairies", hue: "P", make: "FA_PERFUME", k: 605 }\n',
 [("FA_CAKEMIXER","fa-cakemixer","The Cake Mixer Fairies","R","h1.json",2406,606),
  ("FA_LAUNDRY","fa-laundry","The Laundry Day Fairies","B","h2.json",2407,607),
  ("FA_IRONING","fa-ironing","The Ironing Day Fairies","V","h3.json",2408,608),
  ("FA_TELEPHONE","fa-telephone","The Telephone Gossip Fairies","P","h4.json",2409,609)])
s=open(P).read()
def one(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=one(s,'make: "FA_PERFUME", k: 605 },\n','make: "FA_PERFUME", k: 605 }\n  ]},\n  { name: "1950s Housewife Fairies", items: [\n'); open(P,'w').write(s)
i=open(G+'index.html').read(); i=one(i,'<b>Fairies Through the Ages</b><span>Fairies 1920s</span>','<b>Fairies Through the Ages</b><span>1920s and 1950s</span>'); open(G+'index.html','w').write(i)
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-42";   // Dec 17: Fairies Through the Ages, new chapter 1950s Housewife Fairies',w); open(G+'sw.js','w').write(w)
