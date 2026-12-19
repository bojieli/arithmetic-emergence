set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/win380.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - analyze.py slip.py windows.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 windows.py $(cat host1) $(cat host2)" >windows.txt
cat windows.txt
