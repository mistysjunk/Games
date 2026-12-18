import json,math,copy
from base import H; from heads import D
def add(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def up(a,b,h):   # middle of a-b pushed h toward the top of the picture side
    m=add(a,b,.5); dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy); nx,ny=-dy/n,dx/n
    if ny>0: nx,ny=-nx,-ny
    return (m[0]+nx*h,m[1]+ny*h)
def circ(x,y,r,ry=None): ry=ry or r; return [(x+r*math.cos(t*math.pi/8),y+ry*math.sin(t*math.pi/8)) for t in range(17)]
def arc(a,b,h): # smooth lid from a to b, pushed up by h
    n=up(a,b,1); m=add(a,b,.5); ux,uy=n[0]-m[0],n[1]-m[1]
    return [(a[0]+(b[0]-a[0])*t+ux*h*math.sin(math.pi*t)**.8,a[1]+(b[1]-a[1])*t+uy*h*math.sin(math.pi*t)**.8) for t in [j/8 for j in range(9)]]
def eye(o,i,p):
    w=math.dist(o,i); L=[]
    if p is not None and w<10:
        m=add(o,i,.6); L+=[arc(i,o,w*.34)+[add(i,o,1.2)],[(m[0],m[1]-w*.2),(m[0],m[1]+w*.12)]]
    elif p is None:
        t=up(o,i,w*.3); L.append(arc(o,i,w*.3))
        for f,l in ((.12,.2),):      # two lashes hanging from the lid, outer side
            q=add(o,t,f*1.6); d=(o[0]-i[0],o[1]-i[1]); L.append([q,(q[0]+d[0]/w*w*l*.7,q[1]+d[1]/w*w*l*.7+w*l*.75)])
    else:
        fl=add(i,o,1.22); fl=(fl[0],fl[1]-w*.1)
        L+= [arc(i,o,w*.34)+[fl],arc(i,o,-w*.2),circ(*p,max(1.5,w*.17))]
    return L
def mouth(a,t,d):
    low=up(a,d,-math.dist(a,d)*.2); tm=up(a,t,-math.dist(a,t)*.1); m=add(t,d,.42); m=add(m,a,.06)
    tt=up(a,m,-math.dist(a,m)*.1)
    s=1 if d[0]>a[0] else -1; side=add(t,d,.55); side=(side[0]+s*1.2,side[1])
    return [[a,tm,t],[t,side,d],[d,low,a],[a,tt,m]]
