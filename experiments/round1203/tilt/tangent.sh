#!/bin/bash
set -eu
cd "$(dirname "$0")"
clang++ -std=c++17 -mcpu=native -O3 tangent.cpp -o tangent
for h in .25 .125;do
 for k in 1 2;do
  for e in 0 1; do
   for m in 0 1;do ./tangent $k $m $e $h data/tilt${k}_2.bin >data/lin_${k}_${m}_${e}_$h.dat;done
  done
 done
done
