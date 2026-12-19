set -eu
cat signed.py | ssh cloudml3 "cat >/public-tools/r457/signed.py"
ssh cloudml3 'cd /public-tools/r457; OPENBLAS_NUM_THREADS=1 python3 signed.py'
ssh cloudml3 'cd /public-tools/r457; tar -cf - s1*.npz'|tar -xf -
