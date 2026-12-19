#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -c linear.sha256 frozen.sha256 prediction.sha256 records.sha256
"$py" -B score.py >score.log
