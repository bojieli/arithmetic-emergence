set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for mode in mass cw; do
for grid in '1 200 0.25' '1 200 0.125' '0.5 400 0.25';do echo "$mode $grid";done
done | xargs -P3 -n4 sh -c 'python3 cross.py "$@" > "cross-$1-$2-$4.txt"' _
