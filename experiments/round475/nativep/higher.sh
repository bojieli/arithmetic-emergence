export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for p in 5 7 11 13; do python3 higher.py $p 0 .2 160 6 >high$p.log 2>&1 & done
wait
