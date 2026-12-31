"""eyesheet.py : every eye, one crop each with a pixel grid (thin line = 2 px, numbered = 10 px), to read points off. e0.png, e1.png ..."""
import cv2,numpy as np
P=[('q1',392,456,30),('q1',552,772,32),('q1',1278,704,34),('q2',226,244,34),('q2',568,688,34),('q2',1234,630,36),('q3',418,126,34),('q3',212,646,34),('q3',1304,452,34),('q4',386,86,40),('q4',424,78,40),('q4',188,546,40),('q4',1268,232,40),('q5',282,562,34),('q5',1168,264,34),('q6',346,784,36),('q6',708,588,34),('q6',1202,634,34)]
S=520;T=[]
for k,x,y,w in P:
    s=S/w; z=cv2.resize(cv2.imread(k+'o.png')[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC)
    for ax,o in ((1,x),(0,y)):
        for v in range(o,o+w):
            if v%2: continue
            q=int((v-o+.5)*s); a=.55 if v%10==0 else .2; c=np.array([0,0,255])
            if ax: z[:,q]=z[:,q]*(1-a)+c*a
            else: z[q]=z[q]*(1-a)+c*a
            if v%10==0: cv2.putText(z,str(v),(q+2,12) if ax else (1,q-3),0,.5,(200,0,0),1)
    cv2.putText(z,k,(S-40,S-8),0,.7,(0,130,0),2); T.append(cv2.copyMakeBorder(z,2,2,2,2,0,value=(0,130,0)))
while len(T)%6: T.append(T[0]*0)
for n in range(0,len(T),6): cv2.imwrite(f'e{n//6}.png',np.vstack([np.hstack(T[n+j:n+j+3]) for j in (0,3)]))
