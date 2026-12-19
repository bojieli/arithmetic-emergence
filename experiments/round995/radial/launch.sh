#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" build.py
clang++ -O3 -ffast-math -Wno-return-type -std=c++17 solve.cpp -o solve
for args in '.5 .04 main' '.5 .02 main' '.5 .04 trim' '1 .04 main'; do
 pids=()
 for tag in weak mixed pure;do
  "$py" run.py "$tag" $args & pids+=("$!")
 done
 for p in "${pids[@]}";do wait "$p";done
done
