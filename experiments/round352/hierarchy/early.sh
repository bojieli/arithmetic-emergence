#!/bin/sh
set -eu
cd "$(dirname "$0")"
exe=$(mktemp)
trap 'rm -f "$exe"' EXIT
c++ -O3 -std=c++17 evolve.cpp -o "$exe"
for t in 800 1000 1250 1600 2200 3200; do
 for dir in 1 -1;do
  "$exe" "$dir" 0 0 1.25 1 6000 4000 "$t" 550 0 >"train$t-$dir.dat"
 done
done
python3 -B early.py
