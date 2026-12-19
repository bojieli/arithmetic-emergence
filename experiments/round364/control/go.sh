set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=16
python3 prepare.py
g++ -O3 -march=native -fopenmp kernel.cpp -o solve
: >run.sh
for b in 1 .25; do
 for mode in twist constant gapless; do
  n=$mode$b
  python3 build.py 600 25 1 0 4.5 $n.p $mode $b
  for t in 7 9; do
   ./solve 600 25 4.5 $t $n.p ${n}_$t.bin $b
   echo run_case 600 25 1 0 4.5 $t ${n}_$t >>run.sh
  done
 done
done
python3 ../exterior/score.py >scores.txt
