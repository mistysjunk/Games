"""python3 all_half.py file.html ... : leaves EVERY drawing half done, reopens the game, counts how many come back the same."""
import sys
from playwright.sync_api import sync_playwright
H="function load(li, scramble, useSeed) {"
HK='''window.__ids=function(){return LEVELS.map(function(l){return l.id;});};window.__see=function(){return JSON.stringify([LEVELS[level].id,seed,t]);};
window.__start=function(id){load(INDEX[id],true);for(var i=0;i<strokes.length;i+=3)t[i]=strokes[i].t0;moved=true;saveNow();return __see();};window.__open=function(id){load(INDEX[id],false);return __see();};
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for f in sys.argv[1:]:
        s=open(f,encoding='utf-8').read(); assert s.count(H)==1; s=s.replace(H,HK+H); er=[]
        c=b.new_context(); q=c.new_page(); q.on('pageerror',lambda e:er.append(str(e)))
        c.route('**/*',lambda r:r.fulfill(body=s,content_type='text/html') if r.request.url.endswith('/g.html') else r.abort())
        go=lambda:(q.goto('http://games.test/g.html'),q.wait_for_timeout(1500))
        go(); ids=q.evaluate('__ids()'); W={}
        for x in ids: W[x]=q.evaluate('x=>__start(x)',x); q.wait_for_timeout(5)
        size=q.evaluate("Object.keys(localStorage).reduce((a,k)=>a+k.length+localStorage[k].length,0)")
        go(); ok=sum(q.evaluate('x=>__open(x)',x)==W[x] for x in ids)
        print(f,'drawings',len(ids),'came back',ok,'saved characters',size,'errors',er); c.close()
    b.close()
