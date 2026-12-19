#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range mark.cpp -o "$dir/field"
python3 -B ../../round352/disorder/blocks.py 30 "$dir/P"
for s in 1 4;do
 d=$(python3 -Bc "print(1/$s)")
 python3 -B ../../round352/disorder/blocks.py 30 "$dir/B" 1 "$d"
 "$dir/field" "$dir/P" "$dir/B" "$s" > "mark$s.txt"
done
