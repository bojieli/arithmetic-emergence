set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/slip380.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - analyze.py slip.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 slip.py $(cat host1) $(cat host2)" >slip.txt
cat slip.txt
