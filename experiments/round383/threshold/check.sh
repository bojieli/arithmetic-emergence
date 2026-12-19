set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml2 'mktemp -d /dev/shm/score383.XXXXXXXX')
COPYFILE_DISABLE=1 tar czf - score.py data |ssh cloudml2 "cd $d && tar xzf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 score.py" >snapshot.tmp
mv snapshot.tmp snapshot.txt
cat snapshot.txt
COPYFILE_DISABLE=1 tar czf - bound.py data |ssh cloudml2 "cd $d && tar xzf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 bound.py" >bound.txt
cat bound.txt
