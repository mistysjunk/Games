import cv2,numpy as np
# q1: the faint lines inside the two light beams made black
g=cv2.imread('q1o.png',0); m=np.zeros_like(g)
for p in ([(345,115),(440,90),(640,330),(620,380),(500,450),(440,440)],[(1195,120),(1100,90),(900,330),(920,380),(1050,450),(1110,440)]): cv2.fillPoly(m,[np.int32(p)],1)
b=cv2.GaussianBlur(g,(0,0),1); loc=cv2.GaussianBlur(cv2.dilate(g,np.ones((15,15))),(0,0),5)
z=g.copy(); nr=cv2.erode(g,np.ones((9,9)))>95; z[(m>0)&nr&(b<loc.astype(int)-14)]=0; cv2.imwrite('q1.png',z)
# q7: grey floor tiles become outlines
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
g=cv2.imread('q7o.png',0); b=cv2.medianBlur(g,9); m=((b>65)&(b<185)).astype(np.uint8); m[:770]=0; m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,K(5)),cv2.MORPH_CLOSE,K(3))
n,l,st,_=cv2.connectedComponentsWithStats(m)
for i in range(1,n):
    if st[i,4]<300: m[l==i]=0
z=g.copy(); z[(cv2.dilate(m,K(4))>0)&(cv2.GaussianBlur(g,(0,0),1)>58)]=255
for c in cv2.findContours(cv2.dilate(m,K(1)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]: cv2.polylines(z,[cv2.approxPolyDP(c,2.5,True)],True,0,4,cv2.LINE_AA)
cv2.imwrite('q7.png',z)
# q4: "Spruy" on the hair spray can becomes "Spray"
g=cv2.imread('q4o.png',0); cv2.polylines(g,[np.int32([(156,660),(162,654),(169,652),(176,655)])],False,0,8,cv2.LINE_AA); cv2.imwrite('q4.png',g)
# q6: the card said B I N N O, the second N becomes a G
g=cv2.imread('q6o.png',0); cv2.fillPoly(g,[np.int32([(770,901),(836,896),(846,928),(784,937),(768,912)])],255)
cv2.ellipse(g,(806,915),(25,11),8,5,305,0,8,cv2.LINE_AA); cv2.line(g,(831,917),(812,914),0,7,cv2.LINE_AA); cv2.imwrite('q6.png',g)
