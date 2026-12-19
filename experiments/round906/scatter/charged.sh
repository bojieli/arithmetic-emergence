#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" full.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type charged.cpp -o charged
pids=()
for D in 200 240 300;do
 "$py" charged.py 1 .125 "$D" 3 & pids+=("$!")
done
for code in 0 1 2;do
 "$py" charged.py 1 .125 200 "$code" & pids+=("$!")
done
for id in "${pids[@]}"; do wait "$id";done
"$py" -c 'exec(open("score.py").read().replace("forecast*.npz","charged*.npz"))' >charged.txt
