#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" makecharge.py
clang++ -O3 -std=c++17 -ffast-math -Wno-return-type charge.cpp -o charge
for grid in '.5 .04'; do
 pids=()
 for tag in weak mixed pure;do
  "$py" charge.py "$tag" $grid & pids+=("$!")
 done
 for p in "${pids[@]}";do wait "$p";done
done
