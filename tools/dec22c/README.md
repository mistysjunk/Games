# Dec 22 2026 (third job): every chapter of all 8 games put in a new random order; repeat taken out of Fairy Boutique (now 42)
Misty chose B: everything mixes, solved drawings too. mix.py did it (already run, do not run again unless she asks). Ids and k numbers were not changed, so Found marks, half-done places and scrambles are the same as before.
Taken out: b3-vanitymirror (same picture as b3-powdercompact). Never reuse that id.
Rainbow Ribbons used to scramble by list position; every drawing there now has a fixed k (0-26, next free 27). GIVE NEW DRAWINGS A k.
keep_test.py olddir newdir game = plays the old game, opens the new one on the same saved data, checks half-done and solved drawings.
New drawings from now on: put them at a random place in their chapter, not at the end. The older add scripts look for the last item line of a chapter, so find a neighbour line by id instead.
Next free: Fairy Boutique k 455, seed 2343. Candy Fairies k 477, seed 2933. Ages k 623, seed 2423. Rainbow Ribbon Fairies k 550, seed 2350. sw.js cache now my-games-56.
