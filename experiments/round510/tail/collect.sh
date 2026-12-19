set -eu
scp -O analyze.py cloudml2:/public-tools/r510/
mier-connect ssh cloudml2 -- 'cd /public-tools/r510; tail -3 log; OPENBLAS_NUM_THREADS=1 python3 analyze.py' >scores.txt
cat scores.txt
