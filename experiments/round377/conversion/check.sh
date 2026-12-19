set -eu
d=$(ssh cloudml 'mktemp -d');echo "$d"
tar cf - *.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 bands.py >pilot.txt && python3 test.py >test.txt && python3 evolve.py >results.txt"
ssh cloudml "cd $d && tar czf - *.txt *.npy"|tar xzf -
