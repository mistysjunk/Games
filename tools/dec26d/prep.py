"""Dec 26 fourth batch. Reads w1o.png.. writes w1.png.."""
import cv2,numpy as np
exec(open('/home/claude/games/tools/dec26/prep.py').read().split('# t1\n')[0])
g=cv2.imread('w1o.png',0); white(g,(913,742,937,765)); cv2.imwrite('w1.png',g)
g=cv2.imread('w2o.png',0); white(g,(296,354,315,377)); cv2.imwrite('w2.png',g)
g=cv2.imread('w3o.png',0)
for b in [(308,312,367,364),(1136,518,1180,563),(696,773,738,820)]: outline(g,b,5,2)
for b in [(296,368,335,410),(350,445,386,496),(396,400,441,473),(1120,676,1202,731),(778,845,858,903),(750,272,790,312)]: outline(g,b,3.2,1.8)
cv2.imwrite('w3.png',g)
