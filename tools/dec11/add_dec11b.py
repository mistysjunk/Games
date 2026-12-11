src = open('/home/claude/games/tools/dec9/add5.py').read().split("G = '/home/claude/games/'")[0]
exec(src)
P = '/home/claude/games/rainbow-ribbon-fairies.html'
add(P, 'ta-1-5.js', 'RR_LACEFAN',
    '    { id: "rr-lacefan", name: "The Lace Fan Fairies", hue: "B", make: "RR_LACEFAN", k: 511 }\n',
    [("RR_SEASHELL", "rr-seashell", "The Seashell Pearl Fairies", "B", "s5.json", 2312, 512),
     ("RR_BALLOON", "rr-balloon", "The Hot Air Balloon Fairies", "O", "s6.json", 2313, 513),
     ("RR_DANDYSWING", "rr-dandyswing", "The Dandelion Swing Fairies", "L", "s7.json", 2314, 514)])
