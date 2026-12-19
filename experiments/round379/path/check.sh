set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/phase379.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - measure.py -C ../clockscore/first . |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 measure.py" >results.txt
cat results.txt
