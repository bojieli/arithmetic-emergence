#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" sensitivity.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type control.cpp -o control
pids=()
for R in 24 80;do
 "$py" run.py 1 .125 200 0 0 0 "$R" & pids+=("$!")
 "$py" run.py 1 .125 200 3 80 0 "$R" & pids+=("$!")
done
for model in 1 2;do
 "$py" control.py 1 .125 200 0 0 0 48 "$model" & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
