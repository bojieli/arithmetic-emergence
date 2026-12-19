#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" flux.py
clang++ -O3 -std=c++17 -ffast-math -Wno-return-type flux.cpp -o flux
for grid in '.5 .04 720' '.5 .02 720'; do
 pids=()
 for tag in weak mixed pure; do
  "$py" runflux.py "$tag" $grid & pids+=("$!")
 done
 for p in "${pids[@]}"; do wait "$p"; done
done
