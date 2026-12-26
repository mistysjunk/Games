"""Dec 26: cleans the ChatGPT pictures before tracing. Reads t1o.png.. writes t1.png.."""
import cv2,numpy as np
S=4
exec(open('/home/claude/games/tools/dec25c/prep.py').read().split('def record')[0].split('S=4\n')[1])
k=lambda q: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,)*2)
def lines(g,L,mask,w=2.6):      # clean lines, only where mask says so
    H,W=g.shape; c=np.full((H*S,W*S),255,np.uint8)
    for p in L: cv2.polylines(c,[np.int32(np.array(p,float)*S)],False,0,int(w*S))
    c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); g[mask>0]=np.minimum(g,c)[mask>0]
def poly(g,P,w=2.6): lines(g,[list(P)+[P[0]]],np.ones_like(g),w)
def white(g,*B):
    for a,b,c,d in B: g[b:d,a:c]=255
def mesh(g,ell,occ,gap,ang):    # speaker netting becomes a wider, clean criss-cross
    m=np.zeros_like(g); cv2.ellipse(m,(ell[:2],(2*ell[2],2*ell[3]),0),255,-1)
    for o in occ: cv2.fillPoly(m,[np.int32(o)],0)
    g[m>0]=255; L=[]
    for s in (1,-1):
        d=np.array([np.cos(np.radians(ang)),s*np.sin(np.radians(ang))]); n=np.array([-d[1],d[0]])
        for i in range(-20,21): c=np.array(ell[:2])+n*(i+.5)*gap; L.append([c-d*400,c+d*400])
    lines(g,L,cv2.erode(m,k(2)),2.4)
# t1
g=cv2.imread('t1o.png',0); white(g,(672,305,697,322),(118,514,140,533)); cv2.imwrite('t1.png',g)
# t2: dark floor tiles become a clean floor grid
g=cv2.imread('t2o.png',0); F=np.zeros_like(g); F[742:]=1
t=cv2.morphologyEx((((g>38)&(g<100))*F).astype(np.uint8),cv2.MORPH_OPEN,k(3)); z=cv2.dilate(t,k(4))
g[(z>0)&(g>36)]=255
free=((g>150)&(F>0)).astype(np.uint8); free=cv2.erode(free,k(2)); n,l,s,_=cv2.connectedComponentsWithStats(free,connectivity=4)
v=np.bincount(l[(t>0)&(free>0)],minlength=n); keep=np.array([i>0 and v[i]>60 for i in range(n)])
m=(keep[l]).astype(np.uint8); m=cv2.erode(m,k(2)); m[1013:]=0
cv2.imwrite('mask2.png',cv2.addWeighted(g,.6,m*255,.4,0))
Y=lambda q: 735+q/1.4
X=lambda q: q/1.4
L=[[(0,Y(a)),(1536,Y(b))] for a,b in ((97,110),(168,184),(240,250),(322,333))]
for i in range(-9,21):
    x=65+191.3*i; L.append([(X(x),Y(392)),(X(x+(1072-x)*(372/1438)),Y(20))])
L.append([(0,1011),(1536,1011)])
lines(g,L,m); white(g,(259,884,284,911),(1478,743,1536,757)); cv2.imwrite('t2.png',g)
# t3
g=cv2.imread('t3o.png',0)
sp=lambda P:[(1010+x/2.2,320+y/2.2) for x,y in P]
mesh(g,(1169,519.5,136,165),[sp([(246,490),(376,328),(576,495),(532,575),(540,640),(610,780),(480,810),(420,700),(360,650),(340,590)]),sp([(680,300),(600,325),(562,420),(568,480),(582,500),(592,595),(625,630),(680,660)])],27,50)
mesh(g,(424,527,106.5,141),[[(300,380),(408,380),(394,440),(405,470),(386,520),(380,560),(390,590),(398,615),(380,640),(384,700),(300,700)],[(560,505),(520,512),(494,530),(483,555),(474,580),(467,620),(425,612),(403,622),(402,640),(424,690),(560,690)]],27,50)
white(g,(708,698,734,722),(765,700,798,722),(824,701,858,723),(887,701,914,727),(949,704,973,729))
for P in ([(713,699),(713,719),(732,709.5)],[(781,702),(781,720),(766,711)],[(797,703),(797,721),(782.5,712)],[(826,703),(826,721),(840,711.5)],[(841,703),(841,721),(857,712)],[(889,704),(910,705),(908,725),(887.5,724)]): poly(g,P)
lines(g,[[(957,708),(954,727)],[(967,708.5),(964,727.5)]],np.ones_like(g))
for b in [(775,872,822,902),(888,893,930,926),(1003,810,1036,840),(1106,832,1144,862),(716,951,746,971),(824,973,854,993),(1040,912,1072,934),(1174,520,1196,544),(1203,544,1227,568)]: outline(g,b,3,1.8)
white(g,(1218,214,1322,298)); lines(g,[[(1224,230+14.5*i),(1317,221+14.5*i)] for i in range(5)],np.ones_like(g))
white(g,(1291,328,1341,384)); lines(g,[[(1296,337+13.5*i),(1337,335+13.5*i)] for i in range(4)],np.ones_like(g))
for P in ([(1246,376),(1254,381),(1262,392),(1258,402),(1248,398)],[(1275,418),(1283,418),(1297,455),(1299,466),(1296,474),(1278,464)]): cv2.fillPoly(g,[np.int32(P)],255)
white(g,(520,485,527,500),(836,950,850,960),(1277,584,1283,592),(763,960,808,985)); poly(g,[(768,962),(805,969),(804,981),(766,974)])
cv2.imwrite('t3.png',g)
g=cv2.imread('t4o.png',0); white(g,(513,396,528,413)); cv2.imwrite('t4.png',g)
