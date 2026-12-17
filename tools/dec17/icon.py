"""Icon: the feathered flapper from The Flapper Perfume Fairies (v5), rainbow glow on night blue."""
import json,sys,cv2,numpy as np
sys.path.insert(0,'/home/claude/games/tools/through-the-ages'); import trace as T
x0,y0,w=92,-8,372; S=1024; k=S/w; m=np.zeros((S,S),np.uint8)
for t,q in json.load(open('v5.json'))['lines']:
    for p in q: cv2.polylines(m,[np.int32([(((x-T.X0)/T.K-x0)*k*8,((y-T.Y0)/T.K-y0)*k*8) for x,y in p])],False,255,9,cv2.LINE_AA,3)
yy,xx=np.mgrid[0:S,0:S]; h=np.uint8(((xx+yy)/(2*S)*165+165)%180)
c=cv2.cvtColor(np.dstack([h,np.full_like(h,130),np.full_like(h,255)]),cv2.COLOR_HSV2BGR).astype(float)
bg=np.zeros((S,S,3))+(38,11,8); bg+=np.exp(-((xx-200)**2+(yy-150)**2)/2/300**2)[...,None]*np.array((74,31,20))
g=cv2.GaussianBlur(m,(0,0),16).astype(float)/255; a=m[...,None]/255
o=np.clip(bg+c*g[...,None]*.6,0,255)*(1-a)+c*a
for s in (180,192,512): cv2.imwrite(f'/home/claude/games/icon-fairies-through-the-ages-{s}.png',cv2.resize(np.uint8(o),(s,s),interpolation=cv2.INTER_AREA))
