set -eu
d=$(ssh cloudml 'mktemp -d');echo "$d"
tar cf - *.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 series.py" >series.txt
cat series.txt
