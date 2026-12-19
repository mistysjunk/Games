# Dec 19: keep only the 7 Candy Fairies drawings Misty picked; take out the list entry, drawing code and maker line of the other 52.
import re,sys
P='ribbon-hunt-candy-fairies.html'
KEEP={'c-chocbox':'C1_CHOCBOX','c-cottoncart':'C1_COTTONCART','c-candyjars':'C1_CANDYJARS','c-gumball':'C1_GUMBALL','c-swirlfairies':'C1_SWIRLFAIRIES','c-vintage':'C1_VINTAGE','c-gumball2':'C1_GUMBALL2'}
h=open(P,encoding='utf-8').read()
a=h.index('RH.CHAPTERS = [');b=h.index('\n];',a);c=h[a:b]
rows=re.findall(r'^ {4}\{ id: "[^"]+".*\}(?:,)?$',c,re.M);assert len(rows)==59,len(rows)
mk=lambda r:re.search(r'make: "([^"]+)"',r)[1]
keep=[r.rstrip(',') for r in rows if mk(r) in KEEP.values()];assert len(keep)==7
i=c.index(rows[0]);j=c.index(rows[-1])+len(rows[-1])
h=h[:a]+c[:i]+',\n'.join(keep)+c[j:]+h[b:]
# whole sections where nothing is kept (the kept gumball machine and chocolate box live in cf-25-34.js, which replaced the older ones)
for s in ['cf-1-10.js','cf-11-20.js','cf-x-1-10.js','cf-x-11-20.js','cf-x-21-25.js','cf-21-24.js']:
    i=h.index('<script>/* '+s+' */');j=h.index('</script>\n',i)+10;h=h[:i]+h[j:]
h=h.replace('<script></script>\n','')
for m in sorted(set(re.findall(r'RH\.make\.(\w+) =',h))-set(KEEP.values())):
    h,n=re.subn(r'  if \(mk === "%s"\) \{\n.*?\n  \}\n'%m,'',h,flags=re.S);assert n==1,(m,n)
    h,n=re.subn(r'  RH\.make\.%s = .*\n'%m,'',h);assert n==1
assert set(re.findall(r'RH\.make\.(\w+) =',h))==set(KEEP.values())
open(P,'w',encoding='utf-8').write(h);print([re.search('name: "([^"]+)',r)[1] for r in keep],len(h))
