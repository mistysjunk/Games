# already run, do not run again
p='fairies-through-the-ages.html'; s=open(p,encoding='utf-8',newline='').read(); assert s.count('PMAX = 80;')==1
open(p,'w',encoding='utf-8',newline='').write(s.replace('PMAX = 80;','PMAX = 160;'))
p='sw.js'; s=open(p,encoding='utf-8',newline='').read(); o='"my-games-97";   // Dec 31: 7 new drawings in Rainbow Ribbon Fairies'; assert s.count(o)==1
open(p,'w',encoding='utf-8',newline='').write(s.replace(o,'"my-games-98";   // Jan 1: Fairies Through the Ages saves 160 half-done drawings'))
