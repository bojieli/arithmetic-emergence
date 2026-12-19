set -eu
scp -O test.py cloudml2:/public-tools/r504/r506.py
mier-connect ssh cloudml2 -- 'cd /public-tools/r504; OPENBLAS_NUM_THREADS=1 python3 r506.py' >scores.txt
cat scores.txt
