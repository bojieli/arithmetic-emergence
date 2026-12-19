set -eu
scp -O linearity.py cloudml2:/public-tools/r522/
mier-connect ssh cloudml2 -- 'cd /public-tools/r522; OPENBLAS_NUM_THREADS=1 python3 linearity.py' >linearity.txt
cat linearity.txt
