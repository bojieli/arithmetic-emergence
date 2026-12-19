#!/bin/bash
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" cone.py >results.txt
for k in verify increments midpoint tracker witness
do
 "$py" "$k.py" > "$k.txt"
done
clang++ -std=c++17 -O3 plane.cpp -o plane
./plane >plane.txt
