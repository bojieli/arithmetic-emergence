#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type finite.cpp -o finite
pids=()
for R in -10 24 48 80;do
 for a in 1 -1; do
 "$py" run.py 1 .125 200 0 80 0 "$R" "$a" & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
pids=()
for R in -10 24 48 80;do
 for a in 1 .01; do
 "$py" run.py 2 .125 200 0 80 0 "$R" "$a" & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
