set -eu
export OPENBLAS_NUM_THREADS=1
PY=../../round408/clocks/.venv/bin/python
"$PY" cuts.py >cuts.txt
"$PY" bounds.py >bounds.txt
