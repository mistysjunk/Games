import cv2,numpy as np
from base import H
import sys
S=620;T=[]
for k in sys.argv[2:]:
    g=cv2.imread(k+'.png')
    for i,(h,(a,b,c,d)) in enumerate(H[k]):
        w=max(c-a,d-b)+(10 if (c-a)>60 else 8); x=(a+c-w)//2; y=(b+d-w)//2; s=S/w
        z=cv2.resize(g[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC)
        for v in range(x,x+w):
            if v%10==0: q=int((v-x+.5)*s); z[:,q]=(z[:,q]*.5+np.array([0,0,255])*.5).astype(np.uint8); cv2.putText(z,str(v),(q+2,11),0,.4,(200,0,0),1)
        for v in range(y,y+w):
            if v%10==0: q=int((v-y+.5)*s); z[q]=(z[q]*.5+np.array([0,0,255])*.5).astype(np.uint8); cv2.putText(z,str(v),(1,q-2),0,.4,(200,0,0),1)
        cv2.putText(z,f'{k}.{i}',(S-80,S-8),0,.8,(0,130,0),2); cv2.rectangle(z,(0,0),(S-1,S-1),(0,130,0),2); T.append(z)
while len(T)%6: T.append(np.full((S,S,3),255,np.uint8))
for n in range(0,len(T),6): cv2.imwrite(f'{sys.argv[1]}{n//6}.png',np.vstack([np.hstack(T[j:j+3]) for j in (n,n+3)]))
