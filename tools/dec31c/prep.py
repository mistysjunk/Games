"""q2 (cards): the grey stripes and grey checks are made white, their black edges kept; an edge line is added where grey meets white with no black line."""
import cv2,numpy as np
g=cv2.imread('q2o.png',0); K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
b=cv2.medianBlur(g,5); m=((b>95)&(b<175)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3))
n,l,st,_=cv2.connectedComponentsWithStats(m)
for i in range(1,n):
    if st[i,4]<120: m[l==i]=0
z=g.copy(); d=cv2.dilate(m,K(3)); z[(d>0)&(g>78)]=255
# bare edges: grey next to white
c=cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(2)); ring=cv2.dilate(c,K(2))&(1-c); w=(cv2.erode(g,K(3))>95).astype(np.uint8); bare=cv2.morphologyEx(ring&w,cv2.MORPH_CLOSE,K(1))
n,l,st,_=cv2.connectedComponentsWithStats(bare)
for i in range(1,n):
    if max(st[i,2],st[i,3])>=22: z[l==i]=0; print(st[i])
cv2.imwrite('q2.png',z)
# q5 (giant gumballs): the scratchy black shadow in the chute becomes two clean arcs
from scipy.interpolate import splprep,splev
g=cv2.imread('q5o.png',0)
def sp(t):
    p=np.array([tuple(map(float,q.split(','))) for q in t.split()]); tk,_=splprep(p.T,s=0,k=3); return np.int32(np.array(splev(np.linspace(0,1,300),tk)).T*16)
o=sp('447,706 455,672 465,640 480,611 501,589 530,573 570,563 620,560 670,561 720,569 765,583 800,600 830,624 850,652 864,693')
b=sp('463,706 473,681 484,656 500,630 522,607 550,589 585,577 625,573 660,573 700,580 735,593 765,614 785,640 797,662 803,675')
f=sp('775,673 803,675 830,682 850,690 868,699')
cv2.fillPoly(g,[np.vstack([o,b[::-1]])],255,cv2.LINE_8,4)
for c in (o,b): cv2.polylines(g,[c],False,255,14,cv2.LINE_8,4)
for c in (o,b,f): cv2.polylines(g,[c],False,0,7,cv2.LINE_AA,4)
cv2.imwrite('q5.png',g)
