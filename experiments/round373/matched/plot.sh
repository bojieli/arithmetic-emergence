set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - plot.py scores.txt |ssh cloudml "cd $d; tar xf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 plot.py && cat clocks.svg" >../../round371/article/art/clocks.svg
