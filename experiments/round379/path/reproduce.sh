set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/verify379.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - direct.py gradient.py measure.py -C ../clockscore/first . -C ../../path/data . | ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 direct.py . && python3 gradient.py . && python3 measure.py"
