src = open('/home/claude/scripts/add5.py').read().split("G = '/home/claude/games/'")[0]
src = src.replace('/home/claude/games/tools/through-the-ages', '/home/claude/repo/tools/through-the-ages')
exec(src)
add('/home/claude/repo/ribbon-hunt-candy-fairies.html', 'cf-25-34.js', 'C1_CANDYJARS',
    '    { id: "c-candyjars", name: "The Candy Jar Escape", hue: "V", make: "C1_CANDYJARS", k: 459 }\n',
    [("C1_CANDYCASTLE", "c-candycastle", "The Sweetheart Candy Castle", "P", "r1_castle.json", 2916, 460),
     ("C1_GUMBALL2", "c-gumball2", "The Swirl Candy Gumball Machine", "C", "r2_gumball2.json", 2917, 461)])
