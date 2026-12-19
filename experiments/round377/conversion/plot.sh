set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - plot.py 0*_165_4_0.0005_0.05.npy|ssh cloudml "cd $d;tar xf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 plot.py && cat conversion.svg" >../../round371/article/art/conversion.svg
