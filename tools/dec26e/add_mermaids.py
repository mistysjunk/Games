"""python3 add_mermaids.py in.html out.html p5.json p3.json : adds the "Mermaids" chapter to Rainbow Ribbons (already run, do not run again)."""
import sys
s=open(sys.argv[1]).read(); assert '"Mermaids"' not in s
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
A="".join("RH.art.MM_PEARL%d = %s;\n"%(n,open(f).read()) for n,f in((5,sys.argv[3]),(3,sys.argv[4])))
rep("<script>/* rr-chapters.js */","<script>/* mermaids-1.js */\n/* Rainbow Ribbons: Mermaids chapter (Dec 26), traced from her ChatGPT pictures */\n"+A+"</script>\n<script>/* rr-chapters.js */")
i=s.index("RH.CHAPTERS = ["); j=s.index("\n  ]}\n];",i)
s=s[:j]+'''
  ]},
  { name: "Mermaids", items: [   /* Dec 26: two samples of the same picture so she can pick 5 or 3 lines */
    { id: "mm-pearl-5", name: "The Giant Pearl (5 lines)", hue: "C", art: RH.art.MM_PEARL5, k: 34 },
    { id: "mm-pearl-3", name: "The Giant Pearl (3 lines)", hue: "P", art: RH.art.MM_PEARL3, k: 35, easy: true }'''+s[j:]
rep("RH.VERSION = 7;","RH.VERSION = 8;")
open(sys.argv[2],"w").write(s)
