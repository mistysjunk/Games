import re
src = open('/home/claude/games/tools/dec9/add5.py').read().split("def add(")[0]
exec(src.replace("Dec 9)", "cleaned Dec 15)"))
P = '/home/claude/games/rainbow-ribbon-fairies.html'
s = open(P).read()
for mk, oid, name, js, seed, ok, k in [
    ("RR_ICESKATE", "rr-iceskate", "The Ice Skating Fairies", "r1.json", 2318, 515, 518),
    ("RR_JEWELEGG", "rr-jewelegg", "The Jewelled Egg Fairies", "r2.json", 2319, 516, 519),
    ("RR_CHANDELIER", "rr-chandelier", "The Crystal Chandelier Fairies", "r3.json", 2320, 517, 520)]:
    a = s.index('  if (mk === "%s") {' % mk); e = '    H.art.%s = %s;\n  }\n\n' % (mk, mk); b = s.index(e, a) + len(e)
    s = s[:a] + block(mk, name, js, seed) + s[b:]
    # new id, so a half-done place saved with the old lines is never put on the new ones
    old = 'id: "%s", ' % oid; assert s.count(old) == 1
    s = s.replace(old, 'id: "%s-b", ' % oid)
    o = 'make: "%s", k: %d' % (mk, ok); assert s.count(o) == 1
    s = s.replace(o, 'make: "%s", k: %d' % (mk, k))
open(P, 'w').write(s); print(len(s))
