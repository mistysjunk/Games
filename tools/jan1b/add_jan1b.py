"""Jan 1 2027 (second job): 5 into Rainbow Ribbon Fairies (79). Already run, do not run again. shuffle_two.py was run after it because Misty asked."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Jan 1 2027)'))
W=G+'tools/jan1b/'   # must stay after the exec line
f='rainbow-ribbon-fairies.html'
D=[("HATMAGIC","The Magic Show Fairies"),("CAKEBALLET","The Birthday Cake Ballet Fairies"),("TRAYDANCERS","The Silver Tray Showgirl Fairies"),("PIANOCONCERT","The Grand Piano Concert Fairies"),("VANITYRUNWAY","The Vanity Runway Fairies")]
s=open(G+f).read(); assert not any('"rr-%s"'%a.lower() in s or '"%s"'%n in s for a,n in D)
put(f,secof(f,'RR_CHANDELIERDROPS'),'RR_CHANDELIERDROPS','Rainbow Ribbon Fairies',[("RR_"+a,"rr-"+a.lower(),n,"VPR"[i%3],"q%d.json"%(i+1),2382+i,582+i) for i,(a,n) in enumerate(D)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-99";   // Jan 1: 5 new drawings in Rainbow Ribbon Fairies, new order',w); assert n==1; open(G+'sw.js','w').write(w)
