set -eu
cp ../r466/strong_*_4.npz .
OPENBLAS_NUM_THREADS=1 PYTHONPATH=../r466 python3 strongprep.py
for d in y w;do
 ./test positive.bin $d rev 1e-6 .05 .5 200 200 0 > positive$d.txt &
done
wait
for group in '0.391 0.3882 0.3853364' '0.38 0.375 0.37';do
 for w in $group; do for d in y w;do
 ./test s$w.bin $d orig 1e-6 .05 1 1600 200 0 > s$w$d.txt &
 done;done
 wait
done
