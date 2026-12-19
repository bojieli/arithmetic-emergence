#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type adj.cpp -o adj
"$P" -B src.py
ids=()
for q in l m p;do "$P" -B run.py "$q" & ids+=("$!");done
for id in "${ids[@]}";do wait "$id";done
