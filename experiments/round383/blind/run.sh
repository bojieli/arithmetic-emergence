set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/blind383.XXXXXXXX')
ssh cloudml "cd $d && OPENBLAS_NUM_THREADS=1 python3 -" <test.py >results.txt
ssh cloudml "cd $d && tar cf - trials-*.txt" | tar xf -
cat results.txt
