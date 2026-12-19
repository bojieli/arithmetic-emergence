set -eu
g++ -O3 -ffast-math -march=native recal.cpp -o recal
for edge in 200 -200; do
 for m in 0 0.36; do
  for k in 0.15 0.7; do
   ./recal .5 .1 0 init1.0_0.5_0.bin $edge 1200 $m $k >cal_fix_${m}_${k}_${edge}.txt
  done
 done
done
for edge in 200 -200 800; do
 ./recal .5 .05 0 init1.0_0.5_0.bin $edge 5000 .36 .15 >cal_fix_slow_${edge}.txt
done
