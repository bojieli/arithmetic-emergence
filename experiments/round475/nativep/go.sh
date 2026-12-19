export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for p in 5 7 11 13;do python3 run.py $p "$@" >run_${p}_$1_$2_$3.log 2>&1 & done
wait
