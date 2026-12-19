set -eu
cat score.py |ssh cloudml3 'cd /public-tools/r478; cat >score.py; OPENBLAS_NUM_THREADS=1 python3 score.py' >score.txt
