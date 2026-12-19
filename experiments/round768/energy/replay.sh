#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONPATH=../../round764/composition
../../round408/clocks/.venv/bin/python -B check.py > results.txt
../../round408/clocks/.venv/bin/python -B compare.py >> results.txt
../../round408/clocks/.venv/bin/python -B escape.py >> results.txt
c++ -O3 -std=c++17 radial.cpp -o radial
trap 'rm -f radial' EXIT
../../round408/clocks/.venv/bin/python -B radial.py >> results.txt
