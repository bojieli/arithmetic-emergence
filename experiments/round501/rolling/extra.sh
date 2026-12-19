set -eu
cat extra.py |ssh cloudml3 'cd /public-tools/r501; cat >extra.py; OPENBLAS_NUM_THREADS=1 python3 extra.py |tee extra.log'
ssh cloudml3 'cd /public-tools/r501; tar -cf - *e-06.npz *0.5_0.0125*.npz extra.log' |tar -xf -
