"""trace13 (Dec 30): trace12, but every black area can have its own shine and bhd: c["bhs"]=[[polygon, shine, bhd], ...]. Cleaner tracer (Dec 15): removes tiny bits, closes small breaks, and grows ropes out of touching pieces.
Usage: python3 trace9.py cfg.json name   (cfg[name]: src, faces [[x0,y0,x1,y1]], hair [...], erase [[[x,y],...]], draw [[[x,y],...]], minlen)"""
import sys, json, math, cv2, numpy as np
sys.path.insert(0,'/home/claude/games/tools/through-the-ages')
import trace as T
from skimage.morphology import skeletonize
U=3; N=133
def inb(p,bs):
    mx=np.mean([a for a,_ in p])/U; my=np.mean([b for _,b in p])/U
    return any(a<=mx<=c and b<=my<=d for a,b,c,d in bs)
def edir(p,e,k=24):
    q=p if e==0 else p[::-1]; k=min(k,len(q)-1); v=(q[0][0]-q[k][0],q[0][1]-q[k][1]); n=math.hypot(*v) or 1; return v[0]/n,v[1]/n
def touchjoin(ps,smin):
    ps=dict(enumerate(ps)); ends={}
    for i,p in ps.items():
        for q in (p[0],p[-1]): ends.setdefault(q,set()).add(i)
    for pt in list(ends):
        while True:
            l=[(i,0 if ps[i][0]==pt else 1) for i in ends[pt] if i in ps and ps[i][0]!=ps[i][-1] and pt in (ps[i][0],ps[i][-1])]
            best=None
            for x in range(len(l)):
                for y in range(x+1,len(l)):
                    a,b=edir(ps[l[x][0]],l[x][1]),edir(ps[l[y][0]],l[y][1]); c=-(a[0]*b[0]+a[1]*b[1])
                    if c>smin and (best is None or c>best[0]): best=(c,l[x],l[y])
            if not best: break
            _,(i,ei),(j,ej)=best
            A=ps[i] if ei==1 else ps[i][::-1]; B=ps[j] if ej==0 else ps[j][::-1]
            ps[i]=A+B[1:]; del ps[j]
            for q in (ps[i][0],ps[i][-1]): ends.setdefault(q,set()).add(i)
    return list(ps.values())
def prune(ps,faces,mn):
    # drop short spurs (one loose end), twice
    for _ in range(2):
        cnt={}
        for p in ps:
            for q in (p[0],p[-1]): cnt[q]=cnt.get(q,0)+1
        ps=[p for p in ps if inb(p,faces) and T.plen(p)>=7 or T.plen(p)>=mn or (cnt[p[0]]>1 and cnt[p[-1]]>1 and p[0]!=p[-1])]
        ps=touchjoin(ps,.5)
    return ps
def bridge(ps,faces,gap):
    # close small breaks between loose ends that point at each other
    while True:
        cnt={}
        for p in ps:
            for q in (p[0],p[-1]): cnt[q]=cnt.get(q,0)+1
        E=[(i,e,p[0] if e==0 else p[-1],edir(p,e)) for i,p in enumerate(ps) if p[0]!=p[-1] and not inb(p,faces) for e in (0,1) if cnt[p[0] if e==0 else p[-1]]==1]
        c=[]
        for x in range(len(E)):
            for y in range(x+1,len(E)):
                i,e,P,a=E[x]; j,f,Q,b=E[y]
                if i==j: continue
                v=(Q[0]-P[0],Q[1]-P[1]); d=math.hypot(*v)
                if d<1 or d>gap: continue
                s=min((v[0]*a[0]+v[1]*a[1])/d,-(v[0]*b[0]+v[1]*b[1])/d)
                if s>.75 or d<9: c.append((d*(2-s),i,e,j,f))
        c.sort(); used=set(); out=list(ps); n=0
        for _,i,e,j,f in c:
            if i in used or j in used: continue
            A=ps[i] if e==1 else ps[i][::-1]; B=ps[j] if f==0 else ps[j][::-1]
            out[i]=A+B; out[j]=None; used|={i,j}; n+=1
        ps=[p for p in out if p]
        if not n: return ps
