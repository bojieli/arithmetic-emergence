#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
clang++ -O3 -std=c++17 -mcpu=native -ffast-math -Wno-return-type moments.cpp -o moments
pids=()
for tag in mixed weak pure;do
 "$py" moments.py "$tag" 2 .125 8640 & pids+=("$!")
 "$py" moments.py "$tag" 4 .125 8640 & pids+=("$!")
 "$py" moments.py "$tag" 4 .0625 8640 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
