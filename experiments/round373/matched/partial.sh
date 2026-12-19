set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - score.py run.py |ssh cloudml "cd $d; tar xf - 2>/dev/null"
for src in /tmp/matched373.1WB6c05L /tmp/matched373.92tpl5vN;do
 ssh cloudml2 "cd $src; tar czf - t*.dat t*.json"|ssh cloudml "cd $d; tar xzf -"
done
ssh cloudml "cd $d; OPENBLAS_NUM_THREADS=1 python3 score.py"
