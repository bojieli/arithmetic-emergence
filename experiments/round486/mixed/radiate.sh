set -eu
cat radiate.py |ssh cloudml3 'cd /public-tools/r486; cat >radiate.py; OPENBLAS_NUM_THREADS=1 python3 radiate.py' >radiate.txt
