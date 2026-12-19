set -eu
cat far.py|ssh cloudml3 'cd /public-tools/r466; cat >far.py; OPENBLAS_NUM_THREADS=1 python3 far.py|tee far.log'
ssh cloudml3 'cd /public-tools/r466; tar -cf - far_*.npz half_*.npz'|tar -xf -
