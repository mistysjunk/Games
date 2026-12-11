import sys
src = open('/home/claude/games/tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0]
src = src.replace("W = '/home/claude/work/'", "W = '/home/claude/work/'")
exec(src)
P = '/home/claude/games/rainbow-ribbon-fairies.html'
add(P, 'ta-1-5.js', 'TA_NAILPOLISH',
    '    { id: "ta-nailpolish", name: "The Mod Nail Polish Fairies", hue: "V", make: "TA_NAILPOLISH", k: 507 }\n',
    [("RR_SEWING", "rr-sewing", "The Sewing Machine Fairies", "R", "s1.json", 2308, 508),
     ("RR_LOVELETTER", "rr-loveletter", "The Love Letter Fairies", "P", "s2.json", 2309, 509),
     ("RR_MUSICBOX", "rr-musicbox", "The Music Box Ballerina", "V", "s3.json", 2310, 510),
     ("RR_LACEFAN", "rr-lacefan", "The Lace Fan Fairies", "B", "s4.json", 2311, 511)])
