"""Dec 19: new chapter "Circus Fairies" in Rainbow Ribbon Fairies (5 drawings). Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; R=G+'rainbow-ribbon-fairies.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 19)"))
s=open(R).read(); p=s.index('  RH.make.GN_LANTERNHOUSE ='); q=s.rfind('<script>/* ',0,p); name=re.match(r'<script>/\* (.*?) \*/',s[q:]).group(1)
last='    { id: "gn-lanternhouse", name: "The Lantern House Genies", hue: "O", make: "GN_LANTERNHOUSE", k: 534 }\n'
add(R,name,'GN_LANTERNHOUSE',last,[
 ("CF_POPCORN","cir-popcorn","The Popcorn Box Fairies","R","r1.json",2340,540),
 ("CF_RINGMASTER","cir-ringmaster","The Ringmaster Fairies","V","r2.json",2341,541),
 ("CF_TRAPEZE","cir-trapeze","The Flying Trapeze Fairies","B","r3.json",2342,542),
 ("CF_HOOP","cir-hoop","The Circus Hoop Fairies","P","r4.json",2343,543),
 ("CF_ELEPHANT","cir-elephant","The Circus Elephant Fairies","O","r5.json",2344,544)])
s=open(R).read(); a=last.rstrip('\n')+',\n'; assert s.count(a)==1
s=s.replace(a,last+'  ]},\n  { name: "Circus Fairies", items: [\n'); open(R,'w').write(s)
i=open(G+'index.html').read(); a='<span>Nature, Fancy Treasures, Genies</span>'; assert i.count(a)==1; open(G+'index.html','w').write(i.replace(a,'<span>Nature, Fancy Treasures, Genies, Circus</span>'))
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-49";   // Dec 19: Circus Fairies chapter in Rainbow Ribbon Fairies',w); open(G+'sw.js','w').write(w)
