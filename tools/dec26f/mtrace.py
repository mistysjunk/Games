"""python3 mtrace.py name out5.json out3.json : traces name.png with its settings in pics.py (hand-drawn eyes and mouths, which part goes to which line)."""
import cv2,json,math,sys,numpy as np
from skimage.morphology import skeletonize
from collections import defaultdict
from pics import PICS
C=PICS[sys.argv[1]]; g=cv2.imread(sys.argv[1]+'.png',0); H,Wd=g.shape
for w in C['wipe']: cv2.fillPoly(g,[np.int32(w)],255)
for p in C.get('pen',[]): cv2.polylines(g,[np.int32(np.array(p)*8)],False,0,4,cv2.LINE_8,3)
EYES=C['draw']; POLY=C['poly']
sk=skeletonize(g<140); ys,xs=np.nonzero(sk); pix=set(zip(xs.tolist(),ys.tolist()))
N8=[(0,-1),(-1,0),(1,0),(0,1),(-1,-1),(1,-1),(-1,1),(1,1)]
def nb(p):   # diagonal steps only where no straight step already joins them
    o=[]
    for dx,dy in N8:
        q=(p[0]+dx,p[1]+dy)
        if q in pix and not(dx and dy and ((p[0]+dx,p[1]) in pix or (p[0],p[1]+dy) in pix)): o.append(q)
    return o
adj={p:nb(p) for p in pix}; node={p for p in pix if len(adj[p])!=2}; used=set(); E=[]
def walk(a,b):
    P=[a,b]; used.add(frozenset((a,b)))
    while P[-1] not in node:
        n=[q for q in adj[P[-1]] if frozenset((P[-1],q)) not in used]
        if not n: break
        used.add(frozenset((P[-1],n[0]))); P.append(n[0])
    return P
for a in list(node)+list(pix):
    for b in adj[a]:
        if frozenset((a,b)) not in used: E.append(walk(a,b))
ln=lambda p:sum(math.dist(p[i-1],p[i]) for i in range(1,len(p)))
def degs():
    d=defaultdict(int)
    for e in E: d[e[0]]+=1; d[e[-1]]+=1
    return d
def join(E):   # run pieces together where they carry on most smoothly
    E=[list(e) for e in E]
    def dirn(e): q=e[min(len(e)-1,9)]; return math.atan2(q[1]-e[0][1],q[0]-e[0][0])
    while 1:
        ends=defaultdict(list)
        for i,e in enumerate(E):
            if e[0]!=e[-1]: ends[e[0]].append((i,0)); ends[e[-1]].append((i,1))
        best=None
        for p,l in ends.items():
            for a in range(len(l)):
                for b in range(a):
                    if l[a][0]==l[b][0]: continue
                    A=E[l[a][0]]; B=E[l[b][0]]; A=A[::-1] if l[a][1] else A; B=B[::-1] if l[b][1] else B
                    t=abs((dirn(A)-dirn(B)+math.pi)%(2*math.pi)-math.pi); v=math.pi-t
                    if (len(l)==2 or v<.9) and (best is None or v<best[0]): best=(v,l[a],l[b],A[::-1]+B[1:])
        if not best: return E
        for i in sorted((best[1][0],best[2][0]),reverse=True): E.pop(i)
        E.append(best[3])
for _ in range(3):   # little spurs off
    d=degs(); E=[e for e in E if not(ln(e)<11 and min(d[e[0]],d[e[-1]])==1)]
    # carry straight on through joints that now have only two arms
    while 1:
        d=defaultdict(list)
        for i,e in enumerate(E):
            if e[0]!=e[-1]: d[e[0]].append((i,0)); d[e[-1]].append((i,1))
            else: d[e[0]]+=[(i,0)]*2
        h=next((l for l in d.values() if len(l)==2 and l[0][0]!=l[1][0]),None)
        if not h: break
        A,B=E[h[0][0]],E[h[1][0]]; A=A if h[0][1] else A[::-1]; B=B[::-1] if h[1][1] else B
        for i in sorted((h[0][0],h[1][0]),reverse=True): E.pop(i)
        E.append(A+B[1:])
E=[e for e in E if len(e)>1]
def where(e):
    pts=e[::4]; c={k:sum(cv2.pointPolygonTest(np.float32(v),(float(x),float(y)),False)>=0 for x,y in pts)/len(pts) for k,v in POLY.items()}
    k=max(c,key=c.get)
    return k if c[k]>.55 else C['rest'](np.mean([q[0] for q in e]),np.mean([q[1] for q in e]))
G=defaultdict(list)
for e in E: G[where(e)].append(e)
def rdp(p,eps):
    if len(p)<3: return p
    a,b=np.array(p[0]),np.array(p[-1]); q=np.array(p); d=b-a; n=np.hypot(*d)
    D=np.abs(d[1]*(q[:,0]-a[0])-d[0]*(q[:,1]-a[1]))/n if n>1e-6 else np.hypot(*(q-a).T)
    k=int(D.argmax()); return rdp(p[:k+1],eps)[:-1]+rdp(p[k:],eps) if D[k]>eps else [p[0],p[-1]]
def smooth(p):
    q=np.array(p,float); cl=p[0]==p[-1]
    for _ in range(6):
        r=q.copy(); r[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
        if cl and len(q)>8: r[0]=r[-1]=(q[-2]+2*q[0]+q[1])/4
        q=r
    return [tuple(v) for v in q]
s=100/Wd; oy=(100-H*s)/2
def fin(e,sm=1): return [(round(x*s+.5*s,3),round(y*s+oy+.5*s,3)) for x,y in rdp(smooth(e) if sm else e,.3)]
def group(keys):
    left=[fin(e) for e in join([e for k in keys for e in G[k]])]+[fin(e,0) for k in keys for e in EYES.get(k,[])]
    left.sort(key=lambda p:p[0][0]); p=left.pop(0); pts=list(p); L=ln(p); hide=[]
    while left:
        d,i,r=min((math.dist(pts[-1],q[-1] if r else q[0]),i,r) for i,q in enumerate(left) for r in(0,1))
        q=left.pop(i); q=q[::-1] if r else q
        if d>1e-6: hide.append([round(L,4),round(L+d,4)])
        L+=d+ln(q); pts+=q
    return {"pts":[list(q) for q in pts],"hide":hide,"mode":"hide"}
import re
for out,gr,ex in ((sys.argv[2],C['five'],{"slim":True,"wisp":True}),(sys.argv[3],C['three'],{"slim":True})):
    a={"strokes":[group(k) for k in gr],**ex}; json.dump(a,open(out,'w'),separators=(',',':'))
    print(gr,[round(ln(x['pts'])-sum(b-a for a,b in x['hide'])) for x in a['strokes']],[len(x['hide'])+1 for x in a['strokes']],len(json.dumps(a))//1024,'KB')