def split_long(ps,mx):
    out=[]
    for p in ps:
        n=max(1,round(T.plen(p)/mx)); s=len(p)/n
        for k in range(n):
            q=p[int(k*s):int((k+1)*s)+1]
            if len(q)>1: out.append(q)
    return out
def wiped(sk,c):      # trace10: clear scratchy places after thinning, so no edge is left around the hole
    m=np.zeros(sk.shape,np.uint8)
    for e in c.get('skw',[]): cv2.fillPoly(m,[np.int32(np.array(e)*U)],1)
    return sk&(m==0)
def blackhair(ink,sk,c):      # trace12: inside the "bh" areas black hair is drawn as its real outline plus its white shine lines
    if not c.get('bh'): return sk
    k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    P=np.zeros(ink.shape,np.uint8)
    for e in c['bh']: cv2.fillPoly(P,[np.int32(np.array(e)*U)],1)
    P=cv2.dilate(P,k(c.get('bhd',11)))
    W=((ink==0)).astype(np.uint8); fat=cv2.dilate(cv2.morphologyEx(W,cv2.MORPH_OPEN,k(c.get('shine',8))),k(2))&W
    H=W&(1-fat)&P; M=(ink|H).astype(np.uint8)
    t=cv2.morphologyEx(M,cv2.MORPH_OPEN,k(10)); t=(cv2.GaussianBlur(t.astype(np.float32),(0,0),2.5)>.5).astype(np.uint8)
    e=cv2.erode(t,k(4)); ring=e&(1-cv2.erode(e,k(1)))
    thin=M&(1-cv2.dilate(t,k(2))); H=cv2.morphologyEx(H,cv2.MORPH_OPEN,k(1))&cv2.erode(t,k(7))
    n,l,st,_=cv2.connectedComponentsWithStats(H)
    for i in range(1,n):
        if max(st[i,2],st[i,3])<14: H[l==i]=0
    z=skeletonize(ring>0)|skeletonize(thin>0)|skeletonize(H>0)
    return np.where(P>0,z,sk)
def allblack(ink,sk,c):
    sk=sk.copy()
    for p,sh,d in c.get("bhs",[]):      # Dec 31: only the part of the picture around each black area, so many small areas are quick
        q=np.array(p)*U; x0,y0=np.maximum(q.min(0)-90,0).astype(int); x1,y1=(q.max(0)+90).astype(int); s=(slice(y0,y1),slice(x0,x1))
        sk[s]=blackhair(ink[s],sk[s],{"bh":[[(a-x0/U,b-y0/U) for a,b in p]],"shine":sh,"bhd":d})
    return sk
def _old(ink,sk,c):
    for p,sh,d in c.get("bhs",[]): sk=blackhair(ink,sk,{"bh":[p],"shine":sh,"bhd":d})
    return sk
def strands(c,ps):    # trace10: hand-placed curves go straight in as lines; loose ends snap to a line close by
    from scipy.interpolate import splprep,splev; from scipy.spatial import cKDTree
    A=np.array([q for p in ps for q in p],float); t=cKDTree(A); out=[]
    for d in c.get('st',[]):
        d=np.array(d,float)*U+1; loop=int(np.hypot(*(d[0]-d[-1]))<1)
        if loop: d[-1]=d[0]
        if len(d)==2: z=np.linspace(d[0],d[1],20)
        else:
            tk,_=splprep(d.T,s=0,k=min(3,len(d)-1),per=loop); z=np.array(splev(np.linspace(0,1,90),tk)).T
        z=[tuple(int(round(v)) for v in q) for q in z]
        if not loop:
            for e in (0,-1):
                r,i=t.query(z[e])
                if 0<r<12: z=[tuple(map(int,A[i]))]+z if e==0 else z+[tuple(map(int,A[i]))]
        out.append([q for j,q in enumerate(z) if j==0 or q!=z[j-1]])
    for d in c.get('eye',[]):      # trace11: fine face curves, no snapping
        d=np.array(d,float)*U+1; loop=int(np.hypot(*(d[0]-d[-1]))<1)
        if loop: d[-1]=d[0]
        if len(d)==2: z=np.linspace(d[0],d[1],20)
        else: tk,_=splprep(d.T,s=0,k=min(3,len(d)-1),per=loop); z=np.array(splev(np.linspace(0,1,70),tk)).T
        z=[tuple(int(round(v)) for v in q) for q in z]; out.append([q for j,q in enumerate(z) if j==0 or q!=z[j-1]])
    return out
