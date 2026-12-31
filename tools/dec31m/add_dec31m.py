"""Dec 31 (thirteenth job): 7 into Rainbow Ribbon Fairies (74), at random places. Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31m/'   # must stay after the exec line
f='rainbow-ribbon-fairies.html'
D=[("PAPERDOLL","The Vintage Paper Doll"),("JEWELORNAMENT","The Jeweled Ornament Fairies"),("ORNAMENTCHEST","The Christmas Ornament Chest Fairies"),("CRYSTALLANTERN","The Crystal Lantern Fairies"),("GRANDTIARA","The Grand Tiara Fairies"),("CRYSTALSWAN","The Crystal Swan Fairies"),("CHANDELIERDROPS","The Chandelier Teardrop Fairies")]
s=open(G+f).read(); assert not any('"rr-%s"'%a.lower() in s or '"%s"'%n in s for a,n in D)
put(f,secof(f,'RR_DOLLWARDROBE'),'RR_DOLLWARDROBE','Rainbow Ribbon Fairies',[("RR_"+a,"rr-"+a.lower(),n,"VPR"[i%3],"q%d.json"%(i+1),2375+i,575+i) for i,(a,n) in enumerate(D)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-97";   // Dec 31: 7 new drawings in Rainbow Ribbon Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
