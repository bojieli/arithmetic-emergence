#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range run.cpp -o "$dir/field"
for n in 10 20 30; do
 python3 -B blocks.py "$n" "$dir/B"
 if [ "$n" = 10 ]; then "$dir/field" "$n" "$dir/B" impulse | python3 -B impulse.py >impulse.txt; fi
 "$dir/field" "$n" "$dir/B" > "runs$n.txt"
done
