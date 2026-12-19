#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range trace.cpp -o "$dir/field"
python3 -B ../../round352/disorder/blocks.py 30 "$dir/P"
for s in 1 4;do
 d=$(python3 -Bc "print(1/$s)")
 python3 -B ../../round352/disorder/blocks.py 30 "$dir/B" 1 "$d"
 "$dir/field" "$dir/P" "$dir/B" "$s" > "$dir/data$s.txt"
 python3 -B score.py "$dir/data$s.txt" "$s"
done
./mark.sh
shasum -a 256 -c outputs.sha256
