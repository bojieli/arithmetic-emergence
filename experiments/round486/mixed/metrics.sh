set -eu
cat metrics.py |ssh cloudml3 'cd /public-tools/r486; cat >metrics.py; OPENBLAS_NUM_THREADS=1 python3 metrics.py' >metrics.txt
