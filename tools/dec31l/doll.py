import cv2,json,sys,numpy as np
from scipy.interpolate import splprep,splev
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/home/claude/games/tools/through-the-ages'); import trace as T
g=cv2.imread('q3o.png',0); g[g>200]=255
P=lambda t:[tuple(map(float,q.split(','))) for q in t.split()]
def sp(p,n=80):
    p=np.array(p,float)
    if len(p)==2: return np.linspace(p[0],p[1],n)
    tk,_=splprep(p.T,s=0,k=min(3,len(p)-1)); return np.array(splev(np.linspace(0,1,n),tk)).T
def ln(t,w=6): cv2.polylines(g,[np.int32(sp(P(t) if isinstance(t,str) else t)*16)],False,0,w,cv2.LINE_AA,4)
def er(t): cv2.fillPoly(g,[np.int32(P(t) if isinstance(t,str) else t)],255)
KK=[]
def ci(x,y,r): return [(x+r*np.cos(a),y+r*np.sin(a)) for a in np.linspace(0,2*np.pi,60)]
def pearl(x,y,r):
    cv2.circle(g,(int(x),int(y)),int(r+4),255,-1); KK.append(ci(x,y,r))
def daisy(x,y,R,w=4):
    t=np.linspace(0,2*np.pi,121); r=R*(.5+.5*np.abs(np.sin(2.5*t+.3))**.6); q=np.c_[x+r*np.cos(t),y+r*np.sin(t)]
    cv2.fillPoly(g,[np.int32(np.array((x,y))+(q-(x,y))*(1+4/R))],255); KK.append(q.tolist()); KK.append(ci(x,y,R*.27))
# --- take away the old head, hair, glasses, swimsuit, thighs and knees
er('355,0 650,0 650,215 606,220 588,205 505,205 470,222 440,240 402,243 360,215')
er('436,236 478,232 503,226 503,243 470,250 452,262 436,252')
er('470,222 512,205 512,225 498,226')
er('440,262 470,243 520,248 540,262 600,240 640,248 660,300 660,330 604,342 600,380 630,430 636,470 655,520 672,600 672,692 440,692 440,560 462,470 468,415 520,385 486,345 432,334 436,290')
er('444,560 470,500 470,700 440,700')
# shoulders and neckline
ln('588,236 603,243 618,252')
# right arm lines below the sleeve, left arm lines below the sleeve (kept from the picture under the hem)
ln('441,332 436,352 435,372'); ln('483,340 474,358 466,376')
ln('648,332 651,352 652,374'); ln('613,340 617,358')
# bodice
ln('486,336 497,356 510,374 519,388'); ln('607,337 605,355 602,372 601,386')
ln('492,262 506,281 528,292 553,296 578,291 598,278 610,258')
# scalloped lace under the neckline
sc=sp(P('489,272 504,293 527,305 553,309 580,304 601,290 613,268'),9)
for a,b in zip(sc,sc[1:]):
    m=(a+b)/2; n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.hypot(*n); ln([tuple(a),tuple(m+n*9),tuple(b)],4)
ln('527,322 526,345 531,370',3); ln('581,320 583,345 580,370',3)
for y in (330,349,368): KK.append(ci(555,y,4.5))
# puff sleeves
er('492,252 470,248 440,262 424,290 424,320 436,336 484,342 494,318 498,285')
ln('493,260 475,250 450,257 430,278 422,302 427,322 438,331'); ln('493,260 499,285 496,312 486,337')
ln('436,331 451,339 469,342 487,338'); ln('438,322 455,330 474,332 489,328',4)
ln('470,266 456,284 449,306',3); ln('481,272 474,292 470,312',3)
er('610,250 632,248 656,264 668,292 666,320 654,334 612,342 604,318 603,285')
ln('611,256 630,250 652,262 666,284 669,306 663,323 653,332'); ln('611,256 603,282 603,310 609,337')
ln('608,338 624,342 640,339 655,331'); ln('607,328 624,332 640,329 654,321',4)
ln('631,268 640,286 643,306',3); ln('621,274 623,292 624,312',3)
# skirt
S='519,403 498,432 478,470 463,515 451,565 441,615 436,655'; R='602,402 616,435 630,475 641,520 650,565 657,610 661,650'
ln(S); ln(R)
top=sp(P('441,617 480,634 528,642 575,641 620,631 657,612'),9); hem=sp(P('436,657 472,676 520,687 572,687 622,675 661,652'),9)
def sca(Q,h,w):
    for a,b in zip(Q,Q[1:]):
        m=(a+b)/2; ln([tuple(a),tuple(m+(0,h)),tuple(b)],w)
sca(top,11,5); sca(hem,14,6)
for i,(a,b) in enumerate(zip(top,hem)):
    if 0<i<8: ln([tuple(a+(0,3)),tuple((a+b)/2+((i-4)*.6,6)),tuple(b)],3)
