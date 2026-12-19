set -eu
scp -O test.py cloudml2:/public-tools/r522/
mier-connect ssh cloudml2 -- 'cd /public-tools/r522; tail -2 log; OPENBLAS_NUM_THREADS=1 python3 test.py' >score.txt
cat score.txt
