set -eu
cat scan.py|ssh cloudml3 'cd /public-tools/r478; cat >scan.py; export OPENBLAS_NUM_THREADS=1; python3 scan.py .5 4 s4 >s4.log & python3 scan.py .25 4 s4f >s4f.log & wait; python3 scan.py .25 5 s5f >s5f.log'
ssh cloudml3 'cd /public-tools/r478; tar -cf - s*.log'|tar -xf -
