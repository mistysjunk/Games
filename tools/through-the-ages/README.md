# Through the Ages drawing tools (Dec 8 2026)
How Claude turns Misty's ChatGPT black-line pictures into Ribbon Hunt drawings (140 lines, 7 tricky).
1. `python3 trace.py picture.png tN.json` - traces the picture into 133 lines (needs scikit-image, scikit-learn, Pillow).
2. `python3 render.py tN.json check.png` - draws the traced lines to compare with the picture.
3. Add the drawing to `drawings.json`, then `python3 build.py drawings.json ta-section.js` (uses the library part of a Fairy Boutique drawing section, saved as /tmp/sec2130.js from fairy-boutique.html's `fb-21-30.js` script).
4. Put the section into ribbon-hunt-through-the-ages.html and add the drawing to the `ta-chapters.js` list (ids ta-..., k 501 and up).
