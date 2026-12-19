set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/period399.XXXXXXXX')
echo "$d">host
ssh cloudml "cd $d;cat >solve.py;export OPENBLAS_NUM_THREADS=1;python3 solve.py" <solve.py >results.txt
ssh cloudml "cd $d;tar cf - m*.txt"|tar xf -
cat results.txt
