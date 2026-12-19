#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type scatter.cpp -o scatter
pids=()
for D in 200 240 300;do
 for hd in '2 .25' '1 .125';do
  "$py" run.py $hd "$D" & pids+=("$!")
 done
done
for id in "${pids[@]}"; do wait "$id";done
