#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
clang++ -O3 -ffast-math -mcpu=native -std=c++17 linear.cpp -o linear
python -B runs.py |tee launch.log
