"""Dec 17 (fourth batch): new chapter "Genies" in Rainbow Ribbon Fairies (5 drawings). Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; R=G+'rainbow-ribbon-fairies.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 17)"))
s=open(R).read(); p=s.index('  RH.make.RR_DAISY ='); q=s.rfind('<script>/* ',0,p); name=re.match(r'<script>/\* (.*?) \*/',s[q:]).group(1)
last='    { id: "rr-daisy", name: "The Giant Daisy Fairies", hue: "O", make: "RR_DAISY", k: 523 }\n'
add(R,name,'RR_DAISY',last,[
 ("GN_PERFUME","gn-perfume","The Perfume Bottle Genies","P","j1.json",2324,524),
 ("GN_LAMP","gn-lamp","The Magic Lamp Genies","O","j2.json",2325,525),
 ("GN_LANTERN","gn-lantern","The Lantern Swing Genies","V","j3.json",2326,526),
 ("GN_TEAPARTY","gn-teaparty","The Genie Bottle Tea Party","R","j4.json",2327,527),
 ("GN_CUSHION","gn-cushion","The Velvet Cushion Genies","B","j5.json",2328,528)])
s=open(R).read(); a=last.rstrip('\n')+',\n'; assert s.count(a)==1
s=s.replace(a,last+'  ]},\n  { name: "Genies", items: [\n'); open(R,'w').write(s)
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-44";   // Dec 17: Genies chapter in Rainbow Ribbon Fairies',w); open(G+'sw.js','w').write(w)
