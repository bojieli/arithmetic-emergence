set -eu
cd "$(dirname "$0")"
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <test.py >results.txt
cat results.txt
