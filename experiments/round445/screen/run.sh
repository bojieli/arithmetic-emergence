set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for pair in 'mass 1' 'mass 0' 'cw 1' 'mass 0.5' 'cw 0.5';do
 set -- $pair
 for mesh in '100 0.25' '200 0.25' '100 0.125';do
    echo "$pair $mesh"
 done
done | xargs -P5 -n4 sh -c 'python3 screen.py "$@" > "$1-$2-$3-$4.txt"' _
