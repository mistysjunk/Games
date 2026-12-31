import cv2,sys,json,numpy as np
from base import H
sys.path.insert(0,'.')
X0,Y0,K=None,None,None
import importlib; sys.path.insert(0,'/home/claude/games/tools/through-the-ages'); import trace as T
S=470
def ren(k):
    r=np.full((1024*4,1536*4,3),255,np.uint8)
    for t,q in json.load(open(k+'.json'))['lines']:
        for p in q: cv2.polylines(r,[np.int32([((x-T.X0)/T.K*4,(y-T.Y0)/T.K*4) for x,y in p])],False,(0,0,0),5,cv2.LINE_AA)
    return r
for k in sys.argv[1:]:
    g=cv2.imread(k+'.png'); r=ren(k); o=[]
    for i,((a,b,c,d),f) in enumerate(H[k]):
        w=max(c-a,d-b)+10; x=max(0,(a+c-w)//2); y=max(0,(b+d-w)//2)
        A=cv2.resize(g[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC); B=cv2.resize(r[y*4:(y+w)*4,x*4:(x+w)*4],(S,S),interpolation=cv2.INTER_AREA)
        s=S/w
        for z in (A,):
            for v in range(x,x+w):
                if v%20==0: q=int((v-x)*s); cv2.line(z,(q,0),(q,8),(0,0,255),2); cv2.putText(z,str(v),(q+2,20),0,.4,(0,0,255),1)
            for v in range(y,y+w):
                if v%20==0: q=int((v-y)*s); cv2.line(z,(0,q),(8,q),(0,0,255),2); cv2.putText(z,str(v),(0,q-3),0,.4,(0,0,255),1)
        cv2.putText(A,f'{k}.{i}',(S-70,S-8),0,.7,(0,130,0),2)
        o.append(cv2.copyMakeBorder(np.hstack([A,B]),2,2,2,2,0,value=(0,130,0)))
    if len(o)%2: o.append(np.full_like(o[0],255))
    cv2.imwrite('s_'+k+'.png',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
