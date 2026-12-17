import cv2,sys,numpy as np
from crops_boxes import B
suf=sys.argv[1] if len(sys.argv)>1 else ''; ks=sys.argv[2:] or list(B)
for k in ks:
    g=cv2.imread(k+suf+'.png'); o=[]
    for a,b,c,d in B[k]:
        s=900/(c-a); z=cv2.resize(g[b:d,a:c],(900,900),interpolation=cv2.INTER_CUBIC)
        for v in range(100,900,100): cv2.line(z,(v,0),(v,10),(0,0,255),2); cv2.putText(z,str(v),(v+3,14),0,.45,(0,0,255),1); cv2.line(z,(0,v),(10,v),(0,0,255),2); cv2.putText(z,str(v),(2,v-3),0,.45,(0,0,255),1)
        cv2.line(z,(899,0),(899,900),(0,160,0),2); o.append(z)
    cv2.imwrite('crop_'+k+suf+'.png',np.hstack(o))
