"""python3 add.py in.html out.html folder : adds the other three mermaid pictures to Mermaids (5 lines) and Mermaids Easy (3 lines), at random places (already run, do not run again)."""
import sys,random
s=open(sys.argv[1]).read(); assert 'mm-carousel-5' not in s; D=sys.argv[3]+'/'; R=random.SystemRandom()
P=[('car','carousel','The Seahorse Carousel','V','P'),('bot','bottle','The Ship in a Bottle','B','C'),('che','treasure','The Treasure Chest','O','V')]
m="/* mermaids-1.js */\n"; assert s.count(m)==1; k=36; art=""
for n,ch in ((5,'"Mermaids"'),(3,'"Mermaids Easy"')):
    L=[]
    for f,i,nm,h5,h3 in P:
        A="MM_%s%d"%(i.upper(),n); art+="RH.art.%s = %s;\n"%(A,open(D+f+"-%d.json"%n).read())
        L.append('{ id: "mm-%s-%d", name: "%s", hue: "%s", art: RH.art.%s, k: %d%s }'%(i,n,nm,h5 if n==5 else h3,A,k,', easy: true' if n==3 else '')); k+=1
    a=s.index("{ name: "+ch+", items: ["); a=s.index("\n",a)+1; b=s.index("\n  ]}",a); L.append(s[a:b].strip()); R.shuffle(L)
    s=s[:a]+",\n".join("    "+x for x in L)+s[b:]
i=s.index(m); j=s.index("</script>",i); s=s[:j]+art+s[j:]
assert s.count("RH.VERSION = 9;")==1; s=s.replace("RH.VERSION = 9;","RH.VERSION = 10;")
open(sys.argv[2],"w").write(s)
