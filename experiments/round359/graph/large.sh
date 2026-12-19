#!/bin/bash
set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B basis.py
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range main.cpp -o model
mkdir -p large
for D in 4 3 2;do
 for seed in {35901..35904};do
  for p in 1 2;do echo "$D 30 8 $seed $p";done
 done
done | xargs -n5 -P8 bash -c './model "$@" > "large/$1-$4-$5.txt"' _
cat large/*.txt > larger.txt
