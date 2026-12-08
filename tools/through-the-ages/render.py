import sys, json, colorsys
from PIL import Image, ImageDraw
d = json.load(open(sys.argv[1])); out = sys.argv[2]
S = 8
im = Image.new("RGB", (int(128 * S), int(86 * S)), "white"); dr = ImageDraw.Draw(im)
for k, (thin, ps) in enumerate(d["lines"]):
    col = tuple(int(c * 255) for c in colorsys.hsv_to_rgb((k * 0.618) % 1, 0.9, 0.75)) if len(sys.argv) > 3 else (0, 0, 0)
    for p in ps:
        dr.line([((x + 14) * S, (y - 7.33) * S) for x, y in p], fill=col, width=1 if thin else 2)
im.save(out)
