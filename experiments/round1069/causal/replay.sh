#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
"$P" -B study.py >dense.txt
"$P" -B score.py >scores.txt
for n in audit beat bound witness guarantee mitigate; do
 "$P" -B "$n.py" >"$n.txt"
done
