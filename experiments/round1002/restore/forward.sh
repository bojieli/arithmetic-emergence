#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B fwbuild.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type ../../round999/common/forward.cpp -o forward
pids=()
for q in l m p;do "$P" -B forward.py "$q" & pids+=("$!");done
for id in "${pids[@]}";do wait "$id";done
