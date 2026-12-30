"""Cleans q2 (record grooves, grey bars) and q3 (grey palm tree) before tracing."""
import cv2,numpy as np
g=cv2.imread('q2o.png',0)
# grey bars on the lamps: one thin line each
R=np.zeros_like(g); 
for b in ((20,415,215,745),(255,425,420,480),(470,475,650,675)): cv2.rectangle(R,b[:2],b[2:],255,-1)
m=((g>85)&(g<215)&(R>0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,ct=cv2.connectedComponentsWithStats(m); lines=[]
for i in range(1,n):
    if st[i,4]<60 or max(st[i,2:4])<22: continue
    y,x=np.where(l==i); vx,vy,x0,y0=cv2.fitLine(np.float32(np.c_[x,y]),cv2.DIST_L2,0,.01,.01).ravel(); t=(x-x0)*vx+(y-y0)*vy; lines.append(((x0+vx*t.min(),y0+vy*t.min()),(x0+vx*t.max(),y0+vy*t.max())))
g[cv2.dilate(m,np.ones((7,7),np.uint8))>0]=255
print('bars',len(lines))
for a,b in lines: cv2.line(g,tuple(int(v) for v in a),tuple(int(v) for v in b),0,3,cv2.LINE_AA)
# record
E=np.zeros_like(g); cv2.ellipse(E,(1006,901),(484,126),0,0,360,255,-1); cv2.fillPoly(E,[np.int32([(1090,774),(1180,781),(1260,791),(1330,802),(1345,830),(1090,800)])],255)
cv2.ellipse(E,(1018,892),(181,59),0,0,360,0,-1)
for P in ([(1005,740),(980,785),(945,818),(947,840),(966,870),(990,870),(1005,850),(1064,850),(1064,830),(1086,780),(1097,740)],[(1170,850),(1176,836),(1200,820),(1295,808),(1312,813),(1500,745),(1536,760),(1536,800),(1332,864),(1332,882),(1307,896),(1278,900),(1278,932),(1223,948),(1185,932),(1185,912),(1170,902)]): cv2.fillPoly(E,[np.int32(P)],0)
D=np.full_like(g,255)
def el(t,a0,a1,w=3): cv2.ellipse(D,(int(1018-12*t),int(892+10*t)),(int(177+312*t),int(55+76*t)),0,a0,a1,0,w,cv2.LINE_AA)
for t in (.2,.42,.64,.85): el(t,0,360)
for t in (.31,.53,.745):
    el(t,18,50); el(t,196,232); el(t,120,142)
g=np.where(E>0,D,g); cv2.imwrite('q2.png',cv2.cvtColor(g,cv2.COLOR_GRAY2BGR))
z=cv2.imread('q3o.png'); b=z[55:350,1000:1358]; b[b.max(2)<205]=0; cv2.imwrite('q3.png',z)
