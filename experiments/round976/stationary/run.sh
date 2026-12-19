#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o wave
for mesh in '.5 .04 4' '1 .0625 4' '1 .0625 1' '1 .0625 2' '1 .0625 3'; do
 set -- $mesh
 for tag in weak mixed pure; do "$P" -B wave.py $tag "$1" "$2" 1080 "$3" & done
 wait
done
