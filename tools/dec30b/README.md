# Dec 30 2026 (second job): 6 drawings: Fairy Boutique 70, Rainbow Ribbon Fairies 40, Tales and Magic 39
Misty sent 6 pictures, "add to appropriate game". Claude's guess on places (told her): hats, bathtub and dressing room in Fairy Beauty Boutique, treasure cave in Fancy Treasures, mermaids in Mermaids, genies in Genies. 140 lines each (133 + 7 tricky). add_dec30b.py did it (already run, do not run again).
q1 b3-hatshop k 480 seed 2368, q2 b3-clawtub k 481 seed 2369, q4 b3-dressroom k 482 seed 2370; q3 rr-treasurecave k 560 seed 2360; q5 mt-giantshell k 542 seed 2342; q6 gn-royalmirror k 543 seed 2343.
Counts now: Fairy Boutique 70 (Fairy Beauty Boutique 35, Makeup Fairies 35), Rainbow Ribbon Fairies 40 (Fancy Treasures 22), Tales and Magic 39 (Alice 19, Genies 12, Mermaids 8). The other games did not change.
BEST WAY FOR DARK HAIR so far: BH polygon that follows the OUTSIDE edge of the black hair closely (about 2 px on the s_*.png sheet) and the hairline on the face side, with C[k]['shine']=22 and C[k]['bhd']=4. Loose polygons that take in a brow, a wing line or a corner between lines draw false edges. If the underside of the hair goes missing, add it with E(k, G2('...')).
New helpers in eyes.py: beads(k,(x,y,r),...) = clean pearls; dr(wipe, curve, curve ...) = redraw a mouth or far eye off the fg.py sheets; G2() = points off the s_ sheets.
Steps: copy the scripts from this folder, pictures as q1o.png and q1.png, fill in base.py, delete the N() lines in eyes.py, bash go2.sh q1 ..., python3 fg.py, write eyes.py, go2.sh again, look, add, test.
Last makes: B3_DRESSROOM, RR_TREASURECAVE, MT_GIANTSHELL (Mermaids), GN_ROYALMIRROR (last in fairytales.html).
Next free: Fairy Boutique k 483, seed 2371. Rainbow Ribbon Fairies k 561, seed 2361. Tales and Magic k 544, seed 2344. Candy Fairies k 483, seed 2939. Ages k 644, seed 2444. Rainbow Ribbons k 42. sw.js cache now my-games-80.
Do NOT check new pictures for duplicates unless Misty specifically asks. Do not tell Misty where in a chapter new drawings landed.
Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. Wrong-drawings warning: see dec29/README.md. Next job: read this file first.
