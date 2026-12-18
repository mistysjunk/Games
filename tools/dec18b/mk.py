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
        if k=='p4' and hb[0]==178: hb[2]=254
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
W('p1',(1103,180,4),(1145,183,4),(1162,187,5),(1291,845,6),(202,559,6),(186,602,5)); W('p3',(986,36,6)); W('p6',(718,178,5)); W('p5',(1291,759,6),(842,831,7))
C['p1']['st']+=[[(1288,848),(1288,841),(1295,840),(1295,848)]]; C['p5']['st']+=[[(839,827),(845,826),(845,834)]]; C['p4']['st']+=[[(1091,722),(1096,720),(1097,727),(1092,728)]]
C['p4']['skw']+=[[(1088,716),(1100,718),(1106,745),(1096,748),(1092,730)]]; C['p6']['skw']+=[[(716,228),(730,234),(734,243),(724,242)]]; C['p3']['skw']+=[[(232,636),(246,642),(248,652),(236,652)]]
C['p1']['flowers']+=[[886,722,990,842],[1018,910,1092,950]]; C['p1']['speck']=24; C['p1']['minlen']=14
# telephone dial: the picture has no 9, so all ten finger holes are laid out again
G={'1':[[(.3,.3),(.55,0)],[(.55,0),(.55,1.5)]],'2':[[(.05,.35),(.25,.03),(.7,.03),(.92,.35),(.75,.75),(.05,1.5)],[(.05,1.5),(.95,1.5)]],'3':[[(.08,.2),(.45,0),(.85,.3),(.7,.62),(.4,.7)],[(.4,.7),(.85,.85),(.9,1.25),(.5,1.5),(.05,1.3)]],
 '4':[[(.7,1.5),(.7,0)],[(.7,0),(0,1.)],[(0,1.),(1,1.)]],'5':[[(.85,0),(.2,0)],[(.2,0),(.12,.65)],[(.12,.65),(.5,.55),(.9,.8),(.85,1.3),(.45,1.5),(.05,1.3)]],'6':[[(.8,.1),(.4,.25),(.1,.8),(.15,1.3),(.5,1.5),(.88,1.25),(.85,.85),(.5,.68),(.12,.95)]],
 '7':[[(.05,0),(.95,0)],[(.95,0),(.35,1.5)]],'8':[[(.5,.68),(.12,.4),(.2,.1),(.5,0),(.8,.1),(.88,.4),(.5,.68)],[(.5,.68),(.05,1.0),(.15,1.38),(.5,1.5),(.85,1.38),(.95,1.0),(.5,.68)]],'0':[[(.5+.45*math.sin(t*math.pi/8),.75-.75*math.cos(t*math.pi/8)) for t in range(17)]]}
G['9']=[[(1-x,1.5-y) for x,y in G['6'][0]]]
p=C['p3']
for x,y in [(778,481),(699,461),(620,479),(562,528),(540,599),(569,668),(629,720),(719,736),(809,702)]: p['skw'].append(circ(x,y,42))
for j,n in enumerate('1234567890'):
    t=math.radians(-60-28*j); x,y=700+160*math.cos(t),598+138*math.sin(t); p['st'].append(circ(x,y,31)); s=20
    p['st']+=[[(x+(a-.5)*s,y+(b-.75)*s) for a,b in q] for q in G[n]]
C['p6']['st']+=[circ(x,y,2.8) for x,y in [(727,423),(748,420),(729,447),(750,446),(779,421),(799,421),(778,446),(800,447)]]
json.dump(C,open('cfg.json','w'))
