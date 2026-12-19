set -eu
cat long.py|ssh cloudml3 'cd /public-tools/r466; cat >long.py; OPENBLAS_NUM_THREADS=1 python3 long.py |tee long.log'
