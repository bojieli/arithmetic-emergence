#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o wave
pids=()
for tag in weak mixed pure; do
 for spec in '1 .125' '.5 .0625' '.5 .04';do
 "$py" run.py "$tag" $spec 1000 & pids+=("$!")
 done
done
for id in "${pids[@]}";do wait "$id";done
