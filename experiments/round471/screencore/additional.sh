set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
(for w in .394591845 .407; do for n in 6 8;do echo mass $w .25 120 $n high$n;done;done
echo cw .33 .25 120 6 c6
echo cw .33 .25 120 8 c8
echo mass .37 .25 120 8 m8
echo cw .33 .5 240 6 far6
echo iso mass dmass.5-120-6 .37
echo iso cw dcw.5-120-6 .33
echo iso cw dcw.5-120-6 .37) | xargs -P4 -L1 sh -c 'python3 additional.py "$@" > "a$1-$2-$3-$4-$5.log"' _
