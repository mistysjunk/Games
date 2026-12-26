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
C['v1']['flowers']=[[1170,50,1465,250],[295,358,392,390],[460,485,505,525],[800,325,832,345]]
C['v2']['flowers']=[[430,12,762,162],[1235,790,1345,866],[1200,505,1262,620],[1255,785,1285,808]]
for a in [('v1',825,202,12,828),('v1',742,773,13,744),('v1',1242,461,11,1241),('v2',300,541,12,302),('v2',683,431,11,682.5),('v2',1144,221,11,1145)]: AE(*a)
W('v1',[(514,447),(528,447),(528,460),(514,460)],[(528.5,461),(542,461),(542,472.5),(531,472.5)])
E('v1',[(515.5,451.5),(519.5,449.3),(524,451),(526,455)],[(519.3,451.5),(517.8,456),(520.5,458.5),(523.3,456),(523.6,452.5)],[(530,466.5),(534,463),(538.5,463.5),(541.5,468)],[(534.6,465),(533.2,469.3),(536,471.3),(539,469.3),(539.3,466)])
_h=lambda P:[(500+(a-65)/3.77,420+(b-72)/3.8) for a,b in P]
W('v1',_h([(108,90),(125,20),(240,20),(358,85),(358,215),(330,300),(285,360),(205,365),(218,328),(262,290),(284,220),(255,138),(190,92)]))
_z=_h([(112,92),(130,48),(162,62),(184,32),(202,66),(238,42),(236,78),(278,72),(258,102),(322,98),(302,124),(348,150),(318,160),(350,208),(320,200),(326,254),(296,238),(296,300),(272,262),(268,346),(236,312),(212,344)])
E('v1',*[[a,b] for a,b in zip(_z,_z[1:])]); E('v1',_h([(205,72),(212,98)]),_h([(275,140),(305,150)]),_h([(284,200),(312,210)]))
