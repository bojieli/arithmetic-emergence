#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type mask.cpp -o mask
pids=()
for D in 200 240 300;do
 for opt in '0 0' '3 80' '3 0';do
  "$py" run.py 1 .125 "$D" $opt 0 48 & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
