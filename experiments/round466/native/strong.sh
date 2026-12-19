set -eu
cat strong.py |ssh cloudml3 'cd /public-tools/r466; cat >strong.py; OPENBLAS_NUM_THREADS=1 python3 strong.py |tee strong.log'
ssh cloudml3 'cd /public-tools/r466; tar -cf - strong.log strong*4.npz d_strong*.npz'|tar -xf -
