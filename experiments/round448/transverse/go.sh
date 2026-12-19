set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for args in 90_.5 90_.25 150_.5 90_.125; do
 python3 run.py ${args%_*} ${args#*_} > out$args 2>&1 &
done
wait
