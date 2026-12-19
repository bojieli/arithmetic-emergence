set -eu
cat export.py |ssh cloudml3 'cd /public-tools/r466; cat >export.py; OPENBLAS_NUM_THREADS=1 python3 export.py'
sh fetch.sh
