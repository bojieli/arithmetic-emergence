set -eu
cd "$(dirname "$0")"
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <response.py >results.txt
