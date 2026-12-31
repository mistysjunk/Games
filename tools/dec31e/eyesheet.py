"""eyesheet.py : the big eyes, one crop each with a pixel grid, to read points off"""
import cv2,numpy as np
P=[('q2',222,140,40),('q2',240,155,36),('q2',1368,276,40),('q2',1338,292,42),('q3',240,140,70),('q3',326,180,64),('q4',234,78,36),('q4',276,82,40),('q4',438,94,46),('q4',482,100,46),('q4',584,108,60),('q4',648,76,56),('q5',338,110,54),('q5',402,124,46),('q5',1290,88,56),('q5',1230,124,50),('q6',268,130,64),('q6',338,156,56),('q7',254,132,72),('q7',336,160,64),('q8',222,112,76),('q8',306,140,66),('q3',1226,632,34),('q3',1258,634,36)]
S=460;T=[]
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
for n in range(0,24,12): cv2.imwrite(f'e{n//12}.png',np.vstack([np.hstack(T[j:j+4]) for j in range(n,n+12,4)]))
