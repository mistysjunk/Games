"""Sharper tracer (Dec 14): same as trace.py but works on a 3x enlarged picture and keeps finer detail inside face boxes.
Usage: python3 trace2.py in.png out.json "x0,y0,x1,y1;..." (face boxes in picture pixels)"""
import sys, json, cv2, numpy as np
sys.path.insert(0,'/home/claude/games/tools/through-the-ages')
import trace as T
from skimage.morphology import skeletonize, remove_small_objects
from sklearn.cluster import KMeans
U=3
def main(src,dst,boxes):
    g=cv2.imread(src,0); H,W=g.shape
    big=cv2.resize(g,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
    th=np.full(big.shape,140,np.uint8)
    for x0,y0,x1,y1 in boxes: th[y0*U:y1*U,x0*U:x1*U]=165
    ink=remove_small_objects(big<th,max_size=40)
    def pieces_of(ink):
        ps=T.join_pieces([[(x,y) for y,x in p] for p in T.trace_skeleton(skeletonize(ink))])
        out=[]
        for p in ps:
            mx=np.mean([a for a,_ in p])/U; my=np.mean([b for _,b in p])/U
            face=any(a<=mx<=c and b<=my<=d for a,b,c,d in boxes)
            if T.plen(p)<(5 if face else 13): continue
            q=T.rdp(p,(1.0 if face else 2.25))
            q=[[round(T.X0+x/U*T.K,2),round(T.Y0+y/U*T.K,2)] for x,y in q]
            if len(q)>1: out.append(q)
        return out
    pieces=pieces_of(ink)
    L=np.array([T.plen(p) for p in pieces]); mids=np.array([np.mean(np.array(p),axis=0) for p in pieces])
    km=KMeans(n_clusters=133,n_init=4,random_state=1).fit(mids,sample_weight=np.sqrt(L)+.5)
    gs=[[i for i,c in enumerate(km.labels_) if c==k] for k in range(133)]; gs=[x for x in gs if x]
    avg=[sum(L[i] for i in x)/len(x) for x in gs]; cut=np.percentile(avg,65)
    fb=[(T.X0+a*T.K,T.Y0+b*T.K,T.X0+c*T.K,T.Y0+d*T.K) for a,b,c,d in boxes]
    lines=[]
    for x,a in zip(gs,avg):
        ps=T.nn_order([pieces[i] for i in sorted(x,key=lambda i:-L[i])])
        m=np.mean([q for p in ps for q in p],axis=0)
        thin=1 if a<=cut or any(b[0]<=m[0]<=b[2] and b[1]<=m[1]<=b[3] for b in fb) else 0
        lines.append([thin,ps])
    json.dump({"lines":lines},open(dst,"w")); print(src,len(pieces),sum(map(len,pieces)),len(lines))
main(sys.argv[1],sys.argv[2],[tuple(map(int,b.split(','))) for b in sys.argv[3].split(';')])
