import cv2,numpy as np
S=4
def outline(g,box,r=3.2,w=2.2):   # solid black shapes in a box become outlines
    x0,y0,x1,y1=box; c=cv2.resize(g[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); ink=(c<130).astype(np.uint8)
    k=lambda q: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(q*S)+1,)*2)
    core=cv2.erode(cv2.morphologyEx(ink,cv2.MORPH_OPEN,k(r)),k(w)); c[core>0]=255
    g[y0:y1,x0:x1]=cv2.resize(c,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
def record(g,lab,rim,occ,ts,gaps,start=0):   # lab, rim: (cx,cy,rx,ry,angle); grooves become clean rings
    H,W=g.shape; el=lambda e,d: ((e[0]*16,e[1]*16),e)
    m=np.zeros_like(g); cv2.ellipse(m,((rim[0],rim[1]),(2*rim[2]-15,2*rim[3]-15),rim[4]),255,-1); cv2.ellipse(m,((lab[0],lab[1]),(2*lab[2]+14,2*lab[3]+13),lab[4]),0,-1)
    for o in occ: cv2.fillPoly(m,[np.int32(o)],0)
    g[m>0]=255; L=np.full((H*S,W*S),255,np.uint8)
    for n,t in enumerate(ts):
        e=[a*(1-t)+b*t for a,b in zip(lab,rim)]
        for a,b in gaps[n%len(gaps)]:
            q=np.radians(np.linspace(a,b,120)); u,v=e[2]*np.cos(q),e[3]*np.sin(q); th=np.radians(e[4])
            P=np.c_[e[0]+u*np.cos(th)-v*np.sin(th),e[1]+u*np.sin(th)+v*np.cos(th)]*S; cv2.polylines(L,[np.int32(P)],False,0,int(3*S))
    L=cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA); m2=cv2.erode(m,np.ones((5,5),np.uint8)); g[m2>0]=np.minimum(g,L)[m2>0]
g=cv2.imread('r2o.png',0)
arm=[(818,508),(821,491),(837,475),(888,457),(925,461),(1000,427),(1045,440),(946,482),(941,521),(880,549),(825,535)]
record(g,(721,501,99,28,0),(704,513,264,76,0),[arm,[(700,456),(744,456),(744,505),(700,505)]],[.27,.52,.77],[[(100,262),(-60,75)],[(120,285),(-45,95)],[(95,250),(-75,70)]])
rm=((878,890),(212,208),0)
d3=cv2.ellipse2Poly((int(rm[0][0]),int(rm[0][1])),(int(rm[1][0]/2+5),int(rm[1][1]/2+5)),int(rm[2]),0,360,5)
record(g,(632,893,61,22,0),(631,900,166,57,0),[d3],[.3,.6],[[(100,262),(-60,75)],[(120,285),(-45,95)]])
hand=[(1000,840),(976,862),(952,893),(928,912),(913,922),(913,943),(930,950),(948,946),(960,925),(980,906),(1005,890)]
record(g,(879,883,44,44,0),(rm[0][0],rm[0][1],rm[1][0]/2,rm[1][1]/2,0),[hand],[.28,.54,.79],[[(100,262),(-60,75)],[(120,285),(-45,95)],[(95,250),(-75,70)]])
for b in [(285,695,380,795),(1205,905,1370,985)]: outline(g,b)
cv2.imwrite('r2.png',g)
g=cv2.imread('r1o.png',0)
for b in [(722,275,800,315),(1095,285,1180,335)]: outline(g,b)
cv2.imwrite('r1.png',g)
