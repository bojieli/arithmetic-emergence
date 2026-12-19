set -eu
scp -O cuts.py cloudml2:/public-tools/r510/
mier-connect ssh cloudml2 -- 'cd /public-tools/r510; OPENBLAS_NUM_THREADS=1 python3 cuts.py' >cuts.txt
cat cuts.txt
