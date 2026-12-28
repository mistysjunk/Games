import json,subprocess,time,re
from playwright.sync_api import sync_playwright
G=["fairy-boutique","fairytales","rainbow-ribbon-fairies","fairies-through-the-ages","rainbow-ribbons","ribbon-hunt-candy-fairies"]
srv=subprocess.Popen(["python3","-m","http.server","8123"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
B="http://localhost:8123/"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for g in G:
      s=open(g+".html",encoding="utf8").read(); K=re.search(r'var KEY = "([^"]+)", OLD_KEYS',s).group(1)
      c=b.new_context(viewport={"width":1180,"height":820},service_workers="block"); 
      c.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort())
      errs=[]
      def pg():
        q=c.new_page(); q.on("pageerror",lambda e:errs.append(str(e))); return q
      def solved(q): return sorted(q.evaluate("k=>(JSON.parse(localStorage.getItem(k)||'{}').solved)||[]",K))
      q=pg(); q.goto(B+g+".html"); q.wait_for_function("window.RH_OK||document.querySelector('#pmsg')",timeout=90000); q.wait_for_timeout(1500)
      q.evaluate("""([k])=>{localStorage.setItem(k,JSON.stringify({solved:['aa','bb','cc'],gone:{},when:{aa:5,bb:5,cc:5}}));
        localStorage.setItem(k+'-prog',JSON.stringify({d:{zz:{seed:9,t:[.1,.2],at:7}},last:'zz',at:7}))}""",[K])
      q.wait_for_timeout(4500); q.close()
      # 1 wipe localStorage, reopen
      q=pg(); q.goto(B+"README.md"); q.evaluate("localStorage.clear()"); q.close()
      q=pg(); q.goto(B+g+".html"); q.wait_for_timeout(5000)
      r1=solved(q); pr=q.evaluate("k=>localStorage.getItem(k+'-prog')",K); msg=q.evaluate("document.getElementById('pmsg').textContent")
      # 2 scramble bb: must stay gone after reopening
      q.evaluate("""k=>{let o=JSON.parse(localStorage.getItem(k));o.solved=o.solved.filter(x=>x!='bb');o.gone={bb:Date.now()};localStorage.setItem(k,JSON.stringify(o))}""",K)
      q.wait_for_timeout(4500); q.close()
      q=pg(); q.goto(B+g+".html"); q.wait_for_timeout(4000); r2=solved(q); q.close()
      ok=r1==["aa","bb","cc"] and r2==["aa","cc"] and pr and '"zz"' in pr and not errs
      print("PASS" if ok else "FAIL",g,r1,r2,bool(pr and 'zz' in pr),msg[:30],errs[:2],flush=True); c.close()
finally: srv.kill()
