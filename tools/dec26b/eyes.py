import cv2
def AE(k,gx,gy,w,ixf=None):
    g=cv2.imread(k+'.png',0); r=int(w/2+3); x,y=int(gx)-r,int(gy)-r
    c=cv2.resize(g[y:y+2*r+1,x:x+2*r+1],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    n,l,s,ct=cv2.connectedComponentsWithStats((c<130).astype(np.uint8)); b=None
    for i in range(1,n):
        if s[i,4]<60: continue
        d=np.hypot(*(ct[i]-c.shape[0]/2)); v=d-s[i,4]*.03
        if b is None or v<b[0]: b=(v,i)
    i=b[1]; x0=x+s[i,0]/4; y0=y+s[i,1]/4; W1=s[i,2]/4; h=s[i,3]/4
    print(k,round(gx),round(gy),'box',x0,y0,W1,h)
    W1=max(W1,w*.75); W1=min(W1,w*1.25); h=min(max(h,W1*.62),W1*.95); x1=x0+W1; m=y0+h*.55
    M=(l==i); ys,xs=np.nonzero(cv2.erode(M.astype(np.uint8),np.ones((5,5),np.uint8))); ix=x+xs.mean()/4 if len(xs) else x0+W1/2; ix=min(max(ix,x0+W1*.36),x1-W1*.36)
    if ixf: ix=ixf
    lid=[(x0-.3,y0+h*.62),(x0+W1*.22,y0+h*.2),(x0+W1*.55,y0+h*.02),(x0+W1*.85,y0+h*.22),(x1+1,y0+h*.72)]
    Y(k,lid,None,(ix,y0+h*.36,W1*.21,h*.42,2),w=[(x0-2,y0-1.2),(x1+2,y0-1.2),(x1+2.2,y0+h+1.5),(x0-2.2,y0+h+1.5)])
def MO(k,a,b,c,nose=None):
    W(k,[(a[0]-3,a[1]-3),(b[0]+3,b[1]-3),(b[0]+2,b[1]+3),(c[0]+2,c[1]+3.5),(c[0]-3,c[1]+3),(a[0]-2,a[1]+3)])
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+2.2); E(k,[a,m,b]); E(k,[(a[0]+1.5,a[1]+1),c,(b[0]-1,b[1]+1)])
    if nose: E(k,[nose,(nose[0]+.8,nose[1]+2)])
import cv2 as _c
def sugar(k,box):   # sugar dots on gumdrops: read their real places from the picture, keep every one that is well spaced
    x0,y0,x1,y1=box; g=(_c.imread(k+'.png',0)[y0:y1,x0:x1]<150).astype(np.uint8); n,l,s,ct=_c.connectedComponentsWithStats(g); K=[]
    for i in range(1,n):
        if 3<=s[i,4]<=30 and max(s[i,2],s[i,3])<=7:
            p=(x0+ct[i][0],y0+ct[i][1])
            if all(math.hypot(p[0]-q[0],p[1]-q[1])>13 for q in K): K.append(p)
    print(k,box,len(K)); dots(k,1.7,*K)



def crumbs(k,poly,gap):
    g=_c.imread(k+'o.png',0); m=np.zeros_like(g); _c.fillPoly(m,[np.int32(poly)],1); n,l,s,ct=_c.connectedComponentsWithStats(((g<150)&(m>0)).astype(np.uint8)); K=[]
    for i in range(1,n):
        if 3<=s[i,4]<=40 and max(s[i,2],s[i,3])<=8:
            p=tuple(map(float,ct[i]))
            if all(math.hypot(p[0]-q[0],p[1]-q[1])>gap for q in K): K.append(p)
    print('crumbs',len(K)); dots(k,1.8,*K)
C['u1']['flowers']=[[160,60,465,255],[1235,690,1372,772],[772,700,804,752],[115,445,215,575],[175,740,235,785]]
C['u2']['flowers']=[[690,420,1060,680],[420,860,545,925],[560,780,850,865],[680,225,735,262],[1250,600,1450,650],[1255,755,1445,810]]
C['u3']['flowers']=[[335,60,825,165],[1135,110,1495,270],[285,262,805,585],[900,490,990,540],[1200,725,1370,830],[1105,316,1428,402]]
C['u4']['flowers']=[[625,435,995,580],[1310,590,1410,645],[1205,520,1275,560]]
for a in [('u1',384,387,10,387.5),('u1',974,87,12,976),('u1',218,694,11,218.5),('u1',792,645,11,794.5),('u1',1251,598,12,1251),('u2',780,125,17,783),('u2',239,597,16,243),('u2',755,903,22,753),('u3',387,502,13,391),('u3',1153,584,15,1150),('u4',914,225,18,914),('u4',263,598,15,265),('u4',1351,508,17,1347)]: AE(*a)
