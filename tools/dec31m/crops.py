import cv2,sys,numpy as np
# out S cols k,x,y,w ...
o,S,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[]
for a in sys.argv[4:]:
    k,x,y,w=a.split(',');x,y,w=int(x),int(y),int(w);z=cv2.imread(k+'.png')[y:y+w,x:x+w];z=cv2.copyMakeBorder(z,0,w-z.shape[0],0,w-z.shape[1],cv2.BORDER_CONSTANT,value=(200,200,200));T.append(cv2.copyMakeBorder(cv2.resize(z,(S,S),interpolation=cv2.INTER_CUBIC),2,2,2,2,0,value=(0,130,0)))
while len(T)%C:T.append(T[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
