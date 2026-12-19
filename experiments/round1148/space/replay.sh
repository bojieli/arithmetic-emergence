#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -c frozen.sha256 records.sha256
"$py" -B check.py >check.log
"$py" -B order.py >order.log
shasum -c holdout.sha256
"$py" -B holdout.py --verify >holdout.log
"$py" -B segments.py >segments.log