for t in ('530,410 512,470 499,535 490,595','546,412 538,480 533,550 530,612','580,412 590,480 597,550 602,610','592,410 611,470 625,530 634,590'): ln(t,3)
# sash and front bow
ln('519,388 545,393 575,392 601,386'); ln('519,403 545,408 575,407 602,402')
er('553,399 530,378 500,376 494,398 502,418 530,418 553,404 545,440 530,478 548,472 558,484 562,440 566,484 578,470 594,476 582,440 570,404 592,418 608,416 616,396 612,376 594,378 570,398')
ln('553,395 532,379 509,374 495,385 494,403 503,418 528,417 553,406'); ln('571,395 588,379 604,375 615,385 616,402 608,417 592,417 571,406')
ln('553,400 538,398 522,400',3); ln('571,400 582,398 594,399',3)
KK.append(sp(P('556,410 548,440 531,476')).tolist()); KK.append(sp(P('531,476 548,470')).tolist()); KK.append(sp(P('548,470 560,484')).tolist()); KK.append(sp(P('560,484 565,450 563,411')).tolist())
KK.append(sp(P('563,411 568,450 580,480')).tolist()); KK.append(sp(P('580,480 588,468')).tolist()); KK.append(sp(P('588,468 606,470')).tolist()); KK.append(sp(P('606,470 588,440 569,410')).tolist())
cv2.ellipse(g,(562,400),(11,12),0,0,360,255,-1); cv2.ellipse(g,(562,400),(11,12),0,0,360,0,5,cv2.LINE_AA)
for x,y,r in ((481,560,14),(513,590,13),(563,545,16),(580,597,13),(622,565,13),(505,500,12),(619,500,11)): daisy(x,y,r,3)
# pearls from the necklace to the fairy's hands
er('430,205 512,205 512,214 592,205 592,246 540,256 500,248 494,252 470,247 452,258 440,246 444,240')
er('422,234 447,234 447,247 424,247'); ln('522,179 523,200 519,222'); ln('566,193 565,205 568,222')
for x,y in ((510,221),(521,233),(536,240),(552,242),(567,238),(578,226),(495,232),(479,238),(463,244),(448,249),(433,254.5)): pearl(x,y,7.6)
# --- wardrobe door: name and logo gone, new lettering and a daisy
er('752,146 850,146 880,215 870,266 752,266'); er('724,232 936,232 936,330 838,358 800,392 748,428 724,428')
er('800,364 892,364 892,488 800,488'); ln('938,226 930,338',5); ln('727,228 712.5,432',5)
f=ImageFont.truetype('lob.ttf',66); im=Image.new('L',(420,200),0); d=ImageDraw.Draw(im); d.text((210,62),'Dress',255,f,anchor='mm'); d.text((222,130),'Up',255,f,anchor='mm')
a=np.array(im); M=np.float32([[.98,.0,0],[-.27,1,0]]); c=M[:,:2]@np.array([210,95]); M[:,2]=np.array([832,318])-c+np.float32([0,16])
z=cv2.warpAffine(a,M,(1536,1024)); g=np.minimum(g,255-z)
daisy(800,206,34,5)
cv2.imwrite('q3b.png',g)
# --- the face and hair, from Misty's own Avon party picture
s=.78; ox,oy=-100.5,-58; K=[]
poly=np.int32([(686,90),(900,60),(945,170),(945,232),(925,250),(893,238),(893,262),(889,285),(872,316),(850,324),(792,318),(790,296),(772,303),(745,302),(715,302),(686,290)])
for t,L in json.load(open('/home/claude/games/tools/dec31f/q3.json'))['lines']:
    for p in L:
        q=sp0=np.array([((x-T.X0)/T.K,(y-T.Y0)/T.K) for x,y in p]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; n=max(2,int(d[-1]))
        q=np.c_[np.interp(np.linspace(0,d[-1],n),d,q[:,0]),np.interp(np.linspace(0,d[-1],n),d,q[:,1])]
        ins=[cv2.pointPolygonTest(poly,(float(a),float(b)),False)>=0 for a,b in q]; run=[]
        for v,i in list(zip(q,ins))+[(None,False)]:
            if i: run.append((float(v[0]*s+ox),float(v[1]*s+oy)))
            else:
                if len(run)>3: K.append(run)
                run=[]
DROP={15,16,17,31,32,33,43,44,45,46,47,48,49,50,51,52,53,54,56,59}
K=[k for i,k in enumerate(K) if i not in DROP]
K+=[sp(P(t)).tolist() for t in ('582,185 591,172 598,152 601,130','455,166 464,175 479,177 494,171','518,170 520,175')]
def cutc(K,x,y,r):
    o=[]
    for k in K:
        run=[]
        for p in k+[None]:
            if p is not None and np.hypot(p[0]-x,p[1]-y)>r: run.append(p)
            else:
                if len(run)>3:o.append(run)
                run=[]
    return o
K=cutc(K,506,165,10.5)+[ci(506,165,9.5)]
fx,fy,R=459,66,19; K=cutc(K,fx,fy,R+1); t=np.linspace(0,2*np.pi,121); q=R*(.5+.5*np.abs(np.sin(2.5*t+.3))**.6); K+=[np.c_[fx+q*np.cos(t),fy+q*np.sin(t)].tolist(),ci(fx,fy,5)]
K+=[sp(P('567,40 577,46 585,55 588,62')).tolist()]+KK
K+=[ci(445,387,4),ci(638,390,4)]
json.dump(K,open('head.json','w'))
v=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
for i,r in enumerate(K): cv2.polylines(v,[np.int32(np.array(r)*16)],False,(0,0,0),3,cv2.LINE_AA,4)
cv2.imwrite('mock.png',v[0:760,300:1000])
z=cv2.resize(v[0:280,400:700],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
for i,r in enumerate(K): cv2.putText(z,str(i),(int((r[len(r)//2][0]-400)*4),int(r[len(r)//2][1]*4)),0,.5,(0,0,255),1)
cv2.imwrite('hz.png',z)

cv2.imwrite('q3.png',g); cv2.imwrite('q3o.png.new.png',v)
