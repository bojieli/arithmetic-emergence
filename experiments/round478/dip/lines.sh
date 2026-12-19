set -eu
cat lines.py|ssh cloudml3 'cd /public-tools/r478; OPENBLAS_NUM_THREADS=1 python3 -' >lines.txt
