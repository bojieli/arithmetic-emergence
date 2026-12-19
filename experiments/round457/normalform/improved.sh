set -eu
cat improved.py|ssh cloudml3 'cd /public-tools/r457; cat >improved.py; OPENBLAS_NUM_THREADS=1 python3 improved.py'
ssh cloudml3 'cd /public-tools/r457; tar -cf - i1*.npz'|tar -xf -
