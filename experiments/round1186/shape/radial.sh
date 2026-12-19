#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
clang++ -std=c++17 -O3 -mcpu=native -ffast-math radial.cpp -o radial
python -B radial.py |tee radial.log
