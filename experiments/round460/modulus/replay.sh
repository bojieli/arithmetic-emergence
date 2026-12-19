#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
for p in zero finite torque escape second large; do
   ../../round408/clocks/.venv/bin/python "$p.py" > "$p.check"
   diff -u "$p.txt" "$p.check"
   unlink "$p.check"
done
