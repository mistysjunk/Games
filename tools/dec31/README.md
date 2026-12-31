# Dec 31 2026: Batch 1 of 3. Fairies Through the Ages 66, Rainbow Ribbon Fairies 37 (one swapped)
Misty sent 56 pictures and asked for a duplicate check: 37 were already in the games, 18 new, 1 look-alike (violin orchestra). She asked to take out the Dec 30 orchestra (rr-orchestra, k 561) and use her new one: rr-symphony k 564 seed 2364.
add_dec31.py did it (already run, do not run again). Ages: q2 fa-newyear k 648, q3 fa-premiere k 649, q4 fa-walkfame k 650, q5 fa-kickline k 651, q6 cir-cottonspin k 652, q7 fa-bigpopcorn k 653, seeds 2448 to 2453. 140 lines each.
Still to draw (originals are in Games Backup.zip, folder "Next pictures"): Batch 2 = 07 to 12, Batch 3 = 13 to 18. Game for each is in the file name (Claude's guess, she was shown it).
NEW: trace14.py = trace13 but fast (works only near each black area) plus C[k]['solid']=[boxes]: black lettering, clock hands, music notes in the box become one smooth outline each. C[k]['sol'] (default .3) lower = takes thinner letters too. The box must hold each letter whole.
eyes.py: auto(k, r, hair=(face numbers with BLACK hair), only=[boxes of other black things]) finds black hair by itself. Do not use it on light or striped hair, and always give "only" boxes, or thick outlines turn into double lines. C[k]['flowers']=[boxes] keeps small hair lines.
Steps: copy the scripts, pictures as q1o.png and q1.png, base.py face boxes (H), bash go2.sh q1 ..., look at s_q1.png, write eyes.py, go2.sh again, add, test.
Last makes: FA_BIGPOPCORN, RR_SYMPHONY (C1_BUBBLEGUM, B3_DRESSROOM, GN_ROYALMIRROR in the others).
Next free: Fairy Boutique k 483, seed 2371. Rainbow Ribbon Fairies k 565, seed 2365. Tales and Magic k 544, seed 2344. Candy Fairies k 484, seed 2940. Ages k 654, seed 2454. Rainbow Ribbons k 42. sw.js cache now my-games-85.
Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. Next job: read this file first.
