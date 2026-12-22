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
for a in [('y1',1062,131,17),('y1',1163,577,15),('y2',967,111,16),('y2',1087,533,18),('y4',869,169.5,11)]: AE(*a)
def MO(k,a,b,c,nose=None):
    W(k,[(a[0]-3,a[1]-3),(b[0]+3,b[1]-3),(b[0]+2,b[1]+3),(c[0]+2,c[1]+3.5),(c[0]-3,c[1]+3),(a[0]-2,a[1]+3)])
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+2.2); E(k,[a,m,b]); E(k,[(a[0]+1.5,a[1]+1),c,(b[0]-1,b[1]+1)])
    if nose: E(k,[nose,(nose[0]+.8,nose[1]+2)])
Y('y4',[(395.5,508),(396.5,503),(399,499.5),(402,499),(405.2,503)],[(395.5,508),(399,508.6),(402.5,508)],(401.8,503,2.6,4.2,-60))
import cv2 as _c
def sugar(k,box):   # sugar dots on gumdrops: read their real places from the picture, keep every one that is well spaced
    x0,y0,x1,y1=box; g=(_c.imread(k+'.png',0)[y0:y1,x0:x1]<150).astype(np.uint8); n,l,s,ct=_c.connectedComponentsWithStats(g); K=[]
    for i in range(1,n):
        if 3<=s[i,4]<=30 and max(s[i,2],s[i,3])<=7:
            p=(x0+ct[i][0],y0+ct[i][1])
            if all(math.hypot(p[0]-q[0],p[1]-q[1])>13 for q in K): K.append(p)
    print(k,box,len(K)); dots(k,1.7,*K)
for b in [(500,562,608,640),(602,560,690,618),(1085,845,1200,945),(5,762,85,835),(1440,765,1530,840),(905,740,985,800)]: sugar('y5',b)
C['y5']['flowers'].append([92,705,208,815])
R('y1',1083.5,158,3.6,5); R('y1',1186,614.5,3.8,5.2,(1186,606.5,2.4)); R('y2',987.5,145,3.4,5); R('y2',1102.5,579,4.6,6.6,(1103,568,2.8)); R('y2',285,490,4.6,6.6,(286,479.5,2.6)); R('y4',384.5,538,4.6,6.4)
