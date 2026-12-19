set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r510; OPENBLAS_NUM_THREADS=1 python3 sepscore.py' >separate.txt
cat separate.txt
