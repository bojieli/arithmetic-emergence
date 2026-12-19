set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=16
python3 energy.py
g++ -O3 -march=native -fopenmp energy.cpp -o energy
for b in 1 .25; do
 for mode in twist constant gapless; do
  n=$mode$b
  ./energy 600 25 4.5 9 $n.p ${n}_9.en $b
 done
done
python3 contain.py >contain.txt
