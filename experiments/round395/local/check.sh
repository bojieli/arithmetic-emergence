set -eu
cd "$(dirname "$0")"
ssh cloudml2 "OPENBLAS_NUM_THREADS=1 python3 - $(cat host?|tr '\n' ' ')" <score.py >results.txt
cat results.txt
