import cv2,numpy as np
# q3: grey skin shading goes white; only the real black lines stay
for k in ('q1','q2','q3'):
    g=cv2.imread(k+'o.png',0).astype(float)
    if k=='q3': g=np.clip((g-20)*255/(178-20),0,255)
    cv2.imwrite(k+'.png',cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_GRAY2BGR))
