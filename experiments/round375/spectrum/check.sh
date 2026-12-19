set -eu
d=$(ssh cloudml 'mktemp -d')
echo "$d"
tar cf - *.py |ssh cloudml "cd $d; tar xf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 scan.py" >results.txt
cat results.txt
ssh cloudml "cd $d; tar czf - scan*.txt"|tar xzf -
ssh cloudml "cd $d; export OPENBLAS_NUM_THREADS=1; python3 direct.py; python3 dynamics.py" >dynamics.txt
cat dynamics.txt
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <odd.py >odd.txt
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <tilt.py >tilt.txt
bash exact.sh
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <links.py >links.txt
