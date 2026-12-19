#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" nohalo.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type nohalo.cpp -o nohalo
pids=()
for D in 200 240 300;do
 "$py" nohalorun.py 1 .125 "$D" 3 & pids+=("$!")
done
for id in "${pids[@]}"; do wait "$id";done
"$py" -c 'exec(open("score.py").read().replace("forecast*.npz","nohalo*.npz"))' >nohalo.txt
