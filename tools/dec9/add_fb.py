import sys, runpy
sys.argv=['x']
src = open('/home/claude/scripts/add5.py').read().split("G = '/home/claude/games/'")[0]
exec(src)
add('/home/claude/games/fairy-boutique.html', 'fb-21-30.js', 'B3_VANITYMIRROR',
    '    { id: "b3-vanitymirror", name: "The Vanity Mirror Fairies", hue: "P", make: "B3_VANITYMIRROR", k: 422 }\n',
    [("B3_MODPURSE", "b3-modpurse", "The Mod Polka-Dot Purse", "R", "p6_modpurse.json", 2311, 423),
     ("B3_BOWPURSE", "b3-bowpurse", "The Bow Purse Treasures", "P", "p7_bowpurse.json", 2312, 424)])
