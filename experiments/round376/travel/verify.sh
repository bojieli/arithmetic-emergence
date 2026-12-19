set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - *.py|ssh cloudml "cd $d && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && for s in hidden return quadratic derivatives independent;do python3 \$s.py >\$s.txt || exit 1; done"
ssh cloudml "cd $d; tar cf - hidden.txt return.txt quadratic.txt derivatives.txt independent.txt"|tar xf -
cat independent.txt
