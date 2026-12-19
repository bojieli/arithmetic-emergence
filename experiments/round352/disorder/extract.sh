#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range extract.cpp -o "$dir/field"
for n in 1 2 4;do
 d=$(python3 -Bc "print(1/$n)")
 python3 -B blocks.py 30 "$dir/B" 1 "$d"
 "$dir/field" "$dir/B" "$n"
 if [ "$n" = 1 ]; then "$dir/field" "$dir/B" 1 controls >controls.txt; fi
done >patches.txt
