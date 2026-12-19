set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for pair in 'mass 1' 'mass 0' 'cw 1' 'mass 0.5' 'cw 0.5';do echo "$pair";done | xargs -P5 -n2 sh -c 'python3 refine.py "$@" > "refine-$1-$2.txt"' _
