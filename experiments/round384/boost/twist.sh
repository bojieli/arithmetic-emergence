set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/boost384.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - test.py twist.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 twist.py" >twist.txt
cat twist.txt
