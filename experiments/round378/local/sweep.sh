set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - *.py direct.txt results.txt |ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 sweep.py >sweep.txt && python3 summary.py >summary.txt"
ssh cloudml "cd $d; tar cf - sweep.txt summary.txt"|tar xf -
cat summary.txt
