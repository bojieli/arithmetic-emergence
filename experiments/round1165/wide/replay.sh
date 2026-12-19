#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
shasum -a 256 -c frozen.sha256
shasum -a 256 -c data.sha256
clang++ -std=c++17 -O3 solve.cpp -o solve
for pair in 'compare results' 'calibration calibration' 'witness witness' 'offset offset' 'shift shift' 'margin margin';do
 read -r script log <<<"$pair"
 "$py" "$script.py" >"$log.log"
done
