set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
(for m in mass cw;do for n in 4 6; do echo "$m .5 120 $n";done;done; echo mass .25 120 6; echo mass .5 240 6) |xargs -n4 -P5 sh -c 'tag=d$1$2-$3-$4;python3 desc.py "$@" "$tag" > "$tag.log"' _
