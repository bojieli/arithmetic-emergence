#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" linear.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type lin.cpp -o lin
lane(){
 local d=$1
 "$py" lin.py 2 .125 "$d" 3
 "$py" lin.py 2 .125 "$d" 4
}
pids=()
for d in 200 240 300;do lane "$d" & pids+=("$!"); done
for m in 3 4;do "$py" lin.py 2 .0625 200 "$m" & pids+=("$!");done
for m in -1 0 1 2;do "$py" run.py 2 .0625 200 "$m" & pids+=("$!");done
for id in "${pids[@]}"; do wait "$id";done
