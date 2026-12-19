set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/range398.XXXXXXXX')
echo "$d" >host
ssh cloudml "cd $d;OPENBLAS_NUM_THREADS=1 python3 -" <test.py >results.txt
ssh cloudml "cd $d;cat values.csv" >values.csv
cat results.txt
ssh cloudml "cd $d; OPENBLAS_NUM_THREADS=1 python3 -" <verify.py >verify.txt
cat verify.txt
