#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
"$py" sparse.py >sparse.txt
"$py" dense.py >dense.txt
cat sparse.txt dense.txt
