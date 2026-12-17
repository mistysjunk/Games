"""python3 shots.py game.html outdir : screenshots every finished drawing, checks line counts, errors and that a fresh one starts scrambled."""
import os,sys
from playwright.sync_api import sync_playwright
s=open(sys.argv[1]).read(); D=sys.argv[2]; os.makedirs(D,exist_ok=True)
h="function load(li, scramble, useSeed) {"; assert s.count(h)==1
s=s.replace(h,"window.__go=function(li,fin){load(li,true);var off=strokes.filter(function(_,i){return !placed(i);}).length;if(fin){t=strokes.map(function(q){return q.t0;});shown=t.slice();paint(0,true);}return [LEVELS.length,LEVELS[li].name,strokes.length,off,strokes.filter(function(_,i){return !placed(i);}).length];};\n  "+h)
T=D+'/test.html'; open(T,'w').write(s)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1366,'height':900}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
    pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file') else r.abort())
    pg.goto('file://'+T); pg.wait_for_timeout(1500); pg.screenshot(path=D+'/menu.png')
    pg.get_by_text('Close',exact=True).first.click(); pg.wait_for_timeout(500)
    n=pg.evaluate("__go(0,true)")[0]
    pg.evaluate("__go(1,false)"); pg.wait_for_timeout(700); pg.screenshot(path=D+'/scr.png')
    for i in range(n):
        print(i+1,pg.evaluate(f"__go({i},true)"),flush=True); pg.wait_for_timeout(700); pg.screenshot(path=f'{D}/{i+1:02d}.png')
    print('errors',er); b.close()
