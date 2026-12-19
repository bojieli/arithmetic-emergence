#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type adj.cpp -o adj
"$P" -B source.py | tee source.txt
for q in l m p;do "$P" -B run.py "$q" & done
wait
