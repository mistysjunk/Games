"""Dec 18 (third batch): 5 more drawings in the Fancy Treasures chapter of Rainbow Ribbon Fairies. Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; R=G+'rainbow-ribbon-fairies.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 18)"))
s=open(R).read(); p=s.index('  RH.make.RR_CHANDELIER ='); q=s.rfind('<script>/* ',0,p); name=re.match(r'<script>/\* (.*?) \*/',s[q:]).group(1)
add(R,name,'RR_CHANDELIER','    { id: "rr-chandelier-b", name: "The Crystal Chandelier Fairies", hue: "V", make: "RR_CHANDELIER", k: 520 }\n',[
 ("RR_SHIPBOTTLE","rr-shipbottle","The Ship in a Bottle Fairies","B","q1.json",2335,535),
 ("RR_MASQUERADE","rr-masquerade","The Masquerade Mask Fairies","P","q2.json",2336,536),
 ("RR_CAROUSEL","rr-carousel","The Carousel Music Box Fairies","R","q3.json",2337,537),
 ("RR_LANTERNKEY","rr-lanternkey","The Lantern and Key Fairies","O","q4.json",2338,538),
 ("RR_CHESS","rr-chess","The Chess Set Fairies","V","q5.json",2339,539)])
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-48";   // Dec 18: 5 new Fancy Treasures in Rainbow Ribbon Fairies',w); open(G+'sw.js','w').write(w)
