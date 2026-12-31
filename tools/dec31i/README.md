# Dec 31 2026 (ninth job): Beauty Palace is gone, its drawings split by theme; Boutique and Rainbow Ribbon Fairies remixed
Misty approved the list. Boutique 62 = makeup, perfume, hair, nails, baths (Fairy Beauty Boutique 24, Makeup Fairies 38). Rainbow Ribbon Fairies 61 = nature, fancy treasures, dress-up (one chapter).
move_dec31i.py did it (already run, do not run again; after it, B3_DAISYJAR and B3_DRESSSHOP in Rainbow Ribbon Fairies were each given their own copy of the NP fairy library, so they look exactly as before). check.py OLDFOLDER compares every picture and tests that progress carries over.
Ids, k numbers and save keys did not change (bp- ids live in both games, 13 b3- ids live in Rainbow Ribbon Fairies). Marks come over once per device ("-from-bp", "-from-fb"); old saves are never changed. NEVER delete that code. beauty-palace.html is now a small page that opens My Games. Keep it.
New pictures: makeup/perfume/hair/nails/baths go in Boutique, nature/treasures/dress-up in Rainbow Ribbon Fairies. Do not bring Beauty Palace back.
To shuffle these two games (ONLY if she asks): shuffle_two.py here, not the older scripts. NEVER tell her the order.
Next free: Ages k 674, seed 2474. Fairy Boutique k 483, seed 2371. Rainbow Ribbon Fairies k 569, seed 2369. Tales and Magic k 545, seed 2345. Candy Fairies k 486, seed 2942. Rainbow Ribbons k 42. sw.js cache now my-games-93.
Last RH.make lines: FA_UMBRELLA, RR_ROSECAKE, C1_BIGGUMBALLS, MT_MESSAGE. Boutique: B3_DRESSROOM moved away, so look up the last RH.make line in its fb-21-30.js section.
Tracing steps: ../dec31f/README.md and ../dec31h/README.md. Test with dec17/shots.py (FULL folder paths) and dec22c/keep_test.py. notes.py makes the Hand Off Notes PDF. Next job: read this file first.
