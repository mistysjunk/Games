"""Dec 26 third batch. Reads v1o.png, v2o.png; writes v1.png, v2.png."""
import cv2,numpy as np
exec(open('/home/claude/games/tools/dec26/prep.py').read().split('# t1\n')[0])
g=cv2.imread('v1o.png',0)
mesh(g,(152.5,413,86.5,113),[],27,50)
mesh(g,(523,408,74,102),[[(455,475),(478,428),(510,372),(545,337),(585,325),(640,325),(640,560),(400,560),(400,415),(445,418)]],27,50)
for x in (311,376): cv2.circle(g,(x,374),10,255,-1); lines(g,[[(x+5.5*np.cos(t),374+5.5*np.sin(t)) for t in np.linspace(0,2*np.pi,24)]],np.ones_like(g),2.4)
cv2.imwrite('v1.png',g)
cv2.imwrite('v2.png',cv2.imread('v2o.png',0))
