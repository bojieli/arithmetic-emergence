#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range energy.cpp -o "$dir/energy"
dd if=/dev/zero of="$dir/blank" bs=1280000 count=1 2>/dev/null
for r in 1 0;do
 python3 -B blocks.py "$r" "$dir/tables"
 "$dir/energy" "$r" "$dir/tables" "$dir/blank" > "raw$r.txt"
done
