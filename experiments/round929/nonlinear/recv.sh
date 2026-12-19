#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" receiver.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type receiver.cpp -o receiver
pids=()
for R in -10 24 48 80;do
 for tag in mixed pure;do
 "$py" recv.py 1 .125 200 0 80 0 "$R" 1 "$tag" & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
pids=()
for R in -10 24 48 80;do
 for cut in 0 120;do
 "$py" recv.py 2 .125 200 0 "$cut" 0 "$R" 1 mixed & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
