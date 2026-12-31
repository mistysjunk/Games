import cv2,numpy as np
P=[('q1',185,325,64),('q1',250,325,50),('q1',686,405,24),('q1',1192,484,24),('q1',1138,682,24),('q2',214,320,34),('q2',236,306,30),('q2',904,96,34),('q2',884,92,26),('q2',1146,646,34),('q2',1118,656,30),('q3',250,252,34),('q3',1188,104,34),('q3',1172,102,26),('q3',722,684,34),('q3',692,680,34),('q2',548,96,120),('q2',680,80,90)]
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
for n in range(0,len(T),6): cv2.imwrite(f'e{n//6}.png',np.vstack([np.hstack(T[n+j:n+j+3]) for j in (0,3)]))
