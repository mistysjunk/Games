# pretend device: Ages already opened before, Hollywood Glamour found in one case and half done in the other
import json,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/games'); H.log_message=lambda *a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/games',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),Q); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for case in('found','half'):
        c=b.new_context(service_workers='block',viewport={'width':1366,'height':900}); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
        pg.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        pg.goto('http://127.0.0.1:8765/README.md')
        prog={'d':{'ta-hollywood':{'seed':5,'t':[0.5]*140,'at':123}} if case=='half' else {},'last':None,'at':1}
        pg.evaluate("""([s,pr])=>{localStorage.setItem('ribbon-hunt-rrf-v1',JSON.stringify({solved:s,gone:{},when:{}}));localStorage.setItem('ribbon-hunt-rrf-v1-prog',JSON.stringify(pr));
          localStorage.setItem('ribbon-hunt-fta-v1',JSON.stringify({solved:['fa-laundry'],level:'fa-laundry',gone:{},when:{}}));localStorage.setItem('ribbon-hunt-fta-v1-moved','1');}""",[['ta-hollywood','rr-daisy'] if case=='found' else [],prog])
        for g in('rainbow-ribbon-fairies','fairies-through-the-ages','fairies-through-the-ages'):
            pg.goto(f'http://127.0.0.1:8765/{g}.html'); pg.wait_for_timeout(1500)
        print(case,pg.evaluate("[localStorage.getItem('ribbon-hunt-fta-v1'),Object.keys((JSON.parse(localStorage.getItem('ribbon-hunt-fta-v1-prog'))||{d:{}}).d),localStorage.getItem('ribbon-hunt-fta-v1-moved2'),localStorage.getItem('ribbon-hunt-rrf-v1')]"),er); c.close()
    b.close()
