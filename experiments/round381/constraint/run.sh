set -eu
cd "$(dirname "$0")"
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <check.py >result.tmp
mv result.tmp result.txt
cat result.txt
