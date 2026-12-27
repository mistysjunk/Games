"""python3 play5.py game.html outdir id : plays a regular (5-line) drawing with real swipes. All lines light up together once every one is close to its spot."""
import sys,os
from playwright.sync_api import sync_playwright
s=open(sys.argv[1]).read(); D=sys.argv[2]; ID=sys.argv[3]; os.makedirs(D,exist_ok=True)
h="function load(li, scramble, useSeed) {"; assert s.count(h)==1
s=s.replace(h,"window.__s=function(){return {sel:sel,n:strokes.length,done:complete,need:strokes.map(function(x,i){return -offBy(i)*x.loopW*SW;}),SW:SW,rot:rotated,found:!!solved[LEVELS[level].id]};};window.__sel=function(i){select(i);};window.__load=function(id){load(LEVELS.map(function(l){return l.id;}).indexOf(id),true);};\n  "+h)
bad=[];er=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for nm,w,hh in (('phone',932,430),('phone-up',430,932),('ipad',1180,820)):
        c=b.new_context(viewport={'width':w,'height':hh},has_touch=True,is_mobile=True,device_scale_factor=2); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e)))
        q.route('**/*',lambda r: r.fulfill(body=s,content_type='text/html') if r.request.url.endswith('g.html') else r.abort())
        q.goto('http://games.test/g.html'); q.wait_for_timeout(600)
        q.get_by_text('Mermaids',exact=True).first.click(); q.wait_for_timeout(200); q.locator('.tile:visible').first.click(); q.wait_for_timeout(200)
        for rnd in range(5):
            q.evaluate('i=>__load(i)',ID); q.wait_for_timeout(150)
            if not rnd: q.screenshot(path=f'{D}/{nm}-{ID}-0.png')
            n=q.evaluate('__s()')['n']
            for ln in range(n):
                if q.evaluate('__s()')['done']: bad.append((nm,rnd,'early',ln))
                q.evaluate('''([ln,H])=>{var s=document.getElementById("stage");s.setPointerCapture=function(){};var a=__s(),e=function(t,u,v){s.dispatchEvent(new PointerEvent(t,{bubbles:true,pointerId:7,pointerType:"touch",clientX:a.rot?H-v:u,clientY:a.rot?u:v,button:0}));};
                  for(var k=0;k<60;k++){ __sel(ln); var y=H*(.2+.75*Math.random()),x=a.SW*Math.random(); e("pointerdown",x,y); if(__s().sel!==ln){e("pointerup",x,y);continue;}
                    var d=__s().need[ln]; d=Math.max(-.6*a.SW,Math.min(.6*a.SW,d)); for(var j=1;j<=10;j++)e("pointermove",x+d*j/10,y); e("pointerup",x+d,y); if(__s().done||Math.abs(__s().need[ln])<1)break; } }''',[ln,w if hh>w else hh])
                if not rnd and ln==1: q.wait_for_timeout(300); q.screenshot(path=f'{D}/{nm}-{ID}-2.png')
            z=q.evaluate('__s()')
            if not z['done'] or not z['found']: bad.append((nm,rnd,z))
            if not rnd: q.wait_for_timeout(900); q.screenshot(path=f'{D}/{nm}-{ID}-done.png')
        q.reload(); q.wait_for_timeout(500)
        if not q.evaluate('__s()')['done']: bad.append('reopen')
        c.close()
    b.close()
print(ID,'problems',bad[:3],len(bad),er[:3])
