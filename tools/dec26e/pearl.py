"""python3 pearl.py picture.png out5.json out3.json : her Giant Pearl mermaid picture -> 5 lines and 3 lines.
Same visible pieces in both; only the grouping changes. Each line is a real part of the picture."""
import cv2,json,math,sys,numpy as np
from skimage.morphology import skeletonize
from collections import defaultdict
g=cv2.imread(sys.argv[1],0); H,Wd=g.shape
def wipe(*p): cv2.fillPoly(g,[np.int32(p)],255)
def pen(*p): cv2.polylines(g,[np.int32(np.array(p)*8)],False,0,4,cv2.LINE_8,3)
# eyes are redrawn by hand (solid black shrinks to nothing when traced)
wipe((464,377),(470,370),(478,368),(492,369),(500,378),(500,395),(464,397))
wipe((514,350),(531,349),(541,349),(543,366),(533,376),(516,378)); pen((532.5,344),(533.5,352),(535,359),(538.5,364.5),(544,370))
wipe((519,391),(526,390),(526,397),(518,398))
wipe((1129,501),(1142,497),(1157,502),(1164,508),(1164,521),(1155,524),(1130,523))
wipe((1099,482),(1112,478),(1118,492),(1112,508),(1098,504),(1095,495)); pen((1098.5,474),(1097,483),(1094,490),(1089,497))
wipe((1104,519),(1110,519),(1110,525),(1104,525))
# mouths too, so the corners of the smiles stay
wipe((498,407),(520,400),(536,395),(540,400),(534,418),(522,424),(505,420)); wipe((1091,523),(1096,524),(1110,533),(1127,534),(1127,542),(1112,549),(1098,548),(1092,535))
def oval(x,y,a,b): return [(x+a*math.cos(t*math.pi/8),y+b*math.sin(t*math.pi/8)) for t in range(17)]
def curve(*P):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        for k in range(6):
            t=k/6; o.append(tuple(.5*(2*Q[i]+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3)))
    return o+[tuple(P[-1])]
EYES={'L':[curve((466,393),(474,391.5),(476,384),(480,377),(486,373),(492,374),(496.5,381)),oval(490,384,4,6),[(490,381),(490,387)],curve((500.5,412),(509,410.5),(520,406),(530,402),(536,398)),curve((505,412.5),(511,417.5),(520,419.5),(528,416.5),(531.5,410),(532,402.5)),curve((519,376),(516.5,368),(518,360),(523,355.5),(531,355)),oval(526,366.5,3,5),[(526,364),(526,369)]],
      'R':[curve((1161,518),(1153,517.5),(1151.5,510),(1147,504.5),(1141,502),(1135,504),(1131.5,510)),oval(1138,512,4,6),[(1138,509),(1138,515)],curve((1093.5,526.5),(1099,531.5),(1108,535.5),(1117,538),(1124.5,537.5)),curve((1097.5,532),(1098,539),(1102,544),(1108,545.5),(1114,543),(1119.5,538.5)),curve((1110,505),(1113.5,498),(1112.5,491),(1108,486),(1100,485)),oval(1103,495.5,3,5),[(1103,493),(1103,498)]]}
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
POLY={'R':[(955,515),(1060,508),(1072,430),(1150,417),(1240,412),(1330,440),(1360,580),(1310,705),(1225,700),(1235,730),(1260,790),(1290,800),(1290,730),(1400,698),(1450,712),(1425,810),(1535,860),(1530,880),(1400,965),(1240,1000),(1120,990),(1055,935),(1066,850),(1108,775),(1100,735),(1040,715),(1010,645),(955,605)],
'L':[(12,870),(15,800),(90,712),(180,706),(290,735),(255,680),(258,640),(195,605),(205,490),(255,485),(258,420),(345,395),(365,330),(440,280),(520,280),(555,330),(560,420),(500,450),(610,396),(705,398),(705,427),(660,440),(655,500),(540,612),(490,600),(470,585),(415,640),(448,740),(430,802),(290,850),(220,965),(95,1012),(95,835)],
'B':[(766,850),(820,830),(845,740),(940,690),(1020,715),(1052,840),(1082,850),(1070,920),(1035,1002),(900,1024),(810,1004),(766,900)]}
def where(e):
    pts=e[::4]; c={k:sum(cv2.pointPolygonTest(np.float32(v),(float(x),float(y)),False)>=0 for x,y in pts)/len(pts) for k,v in POLY.items()}
    k=max(c,key=c.get)
    if c[k]>.55: return k
    x=np.mean([q[0] for q in e]); y=np.mean([q[1] for q in e])
    if y>900 and (x<430 or (x<500 and y>945 and ln(e)<95)): return 'F'
    if y>900 and x>1040: return 'f'      # sand and starfish
    if y>975 and 740<x<830 and ln(e)<120: return 'f'
    r=np.mean([abs(math.hypot(q[0]-671,q[1]-610))<200 for q in e])
    if r>.8 or y>690: return 'P'       # pearl, cushion and bottom shell
    return 'U' if x<1180 or y>600 else 'V'         # shell and left bubbles | right bubbles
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
for out,gr,ex in ((sys.argv[2],['L','UV','P','BFf','R'],{"slim":True,"wisp":True}),(sys.argv[3],['LF','UP','BRVf'],{"slim":True})):
    a={"strokes":[group(k) for k in gr],**ex}; json.dump(a,open(out,'w'),separators=(',',':'))
    print(gr,[round(ln(x['pts'])-sum(b-a for a,b in x['hide'])) for x in a['strokes']],[len(x['hide'])+1 for x in a['strokes']],len(json.dumps(a))//1024,'KB')
