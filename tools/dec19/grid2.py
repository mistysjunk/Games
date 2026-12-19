import cv2,numpy as np
B=[('r2',185,290,130),('r3',195,160,180),('r3',890,835,160),('r1',1075,138,120),('r2',1070,165,240),('r3',1190,10,170),('r5',1252,452,70),('r1',600,290,140),('r4',640,495,160)]
S=620;T=[]
for k,x,y,w in B:
    g=cv2.imread(k+'.png'); s=S/w; z=np.full((w,w,3),255,np.uint8); q=g[y:y+w,x:x+w]; z[:q.shape[0],:q.shape[1]]=q; z=cv2.resize(z,(S,S),interpolation=cv2.INTER_CUBIC)
    for v in range(x,x+w):
        if v%10==0: q=int((v-x+.5)*s); z[:,q]=(z[:,q]*.5+np.array([0,0,255])*.5).astype(np.uint8); cv2.putText(z,str(v),(q+2,11),0,.38,(200,0,0),1)
    for v in range(y,y+w):
        if v%10==0: q=int((v-y+.5)*s); z[q]=(z[q]*.5+np.array([0,0,255])*.5).astype(np.uint8); cv2.putText(z,str(v),(1,q-2),0,.38,(200,0,0),1)
    cv2.rectangle(z,(0,0),(S-1,S-1),(0,130,0),2); T.append(z)
cv2.imwrite('h0.png',np.vstack([np.hstack(T[j:j+3]) for j in (0,3)])); cv2.imwrite('h1.png',np.hstack(T[6:9]))
