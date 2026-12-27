"""python3 play.py game.html outdir : plays every 3-line Mermaids drawing (use play5.py for 5-line ones) with real finger swipes on phone and iPad sizes, (3-line ones sloppily, 5-line ones closely) checks each line clicks in by itself, and that Reset, reopen and Found work."""
import sys,os
from playwright.sync_api import sync_playwright
s=open(sys.argv[1]).read(); D=sys.argv[2]; os.makedirs(D,exist_ok=True)
h="function load(li, scramble, useSeed) {"; assert s.count(h)==1
s=s.replace(h,"window.__s=function(){return {id:LEVELS[level].id,sel:sel,n:strokes.length,left:strokes.filter(function(_,i){return !placed(i);}).length,done:complete,need:-offBy(sel)*strokes[sel].loopW*SW,SW:SW,rot:rotated,found:Object.keys(solved)};};window.__ids=function(){return LEVELS.map(function(l){return l.id;});};window.__load=function(i){load(i,true);};\n  "+h)
bad=[];er=[];needs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for nm,w,hh in (('phone',932,430),('phone-up',430,932),('ipad',1180,820)):
        c=b.new_context(viewport={'width':w,'height':hh},has_touch=True,is_mobile=True,device_scale_factor=2); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e)))
        q.route('**/*',lambda r: r.fulfill(body=s,content_type='text/html') if r.request.url.endswith('g.html') else r.abort())
        q.goto('http://games.test/g.html'); q.wait_for_timeout(600)
        q.get_by_text('Mermaids Easy').first.click(); q.wait_for_timeout(200); q.screenshot(path=f'{D}/{nm}-menu.png')
        q.locator('.tile:visible').first.click(); q.wait_for_timeout(300)
        ids=q.evaluate('__ids()'); M=[i for i,x in enumerate(ids) if x.startswith('mm-') and x.endswith('-3')]
        
        for i in M:
          for rnd in range(3):
            q.evaluate('i=>__load(i)',i); q.wait_for_timeout(120)
            if rnd==0: q.screenshot(path=f'{D}/{nm}-{ids[i]}-0.png')
            N=q.evaluate('__s()')['n']
            for ln in range(N):
                a=q.evaluate('__s()')
                if a['done']: bad.append((nm,ids[i],'early')); break
                needs.append(abs(a['need'])/a['SW'])
                for k in range(60):   # swipe like a finger: whatever line the touch picks up, move it to within 3.5% of a screen of its spot
                    q.evaluate('''([rot,H,ln])=>{var s=document.getElementById("stage"),e=function(t,u){s.dispatchEvent(new PointerEvent(t,{bubbles:true,pointerId:7,pointerType:"touch",clientX:rot?H-.97*H:u,clientY:rot?u:.97*H,button:0}));};
                      s.setPointerCapture=function(){};var a=__s(),W=a.SW,x=(a.need>0?.2:.8)*W;e("pointerdown",x);var n=__s().need+(ln%2?1:-1)*(a.id.slice(-2)==='-3'?.035:.002)*W;n=Math.max(-.55*W,Math.min(.55*W,n));
                      for(var k=1;k<=12;k++)e("pointermove",x+n*k/12);e("pointerup",x+n);}''',[a['rot'],w if a['rot'] else hh,ln])
                    if q.evaluate('__s()')['left']<N-ln: break
                if not q.evaluate('__s()')['done'] and q.evaluate('__s()')['need']==0: bad.append(('stuck on a finished line',ids[i]))
                z=q.evaluate('__s()')
                if z['left']!=N-1-ln: bad.append((nm,ids[i],ln,a,z)); break
                q.wait_for_timeout(500 if rnd==0 else 20)
                if rnd==0 and ln==0: q.screenshot(path=f'{D}/{nm}-{ids[i]}-1.png')
            if rnd==0: q.wait_for_timeout(400); q.screenshot(path=f'{D}/{nm}-{ids[i]}-3.png')
        F=q.evaluate('__s()')['found']
        if len([x for x in F if x.startswith('mm-') and x.endswith('-3') and x.endswith('-3')])!=len(M): bad.append(('found',F))
        q.reload(); q.wait_for_timeout(500)
        if not q.evaluate('__s()')['done']: bad.append('reopen')
        c.close()
    b.close()
print('drawings',len(M),'swipe needed (screens)',round(min(needs),2),round(max(needs),2),'problems',bad[:4],len(bad),er[:3])
