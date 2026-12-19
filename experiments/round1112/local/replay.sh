#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -c initial.sha256
"$py" -B score.py >scores.txt
for s in extend beat band carrier free;do "$py" -B "$s.py" >"$s.log";done
