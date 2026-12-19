#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" mask.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type local.cpp -o local
pids=()
for D in 200 240 300;do
 "$py" local.py 1 .125 "$D" 3 80 0 & pids+=("$!")
 "$py" local.py 1 .125 "$D" 3 0 80 & pids+=("$!")
done
for R in 48 120 160 200;do
 "$py" local.py 1 .125 200 3 "$R" 0 & pids+=("$!")
done
for id in "${pids[@]}"; do wait "$id";done
"$py" -c 'exec(open("score.py").read().replace("forecast*.npz","local*.npz"))' >local.txt
