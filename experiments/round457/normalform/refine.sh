set -eu
cat refine.py | ssh cloudml3 'cd /public-tools/r457; cat >refine.py; OPENBLAS_NUM_THREADS=1 python3 refine.py'
ssh cloudml3 'cd /public-tools/r457; tar -cf - fine*.npz'|tar -xf -
