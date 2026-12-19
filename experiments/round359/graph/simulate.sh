#!/bin/bash
set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B basis.py
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range main.cpp -o model
mkdir -p output
for L in 20 10;do
 for D in 5 4 3 2;do
  if [ "$L$D" = 205 ];then continue;fi
  for s in 4 8;do
   for seed in {35901..35904};do echo "$D $L $s $seed";done
  done
 done
done | xargs -n4 -P8 bash -c './model "$@" > output/"$1-$2-$3-$4.txt"' _
cat output/*.txt > raw.txt
