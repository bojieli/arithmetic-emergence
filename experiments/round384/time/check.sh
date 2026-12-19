set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/score384.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - score.py cycles.py data |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 score.py && OPENBLAS_NUM_THREADS=1 python3 cycles.py" >out.tmp
mv out.tmp out.txt
cat out.txt
