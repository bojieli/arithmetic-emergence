#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"${PYTHON:-../../round408/clocks/.venv/bin/python}" -B check.py > check.log
cat check.log
"${PYTHON:-../../round408/clocks/.venv/bin/python}" -B scan.py > scan.log
