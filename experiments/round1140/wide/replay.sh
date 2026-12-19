#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c frozen.sha256
shasum -a 256 -c analysis.sha256
../../round408/clocks/.venv/bin/python -B audit.py >audit.log
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../../round408/clocks/.venv/bin/python -B score.py >results.log
shasum -a 256 -c inputs.sha256
cat results.log
if test -f compact/wide-sampling.npz;then
  shasum -a 256 -c returned.sha256
  ../../round408/clocks/.venv/bin/python -B supplemental.py >supplemental.log
  cat supplemental.log
fi
