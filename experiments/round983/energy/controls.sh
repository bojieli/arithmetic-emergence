#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" control.py
clang++ -O3 -std=c++17 -ffast-math -Wno-return-type ctrl.cpp -o ctrl
for w in 150 300 450;do
 for mode in delay coast; do
  pids=()
  for tag in weak mixed pure; do
    "$py" ctrl.py "$tag" .5 .04 "$w" "$mode" & pids+=("$!")
  done
  for p in "${pids[@]}";do wait "$p";done
 done
done
