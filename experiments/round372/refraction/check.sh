set -eu
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' < measure.py >results.txt
cat results.txt
d=$(ssh cloudml 'mktemp -d')
tar cf - measure.py spectrum.py | ssh cloudml "cd '$d'; tar xf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 spectrum.py" >spectrum.txt
