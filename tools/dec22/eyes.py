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
    lid=[(x0-.3,y0+h*.62),(x0+W1*.22,y0+h*.2),(x0+W1*.55,y0+h*.02),(x0+W1*.85,y0+h*.22),(x1+.3,y0+h*.6)]
    Y(k,lid,None,(ix,y0+h*.42,W1*.25,h*.5,-28),w=[(x0-2,y0-1.2),(x1+2,y0-1.2),(x1+2.2,y0+h+1.5),(x0-2.2,y0+h+1.5)])
for a in [('x1',762.3,371.3,12),('x1',1178,299.5,11),('x1',278.5,684.6,10),('x2',524.5,317.8,11),('x2',1103.5,663.7,12),('x3',180,437.8,11),('x3',684,262.4,9),('x3',875,583.6,10),('x3',1319.6,409.2,10),('x4',1105.3,476.5,11),('x5',942.7,199.2,11),('x5',622,583.7,11),('x5',1064.5,549.7,13),('x6',557.4,194,9),('x6',802,324.4,10),('x6',1231.4,287.8,9),('x6',1260.3,670,10),('x7',573,257.5,9),('x7',1154,395.6,11),('x8',362,325,14),('x8',930,418.6,14)]: AE(*a)
def MO(k,a,b,c,nose=None):
    W(k,[(a[0]-3,a[1]-3),(b[0]+3,b[1]-3),(b[0]+2,b[1]+3),(c[0]+2,c[1]+3.5),(c[0]-3,c[1]+3),(a[0]-2,a[1]+3)])
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+2.2); E(k,[a,m,b]); E(k,[(a[0]+1.5,a[1]+1),c,(b[0]-1,b[1]+1)])
    if nose: E(k,[nose,(nose[0]+.8,nose[1]+2)])
MO('x3',(687.6,276.5),(698.5,277),(693,282.5),(697.5,271))
MO('x7',(556,271),(568.6,272),(561,279.5))
