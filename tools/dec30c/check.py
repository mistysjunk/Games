"""Checks: every moved picture draws exactly as before, and Found marks and half-done places carry over (old games in argv[1])."""
import sys,json,threading,http.server
from playwright.sync_api import sync_playwright
OLD=sys.argv[1]; NEW='/home/claude/games'
def serve(d,port):
    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=d,**k)
        def log_message(s,*a): pass
        def do_GET(s):
            if s.path.startswith('/T'):
                t=open(d+'/'+s.path[2:].split('?')[0]).read(); h="function load(li, scramble, useSeed) {"; assert t.count(h)==1
                t=t.replace(h,"window.__ids=LEVELS.map(function(l){return l.id;});window.__solved=function(){return Object.keys(solved);};window.__ch=CHAPTERS.map(function(c){return [c.name,c.items.length];});window.__sig=function(li){load(li,true,12345);var rot=t.join();t=strokes.map(function(q){return q.t0;});shown=t.slice();paint(0,true);return [strokes.length,document.getElementById('lines').innerHTML.replace(/ class=\"[^\"]*\"/g,'')+rot+strokes.map(function(q){return q.t0}).join()];};window.__prog=function(){return PROG;};\n  "+h).encode()
                s.send_response(200); s.send_header('Content-Type','text/html'); s.end_headers(); s.wfile.write(t); return
            super().do_GET()
    threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q).serve_forever,daemon=True).start()
serve(OLD,8771); serve(NEW,8772)
A,B='Trainbow-ribbon-fairies.html','Tfairies-through-the-ages.html'
MOV=['x','ta-hairspray','ta-nailpolish','ta-showgirls']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def ctx():
        c=b.new_context(service_workers='block',viewport={'width':1366,'height':900}); pg=c.new_page(); pg.er=[]; pg.on('pageerror',lambda e:pg.er.append(str(e)))
        pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort()); return pg
    sig={}
    for port in(8771,8772):
        pg=ctx()
        for g in(A,B):
            pg.goto(f'http://127.0.0.1:{port}/{g}'); pg.wait_for_timeout(1000)
            ids=pg.evaluate('__ids'); print(port,g,len(ids),pg.evaluate('__ch'))
            for i,d in enumerate(ids): sig.setdefault(d,[]).append(pg.evaluate(f'__sig({i})'))
        assert not pg.er,pg.er
    print('pictures',len(sig),'different from before:',[k for k,v in sig.items() if len(v)!=2 or v[0]!=v[1]],'not 140:',[k for k,v in sig.items() if v[0][0]!=140])
    for opened in(True,False):
      for first in(A,B):
        pg=ctx(); pg.goto('http://127.0.0.1:8772/README.md')
        pg.evaluate("""([op])=>{var L=localStorage;
         L.setItem('ribbon-hunt-rrf-v1',JSON.stringify({solved:['cir-hoop','cir-popcorn','rr-daisy'],level:'cir-trapeze',gone:{'cir-elephant':9},when:{'cir-hoop':7}}));
         L.setItem('ribbon-hunt-rrf-v1-ta-moved','1');
         L.setItem('ribbon-hunt-rrf-v1-prog',JSON.stringify({d:{'cir-trapeze':{seed:5,t:Array(140).fill(.5),at:123},'rr-sewing':{seed:6,t:Array(140).fill(.4),at:100}},last:'cir-trapeze',at:123}));
         if(op){L.setItem('ribbon-hunt-fta-v1',JSON.stringify({solved:['fa-disco'],level:'fa-disco',gone:{},when:{}}));L.setItem('ribbon-hunt-fta-v1-prog',JSON.stringify({d:{'fa-salon':{seed:9,t:Array(140).fill(.3),at:50}},last:'fa-salon',at:50}));}}""",[opened])
        for g in([A,B,B,A] if first==A else [B,A,B]):
            pg.goto(f'http://127.0.0.1:8772/{g}'); pg.wait_for_timeout(900); last={**(locals().get('last') or {}),g:(sorted(pg.evaluate('__solved()')),sorted(pg.evaluate('Object.keys(__prog().d)')),pg.evaluate("document.body.innerText.match(/\\d+ of \\d+ found/g)"))}
        print('ages opened before:',opened,'| first:',first[1:12],last[B],last[A],pg.er)
    # an old progress file from Rainbow Ribbon Fairies loaded into Ages on an empty device
    f={'game':'rainbow-ribbon-fairies','keys':{'ribbon-hunt-rrf-v1':json.dumps({'solved':['cir-carnival','rr-daisy']}),'ribbon-hunt-rrf-v1-prog':json.dumps({'d':{'cir-ringmaster':{'seed':5,'t':[.5]*140,'at':9}}})}}
    pg=ctx(); pg.goto('http://127.0.0.1:8772/'+B); pg.wait_for_timeout(800)
    pg.set_input_files('#pfile',{'name':'x.json','mimeType':'application/json','buffer':json.dumps(f).encode()}); pg.wait_for_timeout(2500)
    print('old file into Ages:',pg.evaluate('__solved()'),pg.evaluate('Object.keys(__prog().d)'),pg.er)
    for g in(A,B):
        pg.goto('http://127.0.0.1:8772/'+g[1:]); pg.wait_for_timeout(900); pg.screenshot(path=f'/home/claude/w/{g[1:8]}.png')
    pg.set_viewport_size({'width':440,'height':956}); pg.goto('http://127.0.0.1:8772/index.html'); pg.wait_for_timeout(900); pg.screenshot(path='/home/claude/w/menu.png')
    b.close()
