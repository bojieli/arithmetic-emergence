#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../../round408/clocks/.venv/bin/python -B launch.py > launch.log
shasum -a 256 -c launch.sha256
cat launch.log
