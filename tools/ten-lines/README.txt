10-line copies for the Rainbow Ribbons "Fairies" chapter (started Dec 13, 2026)
- The original 140-line drawings in Fairy Boutique, Candy Fairies and Rainbow Ribbon Fairies are NOT changed. These are added copies.
- Get a drawing's lines: open the game page in a browser and run RH.make["B3_LIPSTICK"]() (the "make" name is on each drawing in RH.CHAPTERS); save the result as JSON.
- Run: python3 ten_lines.py B3_LIPSTICK.json RRF_LIPSTICK.json 5   (last number = how many lines; Dec 13 she chose 5. Every visible piece kept, regrouped with hidden joins, no tricky lines)
- Paste into rainbow-ribbons.html as RH.art.RRF_... in the rrf-fairies script, and add it to the end of the "Fairies" chapter with a new id (rrf-...).
- Done so far: The Giant Jewelled Lipstick (rrf-lipstick), 5 lines.
- Dec 13: traced pictures: python3 trace.py picture.png out.json, then ten_lines.py out.json art.json 5. First one: The Daydreaming Flower Fairy (rrf-daydream), from her simpler ChatGPT picture.
- Dec 13: The Little Lipstick Fairy (rrf-lipstick-fairy), 5 lines, from her bold simple ChatGPT picture (trace.py min bit 12). Simple bold pictures work best.
- Dec 13: added The Record Player Dance (rrf-record), The Showgirl Diamond Fairies (rrf-showgirl), The Bow Perfume Fairy (rrf-bowperfume), 5 lines each, from her simple ChatGPT pictures.
- Dec 13: all 19 original Rainbow Ribbons pictures are now 5 lines (the 7- and 10-line ones regrouped in rr-five-lines.js; same ids).
