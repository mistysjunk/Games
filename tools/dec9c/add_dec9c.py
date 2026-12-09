import sys
src = open('/home/claude/scripts/add5.py').read().split("G = '/home/claude/games/'")[0]
src = src.replace('/home/claude/games/tools/through-the-ages', '/home/claude/repo/tools/through-the-ages')
exec(src)
P = '/home/claude/repo/fairy-boutique.html'
add(P, 'fb-21-30.js', 'B3_SNOWWONDER',
    '    { id: "b3-snowwonder", name: "The Snow Globe Wonderland", hue: "B", make: "B3_SNOWWONDER", k: 426 }\n',
    [("B3_FEATHERFAN", "b3-featherfan", "The Feather Fan Fairies", "P", "q1_featherfan.json", 2315, 427),
     ("B3_JEWELBOX", "b3-jewelbox", "The Pearl Jewelry Box", "V", "q2_jewelbox.json", 2316, 428),
     ("N1_PEAPOD", "n1-peapod", "The Sweet Pea Pod Fairies", "N", "q3_peapod.json", 2317, 429),
     ("N1_DANDELION", "n1-dandelion", "The Dandelion Wish Fairies", "L", "q4_dandelion.json", 2318, 430)])
s = open(P).read()
old = '''    { id: "b3-jewelbox", name: "The Pearl Jewelry Box", hue: "V", make: "B3_JEWELBOX", k: 428 },
    { id: "n1-peapod", name: "The Sweet Pea Pod Fairies", hue: "N", make: "N1_PEAPOD", k: 429 },'''
assert s.count(old) == 1
s = s.replace(old, '''    { id: "b3-jewelbox", name: "The Pearl Jewelry Box", hue: "V", make: "B3_JEWELBOX", k: 428 }
  ]},
  { name: "Fairy Nature Garden", items: [
    { id: "n1-peapod", name: "The Sweet Pea Pod Fairies", hue: "N", make: "N1_PEAPOD", k: 429 },''')
open(P, 'w').write(s); print('ok')
