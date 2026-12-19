#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c frozen.sha256
shasum -a 256 -c analysis.sha256
cmp overtone.cu ../../round1147/wide/overtone.cu
cmp reduce.py ../../round1147/wide/reduce.py
cmp aperture.py ../../round1147/wide/aperture.py
if test -e returned.sha256;then shasum -a 256 -c returned.sha256;fi
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../../round408/clocks/.venv/bin/python -B score.py >results.log
shasum -a 256 -c inputs.sha256
cat results.log
if grep -q 'complete True' results.log;then
  ../../round408/clocks/.venv/bin/python -B overlap.py >overlap.log
  cat overlap.log
fi
