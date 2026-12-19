#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
if [ "${STATIC:-0}" = 1 ];then
 for step in profiles poles follow secondary control extend alternate endpoint odd; do python "$step.py" >"$step.txt";done
fi
python weaklimit.py >weaklimit.txt
python summarize.py >summary.txt
python rows.py >rows.txt
python tail.py >tail.txt
