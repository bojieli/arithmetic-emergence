#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" build.py
clang++ -O3 -std=c++17 -ffast-math -Wno-return-type body.cpp -o body
for grid in '.5 .0625 720' '1 .0625 720' '.5 .04 720' '.5 .0625 1120'; do
 pids=()
 for tag in weak mixed pure; do
  "$py" run.py "$tag" $grid & pids+=("$!")
 done
 for p in "${pids[@]}"; do wait "$p"; done
done
