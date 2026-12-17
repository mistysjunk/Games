import cv2,sys,numpy as np
B={'j1':[(260,460,400,600),(1040,125,1180,265)],'j2':[(140,115,290,265),(1075,35,1265,225)],'j3':[(455,345,615,505),(1030,250,1260,480)],'j4':[(460,520,650,710),(850,530,1040,720)],'j5':[(640,160,830,350),(1010,320,1170,480)]}
suf=sys.argv[1] if len(sys.argv)>1 else ''
for k,bs in B.items():
    g=cv2.imread(k+suf+'.png'); o=[]
    for a,b,c,d in bs:
        s=900/(c-a); z=cv2.resize(g[b:d,a:c],(900,900),interpolation=cv2.INTER_CUBIC)
        for v in range((a+19)//20*20,c,20): x=int((v-a)*s); cv2.line(z,(x,0),(x,8 if v%100 else 900),(0,0,255),1); cv2.putText(z,str(v),(x+2,18),0,.42,(0,0,255),1)
        for v in range((b+19)//20*20,d,20): y=int((v-b)*s); cv2.line(z,(0,y),(8,y),(0,0,255),1); cv2.putText(z,str(v),(2,y-2),0,.42,(0,0,255),1)
        o.append(z)
    cv2.imwrite('crop_'+k+suf+'.png',np.hstack(o))
