set -eu
for pair in pm pp;do PAIR=$pair ../../round408/clocks/.venv/bin/python wave.py 1 .0625 240 >${pair}half.log & done
wait
