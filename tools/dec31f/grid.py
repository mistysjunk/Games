import cv2,sys,numpy as np
k,a,b,c,d,s,o=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]
z=cv2.resize(cv2.imread(k+'o.png')[b:d,a:c],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
for v in range(a,c):
    if v%10==0: q=(v-a)*s; z[:,q]=z[:,q]*.4+np.array([0,0,255])*.6; cv2.putText(z,str(v),(q+2,11),0,.4,(255,0,0),1)
for v in range(b,d):
    if v%10==0: q=(v-b)*s; z[q]=z[q]*.4+np.array([0,0,255])*.6; cv2.putText(z,str(v),(1,q-2),0,.4,(255,0,0),1)
cv2.imwrite(o,z)
