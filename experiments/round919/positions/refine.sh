set -eu
export AMP=1
for d in 200 240 300;do ../../round408/clocks/.venv/bin/python run.py 1 .0625 $d mixed & done
wait
../../round408/clocks/.venv/bin/python run.py .5 .0625 200 mixed
