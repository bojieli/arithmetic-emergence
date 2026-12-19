#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" charge.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type charge.cpp -o charge
pids=()
for d in 200 240 300;do
 for m in -1 1;do "$py" charged.py 1 .125 "$d" "$m" & pids+=("$!");done
done
for id in "${pids[@]}"; do wait "$id";done
