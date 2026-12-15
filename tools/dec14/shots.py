"""Screenshots every finished drawing of Rainbow Ribbon Fairies; checks line counts, errors and that a fresh one starts scrambled."""
import os
from playwright.sync_api import sync_playwright
s=open('/home/claude/games/rainbow-ribbon-fairies.html').read()
h="function load(li, scramble, useSeed) {"; assert s.count(h)==1
s=s.replace(h,"window.__go=function(li,fin){load(li,true);var off=strokes.filter(function(_,i){return !placed(i);}).length;if(fin){t=strokes.map(function(q){return q.t0;});shown=t.slice();paint(0,true);}return [LEVELS.length,LEVELS[li].name,strokes.length,off,strokes.filter(function(_,i){return !placed(i);}).length];};\n  "+h)
open('/home/claude/work/test.html','w').write(s); os.makedirs('/home/claude/work/shots',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1366,'height':1000}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
    pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file') else r.abort())
    pg.goto('file:///home/claude/work/test.html'); pg.wait_for_timeout(1500); pg.screenshot(path='/home/claude/work/shots/menu.png')
    pg.get_by_text('Close',exact=True).first.click(); pg.wait_for_timeout(500)
    n=pg.evaluate("__go(0,true)")[0]
    for i in range(n):
        if i==18: pg.evaluate(f"__go({i},false)"); pg.wait_for_timeout(700); pg.screenshot(path='/home/claude/work/shots/scr.png')
        print(i+1,pg.evaluate(f"__go({i},true)"),flush=True); pg.wait_for_timeout(700); pg.screenshot(path=f'/home/claude/work/shots/{i+1:02d}.png')
    print('errors',er); b.close()
