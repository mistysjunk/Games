"""Dec 31 (fifth job). q2: grey areas (people in the back, stage edges, lamp shine) made white, black edges kept, an edge added where grey meets white. q5: the glitch at the top of the sign cleaned. q1: heel reflections on the floor removed. q7: scratchy dark floor tiles made plain."""
import cv2,numpy as np
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
g=cv2.imread('q2o.png',0); b=cv2.medianBlur(g,5); m=((b>42)&(b<200)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(4))
A=np.zeros_like(m)
for x0,y0,x1,y1 in [(0,430,96,580),(296,434,490,580),(975,436,1094,612),(220,640,400,740),(46,640,100,700),(1120,745,1536,850)]: A[y0:y1,x0:x1]=1
m&=A; n,l,st,_=cv2.connectedComponentsWithStats(m)
for i in range(1,n):
    if st[i,4]<250: m[l==i]=0
z=g.copy(); z[(cv2.dilate(m,K(3))>0)&(g>42)]=255
c=(cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(2)),K(1)).astype(np.float32),(0,0),2)>.5).astype(np.uint8)
z[(c>0)&(g>42)]=255; cv2.drawContours(z,cv2.findContours(c,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0],-1,0,4)
cv2.imwrite('q2.png',z)
g=cv2.imread('q1o.png',0)
for x0,y0,x1,y1 in [(480,925,1080,962),(110,952,200,966),(1340,960,1420,966),(270,882,320,945),(1200,872,1250,945),(340,860,362,930),(1160,866,1185,930),(1470,896,1520,960)]: g[y0:y1,x0:x1]=255
cv2.imwrite('q1.png',g)
g=cv2.imread('q5o.png',0)
cv2.fillPoly(g,[np.int32([(872,12),(915,12),(915,58),(906,62),(880,74),(872,56)])],255)
cv2.line(g,(868,17),(918,11),0,6,cv2.LINE_AA); cv2.circle(g,(893,34),12,0,4,cv2.LINE_AA); cv2.line(g,(862,65),(918,55),0,4,cv2.LINE_AA)
g[252:282,724:731]=255; cv2.imwrite('q5.png',g)
g=cv2.imread('q7o.png',0); g[812:834,8:29]=255
for t in ('0,914 41,893 45,903 0,927','0,970 49,943 53,953 0,988','30,1023 88,980 90,993 58,1023','157,1023 224,972 236,975 182,1023','238,1023 279,986 291,989 255,1023','310,1023 336,1002 344,1008 326,1023'):
    p=np.int32([tuple(map(int,q.split(','))) for q in t.split()]); cv2.fillPoly(g,[p],255); cv2.polylines(g,[p],True,255,6)
    for a,b in ((p[0],p[1]),(p[2],p[3])): cv2.line(g,tuple(map(int,a)),tuple(map(int,b)),0,4,cv2.LINE_AA)
cv2.imwrite('q7.png',g)
