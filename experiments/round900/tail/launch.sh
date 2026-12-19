#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" build.py
clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type tail.cpp -o tail
lane(){
 local tag=$1
 shift
 for s in "$@";do
  "$py" run.py 160 40 30000 145 "$s" "$tag" 4 .125 "$((5900+180*s))"
 done
}
pids=()
for tag in mixed pure weak;do
 lane "$tag" 1 12 32 & pids+=("$!")
 lane "$tag" 4 64 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
