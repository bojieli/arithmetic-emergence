set -eu
cat run.py |ssh cloudml3 'cd /public-tools/r478; cat >run.py; OPENBLAS_NUM_THREADS=1 python3 run.py|tee run.log'
