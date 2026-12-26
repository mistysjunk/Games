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
C['w1']['flowers']=[[600,712,915,877],[725,430,770,520],[155,425,300,505],[985,355,1060,430],[960,365,985,410]]
C['w2']['flowers']=[[350,30,525,245],[130,240,325,430],[738,475,822,545],[1225,420,1255,445]]
C['w3']['flowers']=[[300,310,370,412],[345,440,442,497],[1118,516,1204,732],[690,770,860,905],[748,270,792,314]]
for a in [('w1',333,296,11,334),('w1',912,296,12,910),('w1',1125,625,11,1123.5),('w2',235,535,11,236.5),('w2',786,393,11,789),('w2',1270,279,13,1268),('w3',346,262,9,348.5),('w3',908,121,8,910.5),('w3',1162,479,7.5,1162),('w3',722,742,8,723.5)]: AE(*a)
# star and lightning tips: take off the little spur past each point
for x,y,r in [(219,29,8),(292,62,8),(138,103,8),(149,196,8),(630,13,17),(501,182,9),(521,282,20),(137,518,17),(359,497,15),(223,572,11),(328,726,8.5),(399,760,8.5),(378,853,7),(277,879,12),(1028,571,8),(873,612,8),(886,705,12),(999,679,7),(960,920,8),(850,942,8),(870,982,8),(1120,928,7),(1036,997,10)]: W('w3',circ(x,y,r))
