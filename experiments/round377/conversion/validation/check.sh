set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d')
tar cf - create.py -C .. mean.py bands.py evolve.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 create.py && python3 fresh.py >results.txt && python3 predict.py >predictions.txt"
ssh cloudml "cd $d; tar czf - *.npy *.txt fresh.py predict.py"|tar xzf -
cat predictions.txt
