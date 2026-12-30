"""zoom.py out k,x0,y0,x1,y1 ... : original beside trace"""
import cv2,sys,json,numpy as np
sys.path.insert(0,'/home/claude/games/tools/through-the-ages'); import trace as T
R={}
def ren(k):
    if k not in R:
        r=np.full((4096,6144,3),255,np.uint8)
        for t,q in json.load(open(k+'.json'))['lines']:
            for p in q: cv2.polylines(r,[np.int32([((x-T.X0)/T.K*4,(y-T.Y0)/T.K*4) for x,y in p])],False,(0,0,0),5,cv2.LINE_AA)
        R[k]=r
    return R[k]
S=440;o=[]
for a in sys.argv[2:]:
    k,*b=a.split(','); a0,b0,a1,b1=map(int,b); w=max(a1-a0,b1-b0); a0=min(a0,1536-w); b0=min(b0,1024-w); s=S/w
    A=cv2.resize(cv2.imread(k+'o.png')[b0:b0+w,a0:a0+w],(S,S),interpolation=cv2.INTER_CUBIC); B=cv2.resize(ren(k)[b0*4:(b0+w)*4,a0*4:(a0+w)*4],(S,S),interpolation=cv2.INTER_AREA)
    st=5 if w<50 else 10 if w<120 else 20
    for v in range(a0,a0+w):
        if v%st==0: q=int((v-a0+.5)*s); cv2.line(A,(q,0),(q,7),(0,0,255),2); cv2.putText(A,str(v),(q+2,18),0,.36,(0,0,255),1)
    for v in range(b0,b0+w):
        if v%st==0: q=int((v-b0+.5)*s); cv2.line(A,(0,q),(7,q),(0,0,255),2); cv2.putText(A,str(v),(8,q+3),0,.36,(0,0,255),1)
    cv2.putText(A,k,(S-45,S-8),0,.7,(0,130,0),2); o.append(cv2.copyMakeBorder(np.hstack([A,B]),2,2,2,2,0,value=(0,130,0)))
while len(o)%2: o.append(np.full_like(o[0],255))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
