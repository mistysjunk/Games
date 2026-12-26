import cv2
def AE(k,gx,gy,w):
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



for a in [('r1',188,554,9),('r1',782,422,7.5),('r1',1138,634,12),('r2',268,562.5,12)]: AE(*a)
W('r2',[(961,728),(979,727.5),(979,733),(969,739.5),(961,739.5)],[(1296,490.5),(1304,490),(1314.5,496),(1314,501.5),(1298,498.5)])
E('r2',[(963.5,736),(969.5,735.8),(976.5,730.5)],[(966,736.3),(965,739.4)],[(971.5,735),(972.2,738)],[(1298.5,494.3),(1305,497.5),(1312,498.3)],[(1302,496.2),(1300.8,499)],[(1307.5,498),(1307.5,501)])
C['r1']['flowers']=[[0,0,250,390],[455,0,720,345],[345,635,485,755],[150,145,295,220],[735,785,1010,865],[80,670,265,765],[1330,215,1395,275],[1440,210,1510,265]]
C['r2']['flowers']=[[355,0,580,425],[700,0,860,130],[215,250,405,375],[85,55,310,210],[285,695,380,795],[1205,890,1470,990],[75,690,215,790],[1280,270,1470,395],[865,870,893,898],[615,884,650,902],[905,905,965,950]]
def crumbs(k,poly,gap):
    g=_c.imread(k+'o.png',0); m=np.zeros_like(g); _c.fillPoly(m,[np.int32(poly)],1); n,l,s,ct=_c.connectedComponentsWithStats(((g<150)&(m>0)).astype(np.uint8)); K=[]
    for i in range(1,n):
        if 3<=s[i,4]<=40 and max(s[i,2],s[i,3])<=8:
            p=tuple(map(float,ct[i]))
            if all(math.hypot(p[0]-q[0],p[1]-q[1])>gap for q in K): K.append(p)
    print('crumbs',len(K)); dots(k,1.8,*K)
crumbs('r1',[(800,150),(860,115),(960,100),(1060,140),(1085,190),(1060,240),(1050,285),(800,275),(810,210)],32)
crumbs('r1',[(1020,75),(1130,50),(1215,85),(1240,140),(1200,180),(1190,240),(1140,250),(1140,170),(1100,115)],32)
crumbs('r1',[(170,815),(285,760),(330,770),(290,800),(290,840),(390,870),(470,820),(475,780),(570,800),(430,850),(400,885),(270,880)],30)
MO('r1',(198,569),(207.5,565),(205,572.5))
