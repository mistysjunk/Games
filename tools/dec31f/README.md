# Dec 31 2026 (sixth job): 11 new drawings in four games, and EVERY game in a new random order
add_dec31f.py did the adding (already run, do not run again), then shuffle_all.py (run again ONLY if she asks; NEVER tell her the order). 140 lines each, 7 tricky.
Ages (83): q1 fa-tophat k 664, q2 fa-avoncase k 665, q3 fa-avonparty k 666, q4 fa-parlorgossip k 667, q5 fa-beautyparlor k 668, q6 fa-bingonight k 669, q7 fa-laundromat k 670, seeds 2464 to 2470. Tales and Magic (40): q8 mt-message k 544 seed 2344. Rainbow Ribbon Fairies (40): q9 rr-giftwrap k 566 seed 2366, q11 rr-hourglass k 567 seed 2367. Beauty Palace (8): q10 bp-queen k 708 seed 2508.
Which game each picture went in, and the names, are Claude's assumptions; she was told. No pictures are waiting.
lib.py = the helper functions (auto, T, Z, Y, rd, star), eyes.py = this job's settings only. sol(k, boxes) with share 0 makes EVERY letter and mouth a clean outline; a box must hold the whole word with room, because anything touching the box edge is skipped (one big box per sign works best). H1 = redraw a hair or nose line cut by an eye.
prep.py: q1 faint lines in the light beams made black; q4 "Spruy" on the can made "Spray"; q6 the card's B I N N O made B I N G O; q7 grey floor tiles become outlines.
auto() hair with a wide `only` box also outlines black coats and shoes (q1).
Steps: copy the scripts, pictures as q1o.png and q1.png, base.py face boxes (H), prep.py if there is grey, bash go2.sh q1 ..., look at s_q1.png and q1_a.png, eyesheet.py for big eyes, eyes.py, go2.sh again, add (put(), see add_dec31f.py), test.
Next free: Beauty Palace k 709, seed 2509. Fairy Boutique k 483, seed 2371. Rainbow Ribbon Fairies k 568, seed 2368. Tales and Magic k 545, seed 2345. Candy Fairies k 486, seed 2942. Ages k 671, seed 2471. Rainbow Ribbons k 42. sw.js cache now my-games-90.
Last makes: BP_QUEEN, FA_LAUNDROMAT, RR_HOURGLASS, C1_BIGGUMBALLS, B3_DRESSROOM, MT_MESSAGE.
Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. notes.py makes the Hand Off Notes PDF. Next job: read this file first.
