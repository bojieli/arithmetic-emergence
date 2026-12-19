#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
"$py" -B prepare.py >prepare.log
shasum -a 256 -c frozen.sha256
shasum -a 256 -c fine.sha256
shasum -a 256 -c returned.sha256
(cd fine && shasum -a 256 -c returned.sha256)
"$py" -B audit.py >audit.log
"$py" -B reference.py
"$py" -B score.py >score.log
cat audit.log score.log
