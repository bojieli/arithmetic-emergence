set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for w in .33 .37 .39;do for m in cw mass;do echo "$m $w";done;done|xargs -n2 -P6 sh -c 'python3 core.py "$1" "$2" .5 120 1 2 "$1$2" > "$1$2.log"' _
