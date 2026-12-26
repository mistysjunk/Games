"""Dec 26 second batch. Reads u1o.png.. writes u1.png..  u3: the arcade machine's game is a made-up one (Fairy Flight); no real game characters."""
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
exec(open('/home/claude/games/tools/dec26/prep.py').read().split('# t1\n')[0])
A=lambda g:np.ones_like(g)
def wp(g,P): cv2.fillPoly(g,[np.int32(P)],255)
def star(x,y,r,a=-90): return [(x+(r if i%2==0 else r*.45)*math.cos(math.radians(a+36*i)),y+(r if i%2==0 else r*.45)*math.sin(math.radians(a+36*i))) for i in range(10)]
def heart(x,y,s): return [(x+s*16*math.sin(t)**3/16,y-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16) for t in np.linspace(0,2*math.pi,60)[:-1]]
g=cv2.imread('u1o.png',0); outline(g,(776,708,800,748),2.2,1.5); cv2.imwrite('u1.png',g)
g=cv2.imread('u2o.png',0); cv2.imwrite('u2.png',g)
g=cv2.imread('u4o.png',0); cv2.imwrite('u4.png',g)
g=cv2.imread('u3o.png',0)
# side art
m=np.zeros_like(g); cv2.ellipse(m,(160,441),(82,108),0,0,360,1,-1); m[:,:80]=0; g[m>0]=255
lines(g,[[(97,332),(92,385),(82.5,552)]],A(g),5); wp(g,[(104,340),(110,340),(110,540),(92,548)])
poly(g,[(x,y+(x-160)*-.12) for x,y in heart(163,440,58)],5)
# name on top
wp(g,[(306,32),(812,68),(821,100),(832,198),(329,203),(323,150)]); g[199:222,540:612]=255
lines(g,[[(301,42),(823,81)]],A(g),4); lines(g,[[(530,211),(620,212)]],A(g),5)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',62*4); im=Image.new('L',(3600,500),255); d=ImageDraw.Draw(im); x=40
for c in 'FAIRY FLIGHT':
    d.text((x,90),c,font=F,fill=255,stroke_width=14,stroke_fill=0); x+=d.textlength(c,font=F)*(.6 if c==' ' else 1)+34
T=np.array(im); w=x-10; s=470/w; M=np.float32([[s,0,340],[s*.0735,s*1.75,52]])
t=cv2.warpAffine(T,M,(g.shape[1],g.shape[0]),flags=cv2.INTER_AREA,borderValue=255); g=np.minimum(g,t)
# screen
S0=[(284,266),(400,261),(712,260),(808,582),(612,586),(612,562),(604,545),(592,522),(570,508),(545,496),(515,494),(490,502),(470,515),(455,526),(430,530),(428,505),(415,490),(410,470),(395,453),(375,445),(345,438),(325,440)]
wp(g,S0); vm=np.zeros_like(g); wp(vm,S0); vm=cv2.erode(vm,k(3))
Hm=cv2.getPerspectiveTransform(np.float32([(0,0),(400,0),(400,300),(0,300)]),np.float32([(291,274),(704,266),(799,574),(381,590)]))
def q(P,close=True):
    P=list(P)+([P[0]] if close else []); return cv2.perspectiveTransform(np.float32([P]),Hm)[0]
L=[[(291,274),(704,266),(799,574),(613,581)],[(291,274),(337,437)]]; lines(g,L,A(g),4)
D=[star(45,125,17),star(228,175,16),star(205,42,17),heart(300,30,12),heart(335,30,12),heart(370,30,12)]
D+=[[(262,140),(288,140),(288,272),(262,272)],[(352,140),(378,140),(378,272),(352,272)],[(257,140),(293,140),(275,98)],[(347,140),(383,140),(365,98)],[(305,130),(335,130),(335,185),(305,185)],[(300,130),(340,130),(320,82)]]
O=[[(288,185),(352,185)],[(308,272),(308,235),(313,224),(320,220),(327,224),(332,235),(332,272)],[(240,272),(400,272)],[(20,60),(26,48),(38,44),(48,30),(64,32),(72,44),(86,46),(92,60),(20,60)]]
D+=[heart(320,157,7),heart(275,170,6),heart(365,170,6)]
bx,by=158,108
from scipy.interpolate import splprep,splev
def loop(P):
    P=np.array(P+[P[0]],float); t,_=splprep(P.T,s=0,per=1); return np.array(splev(np.linspace(0,1,50)[:-1],t)).T
for s in (1,-1):
    for W in ([(5,-10),(14,-36),(36,-48),(56,-38),(50,-12),(28,0),(5,-1)],[(5,6),(26,6),(40,20),(33,40),(16,36),(5,20)]): D.append(loop([(bx+s*a,by+b) for a,b in W]))
    O.append([(bx+s*2,by-24),(bx+s*7,by-42),(bx+s*16,by-54)])
D.append([(bx+4.5*math.cos(t),by+4+28*math.sin(t)) for t in np.linspace(0,2*math.pi,24)[:-1]])
lines(g,[q(P) for P in D]+[q(P,False) for P in O],vm,3)
wp(g,[(326,434),(384,434),(384,446),(352,452),(345,458),(336,452)]); g[488:500,506:560]=255
b=np.zeros_like(g); wp(b,[(1108,333),(1424,313),(1419,394),(1108,394)]); cv2.fillPoly(b,[np.int32([(1345,268),(1415,240),(1395,300),(1306,386),(1288,378),(1292,360)])],0); g[b>0]=255
b=cv2.erode(b,k(2)); lines(g,[[(1100,339),(1430,320)],[(1100,368),(1430,353)]]+[[(x+3,310),(x,400)] for x in range(1117,1420,29)],b,3)
cv2.imwrite('u3.png',g)
