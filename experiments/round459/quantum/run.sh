set -eu
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in base.py screen.py cell.py cw-1.0-200.0-0.25.npz cw-1.0-400.0-0.25.npz cw-1.0-200.0-0.125.npz;do cp "${1:-../r445}/$name" .;done
printf '200 .25\n400 .25\n200 .125\n'|xargs -n2 -P3 sh -c 'python3 loop.py "$@" > "loop-$1-$2.txt"' _
