#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" generate.py
clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type slow.cpp -o slow
lane(){
 local tag=$1
 shift
 for s in "$@";do
  "$py" run.py "$s" "$tag" 4 .125 11800
 done
}
for tag in weak mixed pure;do
 lane "$tag" 32 4 12 2 >"$tag"_a.log & 
 lane "$tag" 8 16 24 1 >"$tag"_b.log &
done
wait
