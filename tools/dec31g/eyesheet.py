"""eyesheet.py : the big eyes, one crop each with a pixel grid, to read points off"""
import cv2,numpy as np
P=[('q1',298,236,60),('q1',722,622,66),('q1',1272,466,72),('q2',206,276,60),('q2',520,646,60),('q2',1094,722,60)]
S=640;T=[]
for k,x,y,w in P:
    s=S/w; z=cv2.resize(cv2.imread(k+'o.png')[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC)
    for v in range(x,x+w):
        if v%5==0:
            q=int((v-x+.5)*s); a=.5 if v%10==0 else .25; z[:,q]=(z[:,q]*(1-a)+np.array([0,0,255])*a)
            if v%10==0: cv2.putText(z,str(v),(q+2,11),0,.42,(200,0,0),1)
    for v in range(y,y+w):
        if v%5==0:
            q=int((v-y+.5)*s); a=.5 if v%10==0 else .25; z[q]=(z[q]*(1-a)+np.array([0,0,255])*a)
            if v%10==0: cv2.putText(z,str(v),(1,q-2),0,.42,(200,0,0),1)
    cv2.putText(z,k,(S-40,S-8),0,.7,(0,130,0),2); T.append(cv2.copyMakeBorder(z,2,2,2,2,0,value=(0,130,0)))
for n in range(0,1): cv2.imwrite(f'e{n//12}.png',np.vstack([np.hstack(T[j:j+3]) for j in (0,3)]))
