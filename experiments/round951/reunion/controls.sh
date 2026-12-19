#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" controls.py
pids=()
for ell in 1 5;do
 mkdir -p l$ell
 clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type l$ell.cpp -o wave$ell
 for tag in weak mixed pure;do
 "$py" l$ell.py "$tag" 1 .125 1000 & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
