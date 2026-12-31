"""eyesheet.py : every eye, one crop each with a pixel grid (thin line = 2 px, numbered = 10 px), to read points off. e0.png, e1.png ..."""
import cv2,numpy as np
P=[('q1',344,70,44),('q1',1098,358,28),('q1',1070,352,28),('q1',326,664,30),('q2',302,132,28),('q2',434,664,30),('q2',1262,434,30),('q3',294,218,28),('q3',450,598,28),('q3',1300,122,28),('q1',728,190,104),('q1',872,140,90)]
S=520;T=[]
for k,x,y,w in P:
    s=S/w; z=cv2.resize(cv2.imread(k+'o.png')[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC)
    for ax,o in ((1,x),(0,y)):
        for v in range(o,o+w):
            if v%(2 if w<60 else 5): continue
            q=int((v-o+.5)*s); a=.55 if v%10==0 else .2; c=np.array([0,0,255])
            if ax: z[:,q]=z[:,q]*(1-a)+c*a
            else: z[q]=z[q]*(1-a)+c*a
            if v%10==0: cv2.putText(z,str(v),(q+2,12) if ax else (1,q-3),0,.5,(200,0,0),1)
    cv2.putText(z,k,(S-40,S-8),0,.7,(0,130,0),2); T.append(cv2.copyMakeBorder(z,2,2,2,2,0,value=(0,130,0)))
while len(T)%6: T.append(T[0]*0)
for n in range(0,len(T),6): cv2.imwrite(f'e{n//6}.png',np.vstack([np.hstack(T[n+j:n+j+3]) for j in (0,3)]))
