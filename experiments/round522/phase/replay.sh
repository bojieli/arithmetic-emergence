set -eu
scp -O replay.py cloudml2:/public-tools/r522/
mier-connect ssh cloudml2 -- 'cd /public-tools/r522; OPENBLAS_NUM_THREADS=1 python3 replay.py' >replay.txt
cat replay.txt
