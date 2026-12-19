set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - history.py run.py score.py t*.dat t*.json |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 history.py" >history.txt
cat history.txt
