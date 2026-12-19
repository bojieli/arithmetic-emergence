#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../../round408/clocks/.venv/bin/python -B check.py > results.txt
PYTHONPATH=../../round600/abelian ../../round408/clocks/.venv/bin/python -B enclose.py >> results.txt
