"""python3 maci.py in.html out.html : adds the "Maci" chapter (extra-easy 3-line copies of the Fairies chapter) to Rainbow Ribbons.
Reads the 5-line fairies already in the game, regroups their visible pieces into 3 lines from left to right, and adds the "easy" way of playing."""
import re,json,math,sys
s=open(sys.argv[1]).read(); assert '"Maci"' not in s
N=3; dist=math.dist
def plen(p): return sum(dist(p[i-1],p[i]) for i in range(1,len(p)))
def pieces(a):
    out=[]
    for st in a["strokes"]:
        p=st["pts"]; h=st.get("hide") or []; run=[p[0]]; L=0
        for i in range(1,len(p)):
            d=dist(p[i-1],p[i]); m=L+d/2; L+=d
            if any(x<=m<=y for x,y in h):
                if len(run)>1: out.append(run)
                run=[p[i]]
            else: run.append(p[i])
        if len(run)>1: out.append(run)
    return out
def comps(ps,gap=.25):   # total length of everything each piece is joined to
    par=list(range(len(ps)))
    def f(i):
        while par[i]!=i: i=par[i]
        return i
    for i,a in enumerate(ps):
        for j in range(i):
            if any(dist(e,q)<gap for e in (a[0],a[-1]) for q in ps[j]) or any(dist(e,q)<gap for e in (ps[j][0],ps[j][-1]) for q in a): par[f(i)]=f(j)
    t={}
    for i,p in enumerate(ps): t[f(i)]=t.get(f(i),0)+plen(p)
    return [t[f(i)] for i in range(len(ps))]
def three(a,minlen):
    ps=pieces(a)
    if minlen: c=comps(ps); ps=[p for p,l in zip(ps,c) if l>=minlen]
    ps.sort(key=lambda p:sum(q[0] for q in p)/len(p)); tot=sum(map(plen,ps)); g=[[] for _ in range(N)]; acc=0
    for p in ps: g[min(N-1,int((acc+plen(p)/2)/tot*N))].append(p); acc+=plen(p)
    res=[]
    for grp in g:
        left=grp[:]; cur=left.pop(0); pts=cur[:]; L=plen(cur); hide=[]
        while left:
            e=pts[-1]; d,i,r=min((dist(e,p[-1] if r else p[0]),i,r) for i,p in enumerate(left) for r in (0,1))
            p=left.pop(i); p=p[::-1] if r else p
            if d>1e-6: hide.append([round(L,4),round(L+d,4)])
            L+=d+plen(p); pts+=p
        res.append({"pts":pts,"hide":hide,"mode":"hide"})
    return {"strokes":res}
# (The Giant Jewelled Lipstick is left out: far too much small detail for an easy chapter)
# new id, copy of, name, art name, picture color, k, small bits left out under this length, thinner lines
LIST=[("mc-record","RRF_RECORD","The Record Player Dance","V",27,0,0),
("mc-lipstick-fairy","RRF_LIPSTICK_SIMPLE","The Little Lipstick Fairy","R",28,0,0),
("mc-bowperfume","RRF_BOWPERFUME","The Bow Perfume Fairy","B",29,0,0),
("mc-dandelion","RRF_DANDELION","The Dandelion Wish Fairies","G",30,0,0),
("mc-showgirl","RRF_SHOWGIRL","The Showgirl Diamond Fairies","P",31,0,0),
("mc-peapod","RRF_PEAPOD","The Sweet Pea Pod Fairies","L",32,0,0),
("mc-daydream","RRF_DAYDREAM","The Daydreaming Flower Fairy","P",33,0,1)]
arts="";items=[]
for id,src,name,hue,k,ml,slim in LIST:
    a=json.JSONDecoder().raw_decode(s,s.index('RH.art.'+src+' = ')+len('RH.art.'+src+' = '))[0]; b=three(a,ml)
    if slim: b["slim"]=True
    print(name,[round(plen(x["pts"])) for x in b["strokes"]])
    arts+="RH.art.MC_%s = %s;\n"%(src[4:],json.dumps(b,separators=(",",":")))
    items.append('    { id: "%s", name: "%s", hue: "%s", art: RH.art.MC_%s, k: %d, easy: true }'%(id,name,hue,src[4:],k))
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("<script>/* rr-chapters.js */","<script>/* maci-1.js */\n/* Rainbow Ribbons — Maci chapter (Dec 23): extra-easy 3-line COPIES of the Fairies drawings. The 5-line ones stay unchanged. */\n"+arts+"</script>\n<script>/* rr-chapters.js */")
i=s.index("RH.CHAPTERS = ["); j=s.index("\n  ]}\n];",i)
s=s[:j]+'\n  ]},\n  { name: "Maci", items: [   /* Dec 23: extra easy. "easy: true" = 3 lines, each starts a short swipe away and clicks in by itself */\n'+",\n".join(items)+s[j:]
rep("RH.VERSION = 6;","RH.VERSION = 7;")
rep("wisp: !!d.art.wisp, chapter: ci","wisp: !!d.art.wisp, easy: !!d.easy, chapter: ci")
rep("        // the real stretch starts one and a half",
"""        if (LEVELS[li].easy) { // Maci chapter: the right spot is only half a screen to one screen of swiping away, at one steady speed
          var far = m.len + 12 + r() * 30, te = trailFrom(pts, r, 2.5 * far + r() * 80 - m.len), scr = 0.5 + r() * 0.5;
          return { pts: pts, t0: 0, trail: te, len: m.len, snap: null, hide: LEVELS[li].hides[si], loopW: te.L * scr / far, start: (r() < 0.5 ? -1 : 1) * far / te.L };
        }
        // the real stretch starts one and a half""")
rep("return !!LEVELS[level].flow; }","return !!LEVELS[level].flow && !LEVELS[level].easy; }")
rep("  function snapAll() {","  function reach(i, n) { return LEVELS[level].easy ? 0.05 / strokes[i].loopW : px(n, i); } // how near counts as right: extra wide in the Maci chapter\n  function snapAll() {")
rep("cur.forEach(function (pts, i) { var h","cur.forEach(function (pts, i) { if (LEVELS[level].easy && placed(i)) return; var h")
rep("Math.abs(d) < px(8, sel) ?","Math.abs(d) < reach(sel, 8) ?")
rep("if (Math.abs(d) < 1e-7 || Math.abs(d) >= tol) return;","if ((Math.abs(d) < 1e-7 && !LEVELS[level].easy) || Math.abs(d) >= tol) return;   // Maci: move on to the next line even when the catch already set this one exactly")
rep("settle(sel, px(16, sel))","settle(sel, reach(sel, 16))")
rep('    stage.classList.toggle("wisp",','    stage.classList.toggle("easy", !!LEVELS[level].easy);\n    stage.classList.toggle("wisp",')
rep("#stage.fine.wisp .ln .core {","#stage.fine.easy:not(.solved) .ln:not(.sel):not(.placed) .core { stroke-width: 0.5; opacity: 0.9; }\n#stage.fine.easy:not(.solved) .ln.placed .core { stroke-width: 0.75; opacity: 1; }   /* Maci: a line that has clicked in stays bright */\n#stage.fine.wisp .ln .core {")
open(sys.argv[2],"w").write(s)
