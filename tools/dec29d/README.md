# Dec 29 2026 (fourth job): 4 in Fancy Treasures, 4 in Makeup Fairies, 1 in Candy Fairies
Misty chose the places (carriages, ring and ballet = treasures; makeup = beauty; candy = candy). Claude's guesses: both carriages in Fancy Treasures, the ballet there too, makeup ones in the Makeup Fairies chapter. 140 lines each (133 + 7 tricky). add_dec29d.py did it (already run, do not run again).
q1 rr-diamondring k 556, q3 rr-perfcarriage k 557, q6 rr-royalballet k 558, q9 rr-crowncarriage k 559 (seeds 2356-2359); q2 b3-makeupmirror k 471, q4 b3-shadowplay k 472, q7 b3-queenlip k 473, q8 b3-palacevanity k 474 (seeds 2359-2362); q5 c-giantcupcake k 482 seed 2938.
Counts now: Rainbow Ribbon Fairies 39 (Fancy Treasures 21), Fairy Boutique 62 (30 + 32), Candy Fairies 28.
BETTER WAY FOR BLACK HAIR, use from now on: trace12.py (in this folder). In eyes.py, BH('x,y x,y ...') = a loose area round black hair (points off the left half of the s_*.png sheets, stay out of tiaras); it draws the hair's outline and shine lines by itself, no hand-drawn strands needed. eye(), shut(), ear(), freck() take points off the fg.py sheets (f0.png...). Pale hair: leave alone, or C[k]['hth']=90.
Steps: copy this folder's scripts, pictures as q1o.png and q1.png, fill in base.py, bash go2.sh q1 ..., python3 fg.py, write eyes.py, go2.sh again, look, add, test.
Last makes: RR_CROWNCARRIAGE, B3_PALACEVANITY, C1_GIANTCUPCAKE.
Next free: Rainbow Ribbon Fairies k 560, seed 2360. Fairy Boutique k 475, seed 2363. Candy Fairies k 483, seed 2939. Ages k 644, seed 2444. Tales and Magic k 542, seed 2342. Rainbow Ribbons k 42. sw.js cache now my-games-77.
Before naming a drawing, grep the game for the name (one nearly matched an old one).
Do NOT check new pictures for duplicates unless Misty specifically asks. Do not tell Misty where in a chapter new drawings landed.
Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. Wrong-drawings warning: see dec29/README.md. Next job: read this file first.
