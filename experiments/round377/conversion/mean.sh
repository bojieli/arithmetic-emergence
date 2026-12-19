set -eu
d=$(ssh cloudml 'mktemp -d')
tar czf - *.py *.npy|ssh cloudml "cd $d && tar xzf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 mean.py" >mean.txt
cat mean.txt
