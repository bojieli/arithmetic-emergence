set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/boost384.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - test.py local.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 local.py" >local.txt
cat local.txt
