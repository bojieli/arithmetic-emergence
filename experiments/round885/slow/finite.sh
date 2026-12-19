#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p finite
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" gauge.py
clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type gauge.cpp -o gauge
lane(){
 local tag=$1 sig=$2
 for s in 1 8 32 64;do
 "$py" finite.py "$sig" "$s" "$tag" 4 .125 "$((5900+180*s))"
 done
}
pids=()
for tag in mixed weak pure;do
 lane "$tag" 1 >"$tag"_plus.log & pids+=("$!")
 lane "$tag" -1 >"$tag"_minus.log & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
