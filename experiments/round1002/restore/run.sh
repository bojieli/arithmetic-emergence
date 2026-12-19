#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B prepare.py
clang++ -O3 -mcpu=native -ffast-math -std=c++17 -Wno-return-type long.cpp -o long
for dt in .0625 .04;do
 pids=()
 for q in l m p;do for h in loaded stripped;do "$P" -B simulate.py "$q" "$h" "$dt" & pids+=("$!");done;done
 for id in "${pids[@]}";do wait "$id";done
done
