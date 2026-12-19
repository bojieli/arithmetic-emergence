#!/bin/bash
set -eu
clang++ -O3 -ffast-math -std=c++17 coord.cpp -o coord
pids=()
for n in 969 990 985;do
 ../../round408/clocks/.venv/bin/python runcoord.py "$n" & pids+=("$!")
done
for p in "${pids[@]}";do wait "$p";done
