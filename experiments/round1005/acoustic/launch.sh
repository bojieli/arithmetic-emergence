#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for code in 0101 01001 01101 011001;do
 "$py" cell.py "$code" >"$code.txt" &
done
wait
for code in seq2 seq4 seq8 seq12; do
 /usr/bin/time -l "$py" cell.py "$code" >"$code.txt" 2>"$code.time"
done
