set -eu
cat match.py|ssh cloudml3 'cd /public-tools/r466; cat >match.py; OPENBLAS_NUM_THREADS=1 python3 match.py|tee match.log'
