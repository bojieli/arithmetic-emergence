#!/bin/bash
set -eu
clang++ -O3 -ffast-math -std=c++17 energy.cpp -o energy
pids=()
for n in 969 990 985;do
 ../../round408/clocks/.venv/bin/python run.py "$n" & pids+=("$!")
done
for p in "${pids[@]}";do wait "$p";done
