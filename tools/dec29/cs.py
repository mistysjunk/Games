import cv2,glob,sys,numpy as np
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=sorted(glob.glob(d+'/[0-9]*.png')); I=[]
for p in f:
    z=cv2.resize(cv2.imread(p),(430,283),interpolation=cv2.INTER_AREA); cv2.putText(z,p[-6:-4],(4,22),0,.7,(255,255,255),2); I.append(z)
while len(I)%c: I.append(I[0]*0)
R=[np.hstack(I[i:i+c]) for i in range(0,len(I),c)]
for n in range(0,len(R),5): cv2.imwrite(f'{o}_{n//5}.png',np.vstack(R[n:n+5]))
