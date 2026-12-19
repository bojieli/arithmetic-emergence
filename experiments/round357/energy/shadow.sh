#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range shadow.cpp -o "$dir/test"
python3 -B ../../round352/disorder/blocks.py 20 "$dir/P"
for n in 1 2 4 8 16;do
 d=$(python3 -Bc "print(1/$n)")
 python3 -B ../../round352/disorder/blocks.py 20 "$dir/U" 1 "$d" energy
 "$dir/test" "$dir/P" "$dir/U" "$n"
done >shadow.txt
