"""Dec 31: 6 in Fairies Through the Ages; Rainbow Ribbon Fairies: the Dec 30 violin orchestra taken out, Misty's new one put in its place. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31/'   # must stay after the exec line
f='fairies-through-the-ages.html'
put(f,secof(f,'FA_CLAWMACHINE'),'FA_CLAWMACHINE','Fairies Through the Ages',[("FA_NEWYEAR","fa-newyear","The New Year's Eve Fairies","V","q2.json",2448,648),("FA_PREMIERE","fa-premiere","The Movie Premiere Fairies","O","q3.json",2449,649),("FA_WALKFAME","fa-walkfame","The Walk of Fame Fairies","B","q4.json",2450,650),("FA_KICKLINE","fa-kickline","The Showgirl Kick Line","R","q5.json",2451,651),("CIR_COTTONSPIN","cir-cottonspin","The Cotton Candy Circus Fairies","P","q6.json",2452,652),("FA_BIGPOPCORN","fa-bigpopcorn","The Giant Popcorn Fairies","O","q7.json",2453,653)])
f='rainbow-ribbon-fairies.html'
put(f,secof(f,'RR_FISHBOWL'),'RR_FISHBOWL','Rainbow Ribbon Fairies',[("RR_SYMPHONY","rr-symphony","The Violin Orchestra Fairies","V","q1.json",2364,564)])
s=open(G+f).read()
s,n=re.subn(r'  if \(mk === "RR_ORCHESTRA"\) \{\n.*?\n  \}\n\n?','',s,flags=re.S); assert n==1
s,n=re.subn(r'  RH\.make\.RR_ORCHESTRA = [^\n]*\n','',s); assert n==1
s,n=re.subn(r'    \{ id: "rr-orchestra"[^\n]*\n','',s); assert n==1
open(G+f,'w').write(s)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-85";   // Dec 31: 6 more in Through the Ages, new violin orchestra in Rainbow Ribbon Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
