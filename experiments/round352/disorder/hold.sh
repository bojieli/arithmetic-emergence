#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range hold.cpp -o "$dir/field"
for n in 25 30 40; do
 for r in 1 0;do
  python3 -B blocks.py "$n" "$dir/B" "$r"
  "$dir/field" "$n" "$dir/B" "$r" 1 > "hold${n}_$r.txt"
 done
done
