python3 mk2.py || exit 1
for a in "$@"; do python3 trace11.py cfg.json $a & while [ $(jobs -r|wc -l) -ge 2 ]; do sleep .3; done; done; wait
python3 sheet.py "$@"