def wipebox(b): a,c,d,e=b; return [(a,c),(d,c),(d,e),(a,e)]
C={}
for k in D:
    c=dict(src=k+'.png',faces=[],hair=[],fill=[],skw=[],st=[],flowers=[],slit=0,hairmin=9)
    for h,(hb,fb) in zip(D[k],H[k]):
        hb=list(hb)
        pass
        c['hair'].append(hb); c['flowers'].append([fb[0]-6,fb[1]-6,fb[2]+4,fb[3]+4]); c['fill']+=h.get('fill',[]); c['skw']+=h.get('white',[]); c['st']+=h.get('st',[])
        for x,y,r in h.get('ring',[]):
            c['skw'].append(circ(x,y,r+3 if r>4 else r+1.6)); c['st'].append(circ(x,y,r))
            if r>4: c['st'].append(circ(x,y,r*.55))
        for x,y,R in h.get('flower6',[]):
            c['st'].append(circ(x,y,2.4)); c['skw'].append(circ(x,y,R+1))
            for j in range(6): t=j*math.pi/3+.5; c['st'].append(circ(x+8*math.cos(t),y+8*math.sin(t),3.9))
        for x,y,R in h.get('flower',[]):
            c['st'].append([(x+R*(.62+.38*abs(math.sin(2.5*t)))*math.cos(t),y+R*(.62+.38*abs(math.sin(2.5*t)))*math.sin(t)) for t in [i*2*math.pi/50 for i in range(51)]]); c['st'].append(circ(x,y,1.8))
        for o,i,p in h.get('eye',[]):
            w=math.dist(o,i); m=add(o,i,.45); c['skw'].append(circ(m[0],m[1],w*.72,w*.52)); c['st']+=eye(o,i,p)
        if 'mouth' in h:
            a,t,d=h['mouth']; g=add(add(t,d,.5),a,.48); c['skw'].append([(g[0]+(q[0]-g[0])*1.28+e,g[1]+(q[1]-g[1])*1.42+f) for q,e,f in ((a,0,-1),(t,0,-1),(add(t,d,.5),0,0),(d,0,2),(up(a,d,-5),0,0),(a,0,1))]); c['st']+=mouth(a,t,d)
        if 'oh' in h: x,y,a,b=h['oh']; c['skw'].append(circ(x,y,a+2,b+2.5)); c['st']+=[circ(x,y,a,b)]
        if 'far' in h:
            b,e,l=h['far']; c['skw'].append(wipebox(b)); c['st']+=[e] if e else []
            if l:
                n=min(range(len(l)),key=lambda j:min(math.dist(l[j],q) for q in e)) if e else 1
                inn,out=(l[0],l[-1]) if 1 else 0; cn=min(((x1+(x2-x1)*u/9,y1+(y2-y1)*u/9) for (x1,y1),(x2,y2) in zip(e,e[1:]) for u in range(10)),key=lambda q:math.dist(q,l[len(l)//2]))
                a,b=(inn,out) if k+str(0) and (math.dist(inn,g)<math.dist(out,g) if 'mouth' in h else True) else (out,inn)
                c['st']+=[arc((a[0],a[1]+1.5),cn,math.dist(a,cn)*.3),[cn,b]]
    C[k]=c
def W(k,*cs):
    for x,y,r in cs: C[k]['skw'].append(circ(x,y,r))

p=C['q1']['st']; w=C['q1']['skw']
for x,y in ((382,830),(510,830),(654,829),(802,828)): w.append(circ(x,y,25)); p+=[circ(x,y,20),circ(x,y,10)]
w.append(circ(809,724,20)); p+=[circ(809,724,12),[(809,704),(812,721),(829,724),(812,727),(809,744),(806,727),(789,724),(806,721),(809,704)][:0] or [(809,704),(809,744)],[(789,724),(829,724)],[(802,717),(816,731)],[(816,717),(802,731)]]
for x,y in ((1432,402),(1470,392),(1445,440),(1492,432),(1472,465),(1500,478),(1438,498),(1478,512),(1502,540),(1440,560),(1476,570),(1452,610),(1488,612)): p.append(circ(x,y,4))
C['q5']['skw'].append(circ(346,420,15)); C['q5']['st']+=[[(331,411),(341,409),(352,414),(360,431)],[(334,418),(344,429),(358,428)],circ(348,421,5)]
def F(k,w,*st):
    C[k]['skw']+=[circ(*q) for q in w]; C[k]['st']+=list(st)
C['q1']['skw']+=[[(809,616),(821,619),(823,630),(822,643),(812,643)]]; C['q1']['st']+=[[(822,620),(821,631),(820,641),(823,648)],[(821,621),(814,626),(813,634),(816,640),(820,641)]]
F('q2',[(352,342,8),(553,592,8),(1152,147,6)],[(342,336),(352,341),(363,341)],[(544,586),(553,589),(562,587)])
F('q3',[(723,469,7),(1133,424,6),(1130,380,4)],[(721,463),(726,468),(723,475)])
F('q4',[(1032,263,6),(1115,647,9),(1148,641,8)],[(1025,260),(1033,262),(1041,259)],[(1117,641),(1118,656)],[(1150,631),(1145,641),(1149,651)],[(782,545),(840,429)])
C['q4']['skw'].append([(789,447),(804,447),(804,540),(789,538)]); C['q4']['st'].append([(780,470),(788,462),(806,449)])
F('q5',[(1356,549,10)],[(1349,545),(1357,548),(1370,548)])
F('q4',[(1106,640,5),(1124,642,6)],[(1100,633),(1103,639),(1112,642),(1126,641),(1138,637)])
json.dump(C,open('cfg.json','w'))
