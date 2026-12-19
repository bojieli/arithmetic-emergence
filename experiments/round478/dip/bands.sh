set -eu
cat bands.py|ssh cloudml3 'cd /public-tools/r478; cat >bands.py; OPENBLAS_NUM_THREADS=1 python3 bands.py' >bands.txt
