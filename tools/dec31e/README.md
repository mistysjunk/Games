# Dec 31 2026 (fifth job): 8 new drawings in Fairies Through the Ages (76), and EVERY game in a new random order
Misty sent 8 pictures and asked for every game to be reshuffled. All 8 went in Fairies Through the Ages (Claude's assumption, she was told).
add_dec31e.py did the adding (already run, do not run again). q1 fa-feathershow k 656, q2 fa-gogoclub k 657, q3 fa-switchboard k 658, q4 fa-tuppparty k 659, q5 fa-gameshow k 660, q6 fa-prizewheel k 661, q7 fa-tuppkitchen k 662, q8 fa-supermarket k 663, seeds 2456 to 2463. 140 lines each, 7 tricky.
shuffle_all.py = new random order for every chapter of every game (also ribbon-hunt and ribbon-hunt-2). Drawings stay in their own chapter; ids and k do not change. Run again ONLY if she asks. NEVER tell her the order.
No pictures are waiting.
eyes.py is the newest. New: rd(k, boxes) = polka dots and plug holes become clean circles; star(k, box) = clean outlined star; mouths and brows of BIG faces go in C[k]['solid'] boxes (very clean; the box must hold the whole mouth with room); auto() hair now also worked well on black hair with white strands (q3.3, q4, q7.3, q8). eyesheet.py = big eyes with a pixel grid, to read the points for Y() off.
prep.py: grey people and stage edges (q2) become white with one clean outline; grey floor stripes (q7) plain.
Steps: copy the scripts, pictures as q1o.png and q1.png, base.py face boxes (H), prep.py if there is grey, bash go2.sh q1 ..., look at s_q1.png and q1_a.png, eyes.py, go2.sh again, add (put(), see add_dec31e.py), test.
Next free: Beauty Palace k 708, seed 2508. Fairy Boutique k 483, seed 2371. Rainbow Ribbon Fairies k 566, seed 2366. Tales and Magic k 544, seed 2344. Candy Fairies k 486, seed 2942. Ages k 664, seed 2464. Rainbow Ribbons k 42. sw.js cache now my-games-89.
Last makes: BP_FASHION, FA_SUPERMARKET, RR_WEDDINGCAKE, C1_BIGGUMBALLS, B3_DRESSROOM, GN_ROYALMIRROR.
Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. notes.py makes the Hand Off Notes PDF. Next job: read this file first.
