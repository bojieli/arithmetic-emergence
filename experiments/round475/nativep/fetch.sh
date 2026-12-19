set -eu
ssh cloudml3 'cd /public-tools/r475; tar cf - *.dat *.chan *.log p*_0.9493895_0.1_160_4.npz' | tar xf -
../../round408/clocks/.venv/bin/python score.py >score.txt
../../round408/clocks/.venv/bin/python chscore.py >chscore.txt
