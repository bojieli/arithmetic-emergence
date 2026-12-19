#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B generate.py
for x in jet site;do clang++ -O3 -std=c++17 -ffast-math -mcpu=native "$x.cpp" -o "$x";done
python -B runs.py |tee launch.log
