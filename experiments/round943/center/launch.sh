#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" radial.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type rad.cpp -o rad
pids=()
for spec in '1 .125' '1 .0625' '.5 .0625' '2 .125';do
 "$py" make.py $spec 200 mixed & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
