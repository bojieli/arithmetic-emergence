set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - *.dat *.json run.py |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 run.py" >scores.txt
cat scores.txt
