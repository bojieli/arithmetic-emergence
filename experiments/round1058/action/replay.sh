#!/bin/bash
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" test.py > score.txt
for k in bound extra detector arithmetic edges delta predict transfer
do
  "$py" "$k.py" > "$k.txt"
done
shasum -a 256 -c freeze.sha256
clang++ -std=c++17 -O3 wave.cpp -o wave
./wave > wave.txt
