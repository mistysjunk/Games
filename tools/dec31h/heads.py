import cv2,numpy as np
B=[('q1',325,425,110),('q1',490,735,110),('q1',1260,650,170),('q2',125,205,160),('q2',470,655,160),('q2',1200,590,150),('q3',320,85,150),('q3',110,605,160),('q3',1280,405,150),('q4',280,0,200),('q4',20,500,250),('q4',1220,165,180),('q5',190,515,150),('q5',1140,205,150),('q6',290,745,110),('q6',665,560,110),('q6',1175,590,110)]
S=500;T=[]
for k,x,y,w in B:
    s=S/w;z=cv2.resize(cv2.imread(k+'o.png')[y:y+w,x:x+w],(S,S),interpolation=cv2.INTER_CUBIC)
    for v in range(x,x+w):
        if v%10==0:
            q=int((v-x)*s);z[:,q]=z[:,q]*.6+np.array([0,0,255])*.4
            if v%20==0:cv2.putText(z,str(v),(q+2,11),0,.4,(200,0,0),1)
    for v in range(y,y+w):
        if v%10==0:
            q=int((v-y)*s);z[q]=z[q]*.6+np.array([0,0,255])*.4
            if v%20==0:cv2.putText(z,str(v),(1,q-2),0,.4,(200,0,0),1)
    cv2.putText(z,k,(S-40,S-8),0,.7,(0,130,0),2);T.append(z)
while len(T)%9:T.append(T[0]*0)
for n in range(0,len(T),9):cv2.imwrite(f'h{n//9}.png',np.vstack([np.hstack(T[n+j:n+j+3]) for j in (0,3,6)]))
