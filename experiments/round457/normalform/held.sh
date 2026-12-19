set -eu
cat held.py |ssh cloudml3 'cd /public-tools/r457; cat >held.py; OPENBLAS_NUM_THREADS=1 python3 held.py'
ssh cloudml3 'cd /public-tools/r457; tar -cf - solw0.4*.npz w0.4*.npz'|tar -xf -
