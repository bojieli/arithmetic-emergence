#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
"$py" extra.py
"$py" controls.py
clang++ -O3 -std=c++17 -ffast-math variant.cpp -o variant
for m in restored coord; do
 pids=()
 for n in 969 990 985; do "$py" variant.py "$n" "$m" & pids+=("$!");done
 for p in "${pids[@]}";do wait "$p";done
done
