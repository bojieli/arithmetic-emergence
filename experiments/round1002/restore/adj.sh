#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B adjbuild.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type adj.cpp -o adj
"$P" -B localobs.py
for q in l m p;do "$P" -B adj.py "$q" & ids+=("$!");done
for id in "${ids[@]}";do wait "$id";done
