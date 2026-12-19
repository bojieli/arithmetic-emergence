set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/shape380.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - predict.py data1 data2 |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 predict.py data1 data2" >reproduced.txt
diff -u initial.txt reproduced.txt
