set -eu
ssh cloudml3 'cd /public-tools/r475; tar cf - *.test *.well *.log p13*_first_4.npz' | tar xf -
../../round408/clocks/.venv/bin/python wellscore.py >wellscore.txt
../../round408/clocks/.venv/bin/python event.py >event.txt
ssh cloudml3 'cd /public-tools/r475; tar cf - *.ext' | tar xf -
../../round408/clocks/.venv/bin/python delay.py >delay.txt
../../round408/clocks/.venv/bin/python onset.py >onset.txt
