set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/curv380.XXXXXXXX')
COPYFILE_DISABLE=1 tar czf - analyze.py slip.py windows.py data1 data2 |ssh cloudml "cd $d && tar xzf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 analyze.py data1 data2 && python3 slip.py data1 data2 && python3 windows.py data1 data2" >reproduced.txt
cat results.txt slip.txt windows.txt |diff -u - reproduced.txt
