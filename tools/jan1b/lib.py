def I(x,y,r,ry=None,a=-12): ry=ry or r; return [(x+r*math.cos(math.radians(t)),y+ry*math.sin(math.radians(t))) for t in [a+(180-2*a)*j/14 for j in range(15)]]
SH={}
def pts(t): return [tuple(map(float,q.split(','))) for q in t.split()]
# every solid black area is found by itself: hair in the hair boxes (shine kept), lettering, clock hands, notes, tyres
import cv2
def auto(k,r=4,hair=(),only=(),mn=60):
    g=cv2.imread(k+'.png',0); m=(g<120).astype(np.uint8); K=lambda q:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,)*2)
    A=np.zeros_like(m)
    for i,(h,f) in enumerate(H[k]): A[h[1]-4:h[3]+4,h[0]-4:h[2]+4]=1
    B=[]
    for i in hair:
        h,f=H[k][i]; w=np.zeros_like(m); w[h[1]-3:h[3]+3,h[0]-3:h[2]+3]=1; z=m&w
        o=cv2.morphologyEx(z,cv2.MORPH_OPEN,K(3)); o=cv2.morphologyEx(cv2.copyMakeBorder(o,9,9,9,9,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,K(5))[9:-9,9:-9]
        n,l,st,_=cv2.connectedComponentsWithStats(o)
        if n<2: print("no solid hair",k,i); continue
        j=max(range(1,n),key=lambda q:st[q,4]); s=max(st[j,4]*.12,40)
        for j in range(1,n):
            if st[j,4]>=s: c=cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0][0][:,0]; B.append([c.astype(float).tolist(),SH.get(k,22),4])
    o=cv2.morphologyEx(m*(1-A),cv2.MORPH_OPEN,K(r)); o=cv2.dilate(o,K(4)); n,l,st,_=cv2.connectedComponentsWithStats(o)
    for j in range(1,n):
        x,y,w,h,a=st[j]
        if a<mn or not any(p<x+w/2<c and q<y+h/2<d for p,q,c,d in only): continue
        c=cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0][0][:,0]; B.append([c.astype(float).tolist(),8,2])
    C[k]['bhs']=B
def T(k,x,t,b,r):      # teardrop earring from its top to its bottom
    n=[(x,t),(x+r*.45,t+(b-t)*.35),(x+r,b-r),(x+r*.7,b-r*.3),(x,b),(x-r*.7,b-r*.3),(x-r,b-r),(x-r*.45,t+(b-t)*.35),(x,t)]
    cy=(t+b)/2; W(k,[(x+(p-x)*1.7,cy+(q-cy)*1.35) for p,q in n]); E(k,n)
def Z(k,lid,*l,w=None):   # closed eye
    if w: W(k,w)
    else:
        P=np.array(lid+[q for a in l for q in a],np.float32); h=cv2.convexHull(P)[:,0]; c=h.mean(0); W(k,[tuple(map(float,q+(q-c)/max(1e-6,np.hypot(*(q-c)))*3.2)) for q in h])
    E(k,lid,*l)

def rd(k,*B,lo=12,hi=420,mx=26,g=1.2):   # Dec 31: solid round dots (polka dots, plug holes) in the boxes become clean little circles
    m=(cv2.imread(k+'.png',0)<120).astype(np.uint8); n,l,st,ct=cv2.connectedComponentsWithStats(m)
    for j in range(1,n):
        x,y,w,h,a=st[j]; cx,cy=ct[j]
        if not(lo<=a<=hi and max(w,h)<=mx and a>.62*w*h and max(w,h)<1.9*min(w,h)) or not any(p<cx<c and q<cy<d for p,q,c,d in B): continue
        if any(p<cx<c and q<cy<d for _,(p,q,c,d) in H[k]): continue
        W(k,circ(cx,cy,w/2+2.5,h/2+2.5)); E(k,circ(cx,cy,max(w/2-.8,2),max(h/2-.8,2)))

def star(k,x0,y0,x1,y1,e=4,s=3.2):   # Dec 31: an outlined star becomes clean straight points
    g=cv2.imread(k+'.png',0); m=np.zeros_like(g); m[y0:y1,x0:x1]=(g[y0:y1,x0:x1]<130); n,l,st,_=cv2.connectedComponentsWithStats(m); j=max(range(1,n),key=lambda q:st[q,4])
    c=max(cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); W(k,[tuple(map(float,p)) for p in cv2.approxPolyDP(cv2.convexHull(c),1,True)[:,0]])
    p=cv2.approxPolyDP(c,e,True)[:,0].astype(float); o=p.mean(0); q=[tuple(v+(o-v)/np.hypot(*(o-v))*s) for v in p]; q.append(q[0]); E(k,*[list(a) for a in zip(q,q[1:])]); print(k,'star',len(p))
