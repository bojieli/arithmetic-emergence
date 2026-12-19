#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" halo.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type sub.cpp -o sub
pids=()
for D in 200 240 300;do
 "$py" sub.py 1 .125 "$D" 3 & pids+=("$!")
done
"$py" local.py 1 .0625 200 3 80 0 & pids+=("$!")
"$py" local.py 1 .0625 200 3 0 0 & pids+=("$!")
for id in "${pids[@]}"; do wait "$id";done
"$py" -c 'exec(open("score.py").read().replace("forecast*.npz","sub*.npz"))' >sub.txt
"$py" -c 'exec(open("score.py").read().replace("forecast*.npz","local*.npz"))' >local.txt
