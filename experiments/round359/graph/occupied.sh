#!/bin/bash
set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B basis.py
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range main.cpp -o model
mkdir -p occupied
for L in 30 20;do
 for D in 4 3 2;do
  for seed in {35901..35904};do echo "$D $L 8 $seed 3";done
 done
done | xargs -n5 -P8 bash -c './model "$@" > "occupied/$1-$2-$4.txt"' _
cat occupied/*.txt > matched.txt
