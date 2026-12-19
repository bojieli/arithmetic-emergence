#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" build.py
clang++ -O3 -std=c++17 -ffast-math scan.cpp -o scan
for k in $(seq 0 16);do
 pids=()
 for n in 969 990 985;do
  "$py" phase.py "$n" "$k" & pids+=("$!")
 done
 for p in "${pids[@]}";do wait "$p";done
done
