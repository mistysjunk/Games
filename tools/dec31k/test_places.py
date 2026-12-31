"""python3 test_places.py old.html new.html : plays Rainbow Ribbons with real swipes, leaves every drawing half done, and checks each comes back."""
import sys,json
from playwright.sync_api import sync_playwright
H="function load(li, scramble, useSeed) {"
HK='''window.__ids=function(){return LEVELS.map(function(l){return l.id;});};window.__see=function(){return JSON.stringify([LEVELS[level].id,seed,t]);};window.__solved=function(){return Object.keys(solved);};
window.__first=function(){return LEVELS[level].id;};window.__left=function(){return strokes.filter(function(_,i){return !placed(i);}).length;};
window.__finish=function(){for(var i=0;i<strokes.length;i++)t[i]=strokes[i].t0;drag={id:77,x:0,t:t[sel]};endDrag({pointerId:77});};
window.__spot=function(){var i=0;while(placed(i))i++;var P=st0(i);return P;};function st0(i){for(var y=20;y<innerHeight-10;y+=6)for(var x=20;x<innerWidth-10;x+=6){if(document.elementFromPoint(x,y).closest("button,#panel"))continue;var p=toSheet({clientX:x,clientY:y});if(distTo(cur[i],p)<4)return [x,y];}return null;}
'''
src={k:open(p,encoding='utf-8').read() for k,p in zip('on',sys.argv[1:3])}
for k in src: assert src[k].count(H)==1; src[k]=src[k].replace(H,HK+H)
cur='n'; er=[]; bad=[]
def ok(c,m):
    if not c: bad.append(m)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def ctx():
        c=b.new_context(viewport={'width':1180,'height':820}); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e)))
        c.route('**/*',lambda r:r.fulfill(body=src[cur],content_type='text/html') if r.request.url.endswith('rainbow-ribbons.html') else r.abort()); return c,q
    def go(q): q.goto('http://games.test/rainbow-ribbons.html'); q.wait_for_timeout(500)
    def tile(q,n):
        if q.evaluate("document.getElementById('panel').hidden"): q.click('#open')
        q.evaluate("n=>document.querySelectorAll('#tiles button')[n].click()",n); q.wait_for_timeout(60)
    def swipe(q):
        s=q.evaluate('__spot()'); x,y=s or (590,600); a=q.evaluate('__see()')
        q.mouse.move(x,y); q.mouse.down(); q.mouse.move(x+37,y,steps=3); q.mouse.up(); q.wait_for_timeout(30); return a!=q.evaluate('__see()')
    c,q=ctx(); go(q); ids=q.evaluate('__ids()'); n=len(ids); W={}; sw=0
    ok(q.evaluate("document.querySelectorAll('#tiles button').length")==n,'tile count')
    for i in range(n): tile(q,i); sw+=swipe(q); W[i]=q.evaluate('__see()'); ok(json.loads(W[i])[0]==ids[i],('tile',i))
    ok(sw==n,('swipes moved',sw))
    for i in range(n): tile(q,i); ok(q.evaluate('__see()')==W[i],('same visit',ids[i]))
    q.close(); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e))); go(q)
    for i in range(n): tile(q,i); ok(q.evaluate('__see()')==W[i],('after closing',ids[i]))
    # finish one, then it opens finished; Scramble starts fresh and is itself remembered; others untouched
    tile(q,3); q.evaluate('__finish()'); tile(q,4); tile(q,3); ok(q.evaluate('__left()')==0 and ids[3] in q.evaluate('__solved()'),'finished opens finished')
    q.click('#scram'); s=q.evaluate('__see()'); tile(q,5); tile(q,3); ok(q.evaluate('__see()')==s and s!=W[3],'scramble kept')
    tile(q,6); [q.click('#again') for _ in range(3)]; s=q.evaluate('__see()'); ok(s!=W[6],'reset'); go(q); tile(q,6); ok(q.evaluate('__see()')==s,'reset kept'); tile(q,7); ok(q.evaluate('__see()')==W[7],'other after reset')
    # storage wiped but second copy there: places come back
    q.wait_for_timeout(3600); q.evaluate('localStorage.clear()'); go(q); q.wait_for_timeout(1500); tile(q,8); ok(q.evaluate('__see()')==W[8],'second copy')
    # save file, load on another device
    with q.expect_download() as d: q.evaluate("Object.defineProperty(navigator,'canShare',{value:undefined});document.getElementById('psave').click()")
    d.value.save_as('/tmp/prog.json'); c2,q2=ctx(); go(q2); q2.set_input_files('#pfile','/tmp/prog.json'); q2.wait_for_timeout(1800); tile(q2,9); ok(q2.evaluate('__see()')==W[9],'save file'); c2.close(); c.close()
    # update from the old version keeps the one place and Found marks
    cur='o'; c,q=ctx(); go(q); tile(q,2); q.evaluate('__finish()'); tile(q,10); swipe(q); w=q.evaluate('__see()'); cur='n'; go(q); tile(q,11); swipe(q); tile(q,10); ok(q.evaluate('__see()')==w,'old place carried'); ok(ids[2] in q.evaluate('__solved()'),'old Found kept')
    b.close()
print('drawings',n,'swipes',sw,'problems',bad,'errors',er)