def main(cfg,name):
    c=json.load(open(cfg))[name]; F=c['faces']; Hb=c.get('hair',[])
    g=cv2.imread(c['src'],0)
    for e in c.get('fill',[]): cv2.fillPoly(g,[np.int32(e)],0)      # trace10: black hair made solid, so only its edge is traced
    for e in c.get('erase',[]): cv2.fillPoly(g,[np.int32(e)],255)
    for d in c.get('draw',[]): cv2.polylines(g,[np.int32(d)],False,0,4,cv2.LINE_AA)
    for a0,b0,a1,b1 in c.get('wipe',[]): g[b0:b1,a0:a1]=255
    for d in c.get('fine',[]): cv2.polylines(g,[np.int32(d)],False,0,2,cv2.LINE_AA)
    for x,y,r in c.get('circ',[]): cv2.circle(g,(x,y),r+4,255,-1); cv2.circle(g,(x,y),r,0,3,cv2.LINE_AA)
    for r,pa in c.get('pearls',[]):      # trace8: redraw a headband as one clean row of pearls, radius r, along the path
        P=np.array(pa,float); sg=np.hypot(*np.diff(P,axis=0).T); cu=np.r_[0,np.cumsum(sg)]; n=max(2,int(round(cu[-1]/(2*r+1))))
        cv2.polylines(g,[np.int32(P)],False,255,int(2*r+c.get('pw',8)),cv2.LINE_AA)
        for d in np.linspace(0,cu[-1],n+1): cv2.circle(g,(int(np.interp(d,cu,P[:,0])*16),int(np.interp(d,cu,P[:,1])*16)),int(r*16),0,2,cv2.LINE_AA,4)
    big=cv2.resize(g,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC); RAW=[]
    for x0,y0,x1,y1 in c.get('solid',[]):      # Dec 31: black lettering, clock hands and notes inside these boxes become one smooth outline each
        q=big[y0*U:y1*U,x0*U:x1*U]; E=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
        m=cv2.morphologyEx((q<135).astype(np.uint8),cv2.MORPH_OPEN,E(4)); f=cv2.morphologyEx(m,cv2.MORPH_OPEN,E(8)); n,l,st,_=cv2.connectedComponentsWithStats(m)
        for i in range(1,n):
            o=l==i; x,y,w,h,a=st[i]
            if a<350 or f[o].mean()<c.get('sol',.3) or x<=1 or y<=1 or x+w>=q.shape[1]-1 or y+h>=q.shape[0]-1: continue
            z=(cv2.GaussianBlur(cv2.copyMakeBorder(o.astype(np.float32),9,9,9,9,cv2.BORDER_CONSTANT),(0,0),2)>.5).astype(np.uint8)[9:-9,9:-9]
            for k_ in cv2.findContours(z,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
                if len(k_)>24: p=[(int(a0)+x0*U,int(b0)+y0*U) for a0,b0 in k_[:,0]]; RAW.append(p+[p[0]])
            q[cv2.dilate(o.astype(np.uint8),E(7))>0]=255
    for d in c.get('curve',[]):      # trace9: hand-placed strands are drawn on the 3x picture with a thin pen, so close strands stay apart
        from scipy.interpolate import splprep,splev
        e=[d[0]]+[q for p,q in zip(d,d[1:]) if q!=p]; tk,_=splprep(np.array(e,float).T,s=0,k=min(3,len(e)-1)); z=np.array(splev(np.linspace(0,1,80),tk)).T
        cv2.polylines(big,[np.int32(((z+.5)*U-.5)*16)],False,0,3,cv2.LINE_AA,4)
    th=np.full(big.shape,c.get('th',140),np.uint8)
    for x0,y0,x1,y1 in Hb: th[y0*U:y1*U,x0*U:x1*U]=c.get('hth',140)   # trace9: hair keeps the stricter cut so strands do not crowd
    for x0,y0,x1,y1 in F: th[y0*U:y1*U,x0*U:x1*U]=165
    ink=(big<th).astype(np.uint8)
    raw=(big<c.get('bth',120)).astype(np.uint8)
    k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    fm=np.zeros_like(ink); hm=np.zeros_like(ink)
    for x0,y0,x1,y1 in F: fm[y0*U:y1*U,x0*U:x1*U]=1
    for x0,y0,x1,y1 in Hb: hm[y0*U:y1*U,x0*U:x1*U]=1
    hm[fm>0]=0
    if c.get('slit',4): ink=np.where(hm>0,cv2.morphologyEx(ink,cv2.MORPH_CLOSE,k(c.get('slit',4))),ink).astype(np.uint8)
    if c.get('fill'):      # close thin highlights between a filled part and the hair's own edge
        fl=np.zeros_like(ink)
        for e in c['fill']: cv2.fillPoly(fl,[np.int32(np.array(e)*U)],1)
        near=cv2.dilate(fl,k(15))&hm; ink=np.where(near>0,cv2.morphologyEx(ink,cv2.MORPH_CLOSE,k(7)),ink).astype(np.uint8)
    # solid black areas become outlines: hair masses, brows, pupils
    al=((hm+fm)>0)
    tH=cv2.morphologyEx(ink,cv2.MORPH_OPEN,k(c.get('hr',11))); cH=cv2.erode(tH,k(5))
    nb,lb,sb,cb=cv2.connectedComponentsWithStats(cH)
    for i in range(1,nb):     # leave pupils to the finer face step
        x,y=cb[i]/U
        if sb[i,4]<2500 and any(p<=x<=r and q<=y<=t for p,q,r,t in F): cH[lb==i]=0
    tF=cv2.morphologyEx(ink,cv2.MORPH_OPEN,k(c.get('fr',6))); cF=cv2.erode(tF,k(3))
    near=cv2.dilate(cH,k(16)); cF[(near>0)|(fm==0)]=0
    if 'feat' in c:      # outline solid black only inside these boxes (mouths, open eyes); rest of the face stays single lines
        fe=np.zeros_like(ink)
        for x0,y0,x1,y1 in c['feat']: fe[y0*U:y1*U,x0*U:x1*U]=1
        cF[fe==0]=0; cH[(fm>0)]=0
    for x0,y0,x1,y1 in c.get('thin',[]): cF[y0*U:y1*U,x0*U:x1*U]=0; cH[y0*U:y1*U,x0*U:x1*U]=0   # closed eyes and brows stay single lines
    ink[((cH>0)&al)|(cF>0)]=0
    if c.get('smooth',1) and Hb:      # trace10: smooth the ragged edge of solid hair
        M=((tH>0)&(hm>0)).astype(np.uint8); S=(cv2.GaussianBlur(M.astype(np.float32),(0,0),5)>.5).astype(np.uint8)
        ring=S&(1-cv2.erode(S,k(4))); ink=((ink>0)&(cv2.dilate(M|S,k(c.get('dm',2)))==0)|((ink>0)&(hm==0))|(ring>0)&(hm>0)).astype(np.uint8)
    n,lab,st,ct=cv2.connectedComponentsWithStats(ink,connectivity=8)
    for i in range(1,n):
        x,y=ct[i]/U; face=any(a<=x<=cc and b<=y<=d for a,b,cc,d in F)
        face=face or any(p<=x<=r and q<=y<=s2 for p,q,r,s2 in c.get('flowers',[]))
        if st[i,4]<40 or (not face and max(st[i,2],st[i,3])<c.get('speck',14)*U):
            z=y_slice(st[i]); ink[z][lab[z]==i]=0
    ps=[[(x,y) for y,x in p] for p in T.trace_skeleton(wiped(allblack(raw,skeletonize(ink>0),c),c))]
    ps=touchjoin(ps,.5); mn=c.get('minlen',12)*U
    FL=c.get('flowers',[]); ps=prune(ps,F+FL,mn); ps=bridge(ps,F,c.get('gap',12)*U); ps=touchjoin(ps,-.2)
    hb=[p for p in ps]
    ps=[p for p in ps if T.plen(p)>=(7 if inb(p,F) else 9 if inb(p,FL) else (c.get('hairmin',22)*U if inb(p,Hb) else mn))]
    ps+=strands(c,ps)
    if c.get('raw'): RAW+=[[(int(round(x*U+1)),int(round(y*U+1))) for x,y in p] for p in json.load(open(c['raw']))]   # Dec 31: ready-made lines from another drawing go in as they are
    ps=[[(min(max(a,0),g.shape[1]*U-1),min(max(b,0),g.shape[0]*U-1)) for a,b in p] for p in ps]+RAW
    tot=sum(map(T.plen,ps)); ps=split_long(ps,tot/N*.9)
    # grow ropes from touching pieces
    L=[T.plen(p) for p in ps]; P=[np.array(p[::6]+[p[-1]],float) for p in ps]
    from scipy.spatial import cKDTree
    tr=[cKDTree(q) for q in P]; n=len(ps); D=np.full((n,n),1e9)
    bb=np.array([[*q.min(0),*q.max(0)] for q in P])
    for i in range(n):
        for j in range(i+1,n):
            dx=max(bb[i,0]-bb[j,2],bb[j,0]-bb[i,2],0); dy=max(bb[i,1]-bb[j,3],bb[j,1]-bb[i,3],0)
            D[i,j]=D[j,i]=math.hypot(dx,dy) if dx+dy>400 else (tr[i].query(P[j])[0].min())
    G={i:[i] for i in range(n)}; GL={i:L[i]+10*U for i in range(n)}; GB={i:bb[i].copy() for i in range(n)}
    while len(G)>N:
        i=min(G,key=lambda k:GL[k])
        def cost(j):
            d=max(0,D[i,j]-6); b=np.array([*np.minimum(GB[i][:2],GB[j][:2]),*np.maximum(GB[i][2:],GB[j][2:])])
            return GL[j]+d*4+.6*math.hypot(b[2]-b[0],b[3]-b[1])
        j=min((k for k in G if k!=i),key=cost)
        GB[j]=np.array([*np.minimum(GB[i][:2],GB[j][:2]),*np.maximum(GB[i][2:],GB[j][2:])])
        G[j]+=G.pop(i); GL[j]+=GL.pop(i); D[j]=np.minimum(D[j],D[i]); D[:,j]=D[j]
    def cv(p):
        q=T.rdp(p,c.get('ff',.8) if inb(p,F) else .9 if inb(p,Hb+FL) else 1.8); return [[round(T.X0+x/U*T.K,2),round(T.Y0+y/U*T.K,2)] for x,y in q]
    gs=list(G.values()); thick=cv2.distanceTransform(ink,cv2.DIST_L2,3)
    w=[]
    for x in gs: w.append(np.median([thick[b,a] for i in x for a,b in ps[i][::8]]))
    cut=np.percentile(w,60); lines=[]; comps=[]
    for x,t in zip(gs,w):
        q=T.nn_order([cv(ps[i]) for i in sorted(x,key=lambda i:-L[i])])
        lines.append([1 if t<=cut or any(inb(ps[i],F) or inb(ps[i],Hb) for i in x) else 0,[r for r in q if len(r)>1]])
        m=np.zeros((1100,1700),np.uint8)
        for i in x: cv2.polylines(m,[np.int32(ps[i])//3+20],False,255,3)
        comps.append(cv2.connectedComponents(m)[0]-1)
    json.dump({"lines":lines},open(name+'.json','w'))
    print(name,'lines',len(lines),'pieces/rope',round(sum(len(l[1]) for l in lines)/N,1),'bits/rope',round(np.mean(comps),1),'len spread',[round(v) for v in np.percentile(list(GL.values()),[0,10,50,90,100])])
    r=np.full((3072,4608,3),255,np.uint8)
    rng=np.random.RandomState(4); r2=r.copy()
    for t,q in lines:
        col=tuple(int(v) for v in rng.randint(0,200,3))
        for p in q:
            z=np.int32([((x-T.X0)/T.K*3,(y-T.Y0)/T.K*3) for x,y in p]); cv2.polylines(r,[z],False,(0,0,0),6 if t else 10,cv2.LINE_AA); cv2.polylines(r2,[z],False,col,9,cv2.LINE_AA)
    cv2.imwrite(name+'_a.png',cv2.resize(r,(1536,1024),interpolation=cv2.INTER_AREA)); cv2.imwrite(name+'_c.png',cv2.resize(r2,(1536,1024),interpolation=cv2.INTER_AREA))
def y_slice(s): return (slice(s[1],s[1]+s[3]),slice(s[0],s[0]+s[2]))
main(sys.argv[1],sys.argv[2])
