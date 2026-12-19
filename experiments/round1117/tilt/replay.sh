#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
grep -v ' rest.bin$' freeze.sha256|shasum -c -
grep ' rest.bin$' freeze.sha256 | (cd ../../round1115/cauchy && shasum -c -)
shasum -c beat.sha256
shasum -c records.sha256
"$py" -B continuum.py >continuum.log
"$py" -B score.py --check >finite.log
"$py" -B score.py >latest.log
"$py" -B audit.py >audit.log
"$py" -B dispersion.py >dispersion.log
