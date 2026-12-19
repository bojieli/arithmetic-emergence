set -eu
ssh cloudml3 'cd /public-tools/r486; export OPENBLAS_NUM_THREADS=1; for w in .394591845 .414; do python3 mixed.py $w .5 500 4 1 >p$w.log & python3 mixed.py $w .5 1000 4 0 >w$w.log & python3 mixed.py $w .25 500 4 0 >r$w.log & done; wait'
