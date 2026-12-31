def pts(t): return [tuple(map(float,q.split(','))) for q in t.split()]
# every solid black area is found by itself: hair in the hair boxes (shine kept), lettering, clock hands, notes, tyres
import cv2
def auto(k,r=4,hair=(),only=(),mn=60):
    g=cv2.imread(k+'.png',0); m=(g<120).astype(np.uint8); K=lambda q:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,)*2)
    A=np.zeros_like(m)
    for i,(h,f) in enumerate(H[k]): A[h[1]-4:h[3]+4,h[0]-4:h[2]+4]=1
    B=[]
    for i in hair:
        h,f=H[k][i]; w=np.zeros_like(m); w[h[1]-3:h[3]+3,h[0]-3:h[2]+3]=1; z=m&w
        o=cv2.morphologyEx(z,cv2.MORPH_OPEN,K(3)); o=cv2.morphologyEx(cv2.copyMakeBorder(o,9,9,9,9,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,K(5))[9:-9,9:-9]
        n,l,st,_=cv2.connectedComponentsWithStats(o); j=max(range(1,n),key=lambda q:st[q,4]); s=max(st[j,4]*.12,40)
        for j in range(1,n):
            if st[j,4]>=s: c=cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0][0][:,0]; B.append([c.astype(float).tolist(),22,4])
    o=cv2.morphologyEx(m*(1-A),cv2.MORPH_OPEN,K(r)); o=cv2.dilate(o,K(4)); n,l,st,_=cv2.connectedComponentsWithStats(o)
    for j in range(1,n):
        x,y,w,h,a=st[j]
        if a<mn or not any(p<x+w/2<c and q<y+h/2<d for p,q,c,d in only): continue
        c=cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0][0][:,0]; B.append([c.astype(float).tolist(),8,2])
    C[k]['bhs']=B
L1=[(290,90,690,400),(960,190,1085,605),(1205,190,1510,425),(1320,685,1405,765)]; L2=[(845,85,1415,625)]; L3=[(950,50,1430,245)]; L4=[(862,14,1340,176),(1060,280,1210,400)]; L6=[(370,715,750,910),(590,475,700,520)]; L7=[(78,178,462,372)]
auto('q1',4,(0,1,3),[(0,0,1,1)]); auto('q2',4,(1,3),[(0,0,1,1)]); auto('q3',7,(1,4),[(0,60,950,870)]); auto('q4',4,(2,3,4),L4[1:]); auto('q5',4,(0,1,2,4,6)); auto('q6',4,(0,),L6[1:]); auto('q7',4,(0,),[(0,0,1,1)])
for k,b in (('q1',L1[:3]),('q2',L2),('q3',L3),('q4',L4[:1]),('q6',L6[:1]),('q7',L7)): C[k]['solid']=[list(x) for x in b]
E('q4',*[pts(t) for t in ('637,906 628,893 617,881 618,876 624,877 632,888 641,905','650,899 644,878 640,868 643,862 650,862 654,872 658,898','667,898 668,872 668,862 675,858 681,863 682,872 678,898','689,899 695,885 698,871 704,866 710,871 708,880 700,896 697,908 699,916 706,918 713,914 722,904 733,899 741,901 740,908 728,915 720,925 712,937 698,946 680,951 660,950 645,948 634,938 630,928','809,893 800,895 785,886 770,879 763,881 764,887 780,895 795,902 806,914 822,923 842,925 860,922 872,914 875,906 870,898','808,890 795,873 780,858 780,852 787,852 797,862 812,882','820,878 810,860 802,848 806,843 812,845 820,858 829,878','837,878 833,860 832,848 838,844 844,848 846,862 849,879','863,880 862,870 868,864 873,870 871,878')])
C['q5'].update(th=110,minlen=16,speck=18)
for x,y in ((15,996),(82,999),(156,1003),(236,1006),(331,1009),(441,1011),(551,1013),(664,1014),(774,1014),(884,1013),(989,1012),(1088,1010),(1169,1008),(1252,1005),(1333,1002),(1407,999),(1476,996),(1530,994)): W('q5',circ(x,y,25)); E('q5',circ(x,y,22))
for k,v in (('q5',(0,1,2,3,4,5,6,7)),('q1',(1,3)),('q4',(2,3))): C[k]['flowers']=[list(H[k][i][0]) for i in v]
C['q4']['sol']=.12; C['q7']['sol']=.15
