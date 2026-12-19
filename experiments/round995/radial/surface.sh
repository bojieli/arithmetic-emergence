#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" boundary.py
clang++ -O3 -ffast-math -Wno-return-type -std=c++17 surface.cpp -o surface
for args in '.5 .04 main' '.5 .04 compact' '.5 .02 main'; do
 pids=()
 for tag in weak mixed pure;do
  "$py" surface.py "$tag" $args & pids+=("$!")
 done
 for p in "${pids[@]}";do wait "$p";done
done
