#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
clang++ -std=c++17 -O3 -ffast-math -mcpu=native clock.cpp -o clock
python -B launch.py |tee launch.log
