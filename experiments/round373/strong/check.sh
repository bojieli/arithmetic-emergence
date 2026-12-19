set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - *.dat *.json score.py run.py |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 score.py" >scores.txt
cat scores.txt
