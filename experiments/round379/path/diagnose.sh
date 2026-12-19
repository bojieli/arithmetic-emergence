set -eu
cd "$(dirname "$0")"
bash direct.sh
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat path1) $(cat path2)" <gradient.py >gradient.txt
cat gradient.txt
