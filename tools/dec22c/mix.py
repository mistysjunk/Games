"""Dec 22 (third job): mix up the order of the drawings inside every chapter of every game (Misty's choice B: solved ones move too). Already run, do not run again unless she asks.
ids and k numbers never change, so Found marks, half-done places and each drawing's scramble stay the same."""
import re,random
R=random.SystemRandom(); G='/home/claude/games/'
def item(l): return re.match(r'\s*\{ id: "([^"]+)"',l)
def rw(f,fn): s=open(G+f).read(); s=fn(s); open(G+f,'w').write(s)
def one(s,a,b): assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
def boutique(s):   # take out #17, the same picture as The Vintage Powder Compact
    s,n=re.subn(r'    \{ id: "b3-vanitymirror"[^\n]*\n','    /* Dec 22: "b3-vanitymirror" taken out at her request (same picture as b3-powdercompact); never reuse that id */\n',s); assert n==1
    s=one(s,'  RH.make.B3_VANITYMIRROR = function () { return build("B3_VANITYMIRROR"); };\n','')
    a=s.index('  if (mk === "B3_VANITYMIRROR") {\n'); e='    H.art.B3_VANITYMIRROR = B3_VANITYMIRROR;\n  }\n'; b=s.index(e,a)+len(e); assert s[a:b].count('if (mk ===')==1
    return s[:a]+s[b:].lstrip('\n')
def rainbow(s):    # this game scrambled by place in the list: give every drawing its old place as a fixed k
    n=[0]
    def k(m): n[0]+=1; return '%s, k: %d }'%(m[1],n[0]-1)
    a=s.index('RH.CHAPTERS = ['); b=s.index('\n];',a); c=re.sub(r'(?m)^(    \{ id: "[^\n]*?) \}(?=,?$)',k,s[a:b]); assert n[0]==27
    s=s[:a]+c+s[b:]
    s=one(s,'rng(seed + (li + 1) * 7919 +','rng(seed + ((LEVELS[li].k !== null ? LEVELS[li].k : li) + 1) * 7919 +')
    return one(s,'LEVELS.push({ id: d.id,','LEVELS.push({ k: typeof d.k === "number" ? d.k : null, id: d.id,')
def mix(s):
    m=re.search(r'\n[^\n]*CHAPTERS = \[\n.*?\n\];',s,re.S); L=m[0].split('\n'); ch=[]
    for i,l in enumerate(L):
        if re.match(r'  \{ name: ',l): ch.append([])
        elif item(l): ch[-1].append(i)
    for c in ch:
        old=[L[i].rstrip().rstrip(',') for i in c]; n=len(old); new=old[:]
        while True:
            R.shuffle(new); p=[old.index(x) for x in new]
            if n<4 and (n<2 or p!=list(range(n))): break
            if n>=4 and all(p[j]!=j for j in range(n)) and sum(p[j+1]==p[j]+1 for j in range(n-1))<=n//8: break   # nobody keeps a number, hardly any old neighbours left together
        for j,i in enumerate(c): L[i]=new[j]+(',' if j<n-1 else '')
    return s[:m.start()]+'\n'.join(L)+s[m.end():]
if __name__=='__main__':
    rw('fairy-boutique.html',boutique); rw('rainbow-ribbons.html',rainbow)
    for f in ['fairies-through-the-ages','fairy-boutique','fairytales','rainbow-ribbon-fairies','rainbow-ribbons','ribbon-hunt-2','ribbon-hunt-candy-fairies','ribbon-hunt']: rw(f+'.html',mix)
    rw('sw.js',lambda s:re.sub(r'var CACHE = [^\n]*','var CACHE = "my-games-56";   // Dec 22: every chapter in a new mixed-up order; one repeat taken out of Fairy Boutique',s))
