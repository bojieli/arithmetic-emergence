#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -c frozen.sha256 data.sha256
cmp overtone.cu ../../round1171/holdout/overtone.cu
"$py" -B nominal.py >results.log
"$py" -B diagnostics.py >diagnostics.log
"$py" -B timing.py >timing.log
