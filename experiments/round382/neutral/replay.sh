set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /dev/shm/neutral382.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - calc.py cost.py source1 source2 | ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 calc.py source1 source2 && python3 cost.py source1 source2 source1 source2" >replay.txt
cat results.txt cost.txt|diff -u - replay.txt
