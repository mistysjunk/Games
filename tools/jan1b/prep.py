import cv2,numpy as np
g=cv2.imread('q4o.png',0).astype(float)
# grey skin, hair and key shading goes white; only the real black lines stay
g=np.clip((g-20)*255/(118-20),0,255); cv2.imwrite('q4.png',cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_GRAY2BGR))
