import json
from crops_boxes import B
import extra
O=dict(slit=0,hairmin=9,minlen=11,speck=11,hr=10,fr=5,gap=12,th=175)
json.dump({k:{'src':k+'.png',**O,**extra.X[k]} for k in B},open('cfg.json','w'))
