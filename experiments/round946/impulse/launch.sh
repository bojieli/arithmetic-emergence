#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type impulse.cpp -o impulse
pids=()
for tag in weak mixed pure;do
 for grid in '1 .125' '2 .125' '1 .0625' '.5 .0625'; do
  "$py" run.py "$tag" $grid 720 & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
