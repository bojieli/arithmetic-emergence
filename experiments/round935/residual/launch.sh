#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type scatter.cpp -o scatter
lane(){
 local D=$1 m=$2
 "$py" run.py 2 .125 "$D" "$m"
 "$py" run.py 1 .125 "$D" "$m"
}
pids=()
for D in 200 240 300;do
 for m in -1 0 1 2;do lane "$D" "$m" & pids+=("$!");done
done
for id in "${pids[@]}"; do wait "$id";done
