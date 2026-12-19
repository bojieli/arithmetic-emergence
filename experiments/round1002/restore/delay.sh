#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B fast.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type delayed.cpp -o delayed
for hold in loaded stripped;do
 pids=()
 for q in m p;do "$P" -B delay.py "$q" "$hold" & pids+=("$!");done
 for id in "${pids[@]}";do wait "$id";done
done
