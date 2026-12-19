#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -c frozen.sha256 records.sha256
"$py" -B score.py >score.log
if test -e ../../round1123/timestep/compact/rest.npz; then "$py" -B score.py --reference >reference.log; fi
"$py" -B tracks.py >track.log
shasum -c early.sha256
"$py" -B early.py --test >early-test.log
