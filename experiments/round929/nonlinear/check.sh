#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type ../../round927/parity/mask.cpp -o mask
pids=()
for R in -10 24 48 80; do
 "$py" recv.py 1 .0625 200 0 80 0 "$R" 1 mixed & pids+=("$!")
 "$py" run.py 2 .125 200 0 80 0 "$R" .0001 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
pids=()
for R in -10 24 48 80;do
 "$py" ../../round927/parity/run.py 2 .125 200 0 80 0 "$R" & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
