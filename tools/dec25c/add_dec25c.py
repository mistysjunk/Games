"""Dec 25 (third batch): 2 into 1950s Housewife Fairies (now 16), each at a random place. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 25)"))
W=G+'tools/dec25c/'
def put(f,sec,last,chap,D):
    p=G+f; s=open(p).read(); a=s.index('  { name: "%s", items: ['%chap)
    old=re.compile(r'    \{ id: [^\n]*\}(?=\n  \])').search(s,a)[0]+'\n'
    add(p,sec,last,old,D); s=open(p).read(); a=s.index('  { name: "%s", items: ['%chap); a=s.index('\n',a)+1; b=s.index('\n  ]',a)
    L=s[a:b].split('\n'); ids={d[1] for d in D}
    is_new=lambda l: any('id: "%s"'%i in l for i in ids)
    new=[l.rstrip(',') for l in L if is_new(l)]; keep=[l.rstrip(',') for l in L if not is_new(l)]
    for l in new: keep.insert(R.randrange(len(keep)+1),l)
    keep=[l if l.lstrip().startswith('/*') else l+',' for l in keep]
    i=max(i for i,l in enumerate(keep) if '{ id:' in l); keep[i]=keep[i].rstrip(',')
    open(p,'w').write(s[:a]+'\n'.join(keep)+s[b:])
import sys
AG=[("FA_TOAST","fa-toast","The Toast and Jam Fairies","O","r1.json",2429,629),("FA_RECORDPLAYER","fa-recordplayer","The Record Player Fairies","P","r2.json",2430,630)]
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
put('fairies-through-the-ages.html',secof('fairies-through-the-ages.html','FA_CLOTHESLINE'),'FA_CLOTHESLINE','1950s Housewife Fairies',AG)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-60";   // Dec 25: 2 more 1950s Housewife Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
