set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/blind383.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - test.py follow.py | ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 follow.py" >follow.txt
ssh cloudml "cd $d && tar cf - new-*.txt" | tar xf -
cat follow.txt
