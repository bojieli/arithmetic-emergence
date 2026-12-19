set -eu
g++ -march=native -O3 -ffast-math evol.cpp -o evol
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 initial.py >initial.txt
for mode in cw mass; do
 for om in 33 37;do
 ./evol $mode $om .05 1e-6 > run$mode$om.txt &
 done
done
./evol mass 37 .025 5e-7 > fine37.txt &
./evol mass 33 .025 5e-7 > fine33.txt &
wait
