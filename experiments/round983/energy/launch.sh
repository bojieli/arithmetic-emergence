#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" build.py
clang++ -O3 -std=c++17 -ffast-math -Wno-return-type body.cpp -o body
for grid in '.5 .04' '1 .04' '.5 .02'; do
 for w in 300 450 600; do
  pids=()
  for tag in weak mixed pure; do
    "$py" run.py "$tag" $grid "$w" & pids+=("$!")
  done
  for p in "${pids[@]}";do wait "$p";done
 done
done
