set -eu
cd "$(dirname "$0")"
ssh cloudml "OPENBLAS_NUM_THREADS=1 python3 - $(cat path1) $(cat path2)" <direct.py >direct.tmp
mv direct.tmp direct.txt
cat direct.txt
