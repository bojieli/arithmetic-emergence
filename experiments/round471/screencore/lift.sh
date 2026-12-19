set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for w in .37 .394591845 .407;do for n in 3 4; do echo "$w $n";done;done|xargs -n2 -P6 sh -c 'tag=l$1-$2;python3 lift.py mass "$1" .5 120 "$2" "$tag" > "$tag.log"' _
