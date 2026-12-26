"""Dec 26: fourth batch: 3 into 1980s Fairies (now 11), each at a random place. Already run, do not run again."""
import re,random
G='/home/claude/games/'; R=random.SystemRandom()
exec(open(G+'tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0].replace("Dec 9)","Dec 26)"))
W=G+'tools/dec26d/'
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
AH=[("FA_MAKEUPCASE","fa-makeupcase","The Makeup Case Fairies","P","w1.json",2441,641),("FA_HAIRTHINGS","fa-hairthings","The Hair Accessories Fairies","O","w2.json",2442,642),("FA_GUITAR","fa-guitar","The Electric Guitar Fairies","V","w3.json",2443,643)]
def secof(f,mk): s=open(G+f).read(); i=s.index('if (mk === "%s")'%mk); j=s.rindex('<script>/* ',0,i); return s[j+11:s.index(' */',j)]
A='fairies-through-the-ages.html'
put(A,secof(A,'FA_BEAUTYCOUNTER'),'FA_BEAUTYCOUNTER','1980s Fairies',AH)
w=open(G+'sw.js').read(); w,n=re.subn(r'var CACHE = [^\n]*','var CACHE = "my-games-65";   // Dec 26: 3 more 1980s Fairies',w); assert n==1; open(G+'sw.js','w').write(w)
