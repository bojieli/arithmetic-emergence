#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
p=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -c freeze.sha256
shasum -c method.sha256
"$p" -B snapshot.py
"$p" -B score.py > latest.tmp
mv latest.tmp latest.log
cat latest.log
