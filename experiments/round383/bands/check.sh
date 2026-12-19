set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat host1) $(cat host2)" <decompose.py >results.tmp
mv results.tmp results.txt
cat results.txt
