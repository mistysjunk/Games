# adds keep.js to every game on My Games (skips a game that already has it)
import re
G=["fairy-boutique","fairytales","rainbow-ribbon-fairies","fairies-through-the-ages","rainbow-ribbons","ribbon-hunt-candy-fairies"]
js=open("tools/dec27b/keep.js",encoding="utf8").read()
for g in G:
    s=open(g+".html",encoding="utf8",newline="").read()
    if "my-games-keep" in s: print("has it",g); continue
    key=re.search(r'var KEY = "([^"]+)", OLD_KEYS',s).group(1)
    i=s.rfind("</body>"); assert i>0
    s=s[:i]+"<script>"+js.replace("@@KEY@@",key)+"</script>\n"+s[i:]
    s=s.replace("PMAX = 40;","PMAX = 80;")
    open(g+".html","w",encoding="utf8",newline="").write(s); print("ok",g,key)
