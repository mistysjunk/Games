"""Dec 31 (seventh job): 2 peacock drawings into Fairies Through the Ages (85). Already run, do not run again."""
import re
S=open('/home/claude/games/tools/dec28/add_dec28.py').read(); exec(S[:S.index('B=[(')].replace('Dec 28)','Dec 31)'))
W=G+'tools/dec31g/'
f='fairies-through-the-ages.html'
put(f,secof(f,'FA_LAUNDROMAT'),'FA_LAUNDROMAT','Fairies Through the Ages',[("FA_PEACOCK","fa-peacock","The Peacock Jewel Fairies","V","q1.json",2471,671),("FA_PEACOCKFAN","fa-peacockfan","The Peacock Fan Fairies","P","q2.json",2472,672)])
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-91";   // Dec 31: 2 peacock drawings in Fairies Through the Ages, new random order there',w); assert n==1; open(G+'sw.js','w').write(w)
