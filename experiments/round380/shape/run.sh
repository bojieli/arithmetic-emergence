set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round379/relax/host?|tr '\n' ' ')" <predict.py >snapshot.tmp
mv snapshot.tmp snapshot.txt
cat snapshot.txt
