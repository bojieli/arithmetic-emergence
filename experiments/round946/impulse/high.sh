#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
mkdir -p high
"$py" higher.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type higher.cpp -o higher
pids=()
for tag in weak mixed pure;do
 for grid in '1 .125' '.5 .0625'; do
  "$py" high.py "$tag" $grid 720 & pids+=("$!")
 done
 "$py" run.py "$tag" 1 .125 1520 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
