"""check.py OLDFOLDER: every drawing draws exactly as before, and Found marks and half-done places carry over from Beauty Palace and Boutique."""
import sys,json,threading,http.server
from playwright.sync_api import sync_playwright
OLD=sys.argv[1]; NEW='/home/claude/games'
HK="window.__ids=LEVELS.map(function(l){return l.id;});window.__solved=function(){return Object.keys(solved);};window.__ch=CHAPTERS.map(function(c){return [c.name,c.items.length];});window.__sig=function(li){try{load(li,true,12345);}catch(e){return [0,String(e)];}var rot=t.join();t=strokes.map(function(q){return q.t0;});shown=t.slice();paint(0,true);return [strokes.length,document.getElementById('lines').innerHTML.replace(/ class=\"[^\"]*\"/g,'')+rot+t.join()];};window.__prog=function(){return PROG;};\n  "
def serve(d,port):
    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=d,**k)
        def log_message(s,*a): pass
        def do_GET(s):
            if s.path.startswith('/T'):
                t=open(d+'/'+s.path[2:].split('?')[0]).read(); h="function load(li, scramble, useSeed) {"; assert t.count(h)==1
                t=t.replace(h,HK+h).encode(); s.send_response(200); s.send_header('Content-Type','text/html'); s.end_headers(); s.wfile.write(t); return
            super().do_GET()
    threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q).serve_forever,daemon=True).start()
serve(OLD,8771); serve(NEW,8772)
F,R,B='Tfairy-boutique.html','Trainbow-ribbon-fairies.html','Tbeauty-palace.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def ctx():
        c=b.new_context(service_workers='block',viewport={'width':1366,'height':900}); pg=c.new_page(); pg.er=[]; pg.on('pageerror',lambda e:pg.er.append(str(e)))
        pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort()); return pg
    sig={}; where={}
    for port,gs in((8771,(F,R,B)),(8772,(F,R))):
        for g in gs:
            pg=ctx(); pg.goto(f'http://127.0.0.1:{port}/{g}'); pg.wait_for_timeout(1500)
            ids=pg.evaluate('__ids'); print(port,g,len(ids),pg.evaluate('__ch')); where[port,g]=ids
            for i,d in enumerate(ids): sig.setdefault(d,[]).append(pg.evaluate(f'__sig({i})'))
            assert not pg.er,pg.er; pg.context.close()
    print('pictures',len(sig),'different:',[(k,len(v),v[-1][0],v[-1][1][:90]) for k,v in sig.items() if len(v)!=2 or v[0]!=v[1]],'not 140:',[k for k,v in sig.items() if v[0][0]!=140])
    oF,oR,oB=(where[8771,g] for g in(F,R,B)); nF,nR=(where[8772,g] for g in(F,R)); A=set(oF+oR+oB)
    P=lambda n:{'seed':5,'t':[.5]*140,'at':n}
    # every drawing is either Found or half-done; nothing may be lost, whichever game is opened first
    for flip in(0,1):
      for first in((F,R),(R,F)):
        pg=ctx(); pg.goto('http://127.0.0.1:8772/README.md'); want={}
        for g,key in((F,'fb'),(R,'rrf'),(B,'bp')):
            ids=where[8771,g]; so=ids[flip::2]; ha=ids[1-flip::2]
            for x in so: want[x]='s'
            for x in ha: want[x]='h'
            pg.evaluate("([k,a,b])=>{localStorage.setItem(k,a);localStorage.setItem(k+'-prog',b)}",[f'ribbon-hunt-{key}-v1',json.dumps({'solved':so,'when':{x:7 for x in so},'gone':{},'level':ids[0]}),json.dumps({'d':{x:P(100+i) for i,x in enumerate(ha)},'last':ha[0],'at':100})])
        res={}
        for g in first+first:
            pg.goto(f'http://127.0.0.1:8772/{g}'); pg.wait_for_timeout(1200); s=set(pg.evaluate('__solved()')); d=pg.evaluate('__prog().d')
            for x in where[8772,g]: res[x]='s' if x in s else 'h' if x in d and d[x].get('t') else '-'
        print('all progress, first',first[0][1:9],'| lost or wrong:',[x for x in want if res.get(x)!=want[x]],'errors',pg.er); pg.context.close()
    # no saves at all; then a Palace progress file
    pg=ctx()
    for g in(F,R): pg.goto(f'http://127.0.0.1:8772/{g}'); pg.wait_for_timeout(900); print('fresh',g,pg.evaluate('__solved()'),pg.er)
    f={'game':'beauty-palace','keys':{'ribbon-hunt-bp-v1':json.dumps({'solved':['bp-queen','bp-lipstairs']}),'ribbon-hunt-bp-v1-prog':json.dumps({'d':{'bp-glove':P(9)}})}}
    pg.set_input_files('#pfile',{'name':'x.json','mimeType':'application/json','buffer':json.dumps(f).encode()}); pg.wait_for_timeout(2500); print('palace file',pg.evaluate('__solved()'),pg.evaluate('Object.keys(__prog().d)'),pg.er)
    for g in(F,R): pg.goto('http://127.0.0.1:8772/'+g[1:]); pg.wait_for_timeout(900); pg.screenshot(path=f'/home/claude/w/{g[1:8]}.png')
    pg.goto('http://127.0.0.1:8772/beauty-palace.html'); pg.wait_for_timeout(5500); print('old address goes to',pg.url)
    pg.set_viewport_size({'width':440,'height':956}); pg.goto('http://127.0.0.1:8772/index.html'); pg.wait_for_timeout(900); pg.screenshot(path='/home/claude/w/menu.png')
    b.close()
