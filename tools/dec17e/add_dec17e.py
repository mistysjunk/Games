"""Dec 17 (fifth batch): 6 more drawings in the Genies chapter of Rainbow Ribbon Fairies. Already run, do not run again (json files expected in /home/claude/work/)."""
import re
G='/home/claude/games/'; R=G+'rainbow-ribbon-fairies.html'
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 17)"))
s=open(R).read(); p=s.index('  RH.make.GN_CUSHION ='); q=s.rfind('<script>/* ',0,p); name=re.match(r'<script>/\* (.*?) \*/',s[q:]).group(1)
add(R,name,'GN_CUSHION','    { id: "gn-cushion", name: "The Velvet Cushion Genies", hue: "B", make: "GN_CUSHION", k: 528 }\n',[
 ("GN_FEATHERFAN","gn-featherfan","The Feather Fan Genies","V","n1.json",2329,529),
 ("GN_CRYSTALBALL","gn-crystalball","The Crystal Ball Genies","B","n2.json",2330,530),
 ("GN_INCENSE","gn-incense","The Lotus Incense Genies","P","n3.json",2331,531),
 ("GN_BIRDCAGE","gn-birdcage","The Golden Birdcage Genies","O","n4.json",2332,532),
 ("GN_SLIPPER","gn-slipper","The Jeweled Slipper Genies","R","n5.json",2333,533),
 ("GN_LANTERNHOUSE","gn-lanternhouse","The Lantern House Genies","O","n6.json",2334,534)])
w=open(G+'sw.js').read(); w=re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-45";   // Dec 17: 6 more Genies in Rainbow Ribbon Fairies',w); open(G+'sw.js','w').write(w)
