"""python3 keep_test.py olddir newdir game : plays the old game (half-done and solved drawings), then opens the new one on the same saved data and checks nothing was lost."""
import sys,json
from playwright.sync_api import sync_playwright
old,new,g=sys.argv[1:4]; H="function load(li, scramble, useSeed) {"
HK="""window.__n=function(){return LEVELS.map(function(l){return l.id;});};window.__chap=function(){return CHAPTERS.map(function(c){return c.items.map(function(d){return d.id;}).sort().join();});};
window.__start=function(id){load(INDEX[id],true);for(var i=0;i<strokes.length;i+=3)t[i]=strokes[i].t0;if(typeof moved!=="undefined")moved=true;saveNow();return window.__see(id);};
window.__solve=function(id){solved[id]=true;when[id]=Date.now();level=INDEX[id];save();};
window.__see=function(id){return JSON.stringify([LEVELS[level].id,seed,t,strokes.map(function(s){return [s.start,s.t0,s.len,s.pts.length,s.trail?s.trail.L:0];})]);};
window.__open=function(id){load(INDEX[id],false);return window.__see(id);};window.__left=function(){return strokes.filter(function(_,i){return !placed(i);}).length;};window.__isSolved=function(id){return !!solved[id];};
"""
src={}
for k,d in (('o',old),('n',new)):
    s=open(f'{d}/{g}.html').read(); assert s.count(H)==1; src[k]=s.replace(H,HK+"\n  "+H)
cur=['o']; bad=[]; er=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def fresh():
        c=b.new_context(viewport={'width':1366,'height':900}); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e)))
        q.route('**/*',lambda r: r.fulfill(body=src[cur[0]],content_type='text/html') if 'games.test' in r.request.url and r.request.url.endswith('.html') else r.abort()); return c,q
    def go(q,k): cur[0]=k; q.goto(f'http://games.test/{g}.html'); q.wait_for_timeout(700)
    c,q=fresh(); go(q,'o'); O=q.evaluate('__n()'); oc=q.evaluate('__chap()'); go(q,'n'); N=q.evaluate('__n()'); nc=q.evaluate('__chap()'); c.close()
    gone=[x for x in O if x not in N]; ids=[x for x in O if x in N]; single=g=='rainbow-ribbons'
    same=[a==b for a,b in zip(oc,nc)]; half=solv=0; step=1 if single else 30
    for a in range(0,len(ids),step):
        B=ids[a:a+step]; S=[] if single else [x for x in ids if x not in B][:20]
        c,q=fresh(); go(q,'o')
        for x in S: q.evaluate('x=>__solve(x)',x)
        W={x:q.evaluate('x=>__start(x)',x) for x in B}
        go(q,'n')
        if q.evaluate('__see()')!=W[B[-1]]: bad.append(('reopen',B[-1]))
        for x in B:
            if not single and q.evaluate('x=>__open(x)',x)!=W[x]: bad.append(('half',x))
            half+=1
        for x in S:
            q.evaluate('x=>__open(x)',x)
            if not q.evaluate('x=>__isSolved(x)',x) or q.evaluate('__left()'): bad.append(('solved',x))
            solv+=1
        c.close()
    if single or len(ids)<=30:
        c,q=fresh(); go(q,'o'); [q.evaluate('x=>__solve(x)',x) for x in ids]; go(q,'n')
        for x in ids:
            q.evaluate('x=>__open(x)',x)
            if not q.evaluate('x=>__isSolved(x)',x) or q.evaluate('__left()'): bad.append(('solved',x))
            solv+=1
    b.close()
print(g,'| drawings',len(O),'->',len(N),'| taken out',gone,'| same drawings in each chapter',same,'| same place',sum(a==b for a,b in zip(O,N)),'| half-done checked',half,'| solved checked',solv,'| problems',bad,er)
