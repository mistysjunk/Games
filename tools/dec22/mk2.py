import json,math,os
import numpy as np
from base import H
C={}
for k,v in H.items():
    C[k]=dict(src=k+'.png',faces=[list(f) for _,f in v],hair=[list(h) for h,_ in v],hr=40,fr=14,slit=0,hairmin=7,minlen=11,ff=.5,skw=[],st=[],eye=[])
def circ(x,y,r,ry=None): ry=ry or r; return [(x+r*math.cos(t*math.pi/8),y+ry*math.sin(t*math.pi/8)) for t in range(17)]
def I(x,y,r,ry=None,a=-38): ry=ry or r; return [(x+r*math.cos(math.radians(t)),y+ry*math.sin(math.radians(t))) for t in [a+(180-2*a)*j/14 for j in range(15)]]
def W(k,*p): C[k]['skw']+=p
def S(k,*p): C[k]['st']+=p
def E(k,*p): C[k]['eye']+=p
def R(k,x,y,r,ry=None,top=None,inner=0):
    W(k,circ(x,y,r+2.5,(ry or r)+2.5)); E(k,circ(x,y,r,ry))
    if inner: E(k,circ(x,y,r*.45,(ry or r)*.5))
    if top: W(k,circ(*top[:2],top[2]+1.5)); E(k,circ(*top))
def FL(k,x,y,R,n=5,a=.3):
    W(k,circ(x,y,R+2.5)); E(k,circ(x,y,R*.2)); E(k,[(x+R*(.5+.5*abs(math.sin(n/2*t+a)))*math.cos(t),y+R*(.5+.5*abs(math.sin(n/2*t+a)))*math.sin(t)) for t in [i*2*math.pi/60 for i in range(61)]])
def Y(k,lid,low,iris,*lash,m=2.5,w=None):   # one open eye: wipe the old one, then lid, lower lid, iris arc, lashes
    if w: W(k,w)
    else:
        import cv2
        P=np.array(lid+(low or [])+[q for l in lash for q in l],np.float32); h=cv2.convexHull(P)[:,0]; c=h.mean(0)
        W(k,[tuple(map(float,q+(q-c)/max(1e-6,np.hypot(*(q-c)))*m)) for q in h])
    E(k,lid,*([low] if low else []),I(*iris),*lash)
def dots(k,r,*P):
    for x,y in P: E(k,circ(x,y,r))
import os
if os.path.exists("eyes.py"): exec(open("eyes.py").read())
C['x2']['flowers']=[[985,45,1205,185]]; C['x3']['flowers']=[[680,50,915,185]]; C['x5']['flowers']=[[1305,60,1505,210]]; C['x6']['flowers']=[[1105,60,1345,195]]; C['x8']['flowers']=[[60,280,232,530]]
json.dump(C,open('cfg.json','w'))
