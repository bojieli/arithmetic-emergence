set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - *.py|ssh cloudml "cd $d && tar xf - 2>/dev/null && python3 -m pip install -q --target . mpmath==1.3.0 && export OPENBLAS_NUM_THREADS=1 && for s in scan cert high; do python3 \$s.py >\$s.txt || exit;done"
ssh cloudml "cd $d && tar cf - scan.txt cert.txt high.txt"|tar xf -
cat cert.txt high.txt
