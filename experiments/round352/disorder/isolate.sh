#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
for m in hold isolate;do
 clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range "$m.cpp" -o "$dir/$m"
done
python3 -B blocks.py 30 "$dir/P"
for t in 1 2 4;do
 d=$(python3 -Bc "print(1/$t)")
 python3 -B blocks.py 30 "$dir/B" 1 "$d" energy
 "$dir/isolate" "$dir/P" "$dir/B" "$t" >"iso$t.txt"
 if [ "$t" != 1 ];then
  python3 -B blocks.py 30 "$dir/B" 1 "$d"
  "$dir/hold" 30 "$dir/B" 1 "$t" 12 320 >"refine$t.txt"
 fi
done
