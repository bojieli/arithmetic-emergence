set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/source390.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - verify.py -C ../../round384/boost test.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 verify.py" >results.txt
