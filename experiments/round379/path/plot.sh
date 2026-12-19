set -eu
cd "$(dirname "$0")"
d=$(cat path2)
ssh cloudml "cd $d && OPENBLAS_NUM_THREADS=1 python3 - ." <plot.py
ssh cloudml "cd $d && tar cf - paths.png paths.svg" |tar xf -
