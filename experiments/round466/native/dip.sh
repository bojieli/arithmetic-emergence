set -eu
cat dip.py |ssh cloudml3 'cd /public-tools/r466; cat >dip.py; export OPENBLAS_NUM_THREADS=1; for t in dipfine dip5 dip4; do python3 dip.py $t >$t.log & done; wait'
ssh cloudml3 'cd /public-tools/r466; tar -cf - dip*.log'|tar -xf -
