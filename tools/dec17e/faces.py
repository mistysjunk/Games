import cv2,sys,json,numpy as np
suf=sys.argv[1] if len(sys.argv)>1 else ''
C=json.load(open('cfg.json')); L=[(k,i) for k in C for i in range(len(C[k]['faces']))]; S=640; T=[]
for k,i in L:
    a,b,c,d=C[k]['faces'][i]; a,b=a-4,b-6; w=max(c-a,d-b)+6; g=cv2.imread(k+suf+'.png'); z=cv2.resize(g[b:b+w,a:a+w],(S,S),interpolation=cv2.INTER_CUBIC); s=S/w
    for v in range(a,a+w):
        if v%10==0: x=int((v-a+.5)*s); z[:,x]=(z[:,x]*.6+np.array([0,0,255])*.4).astype(np.uint8); cv2.putText(z,str(v),(x+2,12),0,.42,(200,0,0),1)
    for v in range(b,b+w):
        if v%10==0: y=int((v-b+.5)*s); z[y]=(z[y]*.6+np.array([0,0,255])*.4).astype(np.uint8); cv2.putText(z,str(v),(2,y-2),0,.42,(200,0,0),1)
    cv2.putText(z,f'{k} {i}',(S-70,S-8),0,.6,(0,130,0),2); cv2.rectangle(z,(0,0),(S-1,S-1),(0,130,0),1); T.append(z)
while len(T)%2: T.append(np.full((S,S,3),255,np.uint8))
for n in range(0,len(T),4): cv2.imwrite(f'f{n//4}{suf}.png',np.vstack([np.hstack(T[j:j+2]) for j in range(n,min(n+4,len(T)),2)]))
print(len(L))
