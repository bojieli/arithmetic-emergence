set -eu
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
printf '200 .25\n400 .25\n200 .125\n'|xargs -n2 -P3 sh -c 'python3 matching.py "$@" > "matching-$1-$2.txt"' _
