set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for args in .34_.05_1e-6 .34_.05_5e-7 .34_.025_1e-6 .30_.05_1e-6; do
 python3 nonlinear.py 90 .5 $(echo $args|tr _ ' ') > nout$args 2>&1 &
done
wait
