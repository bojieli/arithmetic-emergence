set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/resonance.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - *.py pulse.cpp -C ../../round380/shape data1 data2 |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 $1.py"
