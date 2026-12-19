set -eu
cat coherent.py|ssh cloudml3 'cd /public-tools/r466; cat >coherent.py; OPENBLAS_NUM_THREADS=1 python3 coherent.py'
ssh cloudml3 'cd /public-tools/r466; tar -cf - coh0*.npz'|tar -xf -
